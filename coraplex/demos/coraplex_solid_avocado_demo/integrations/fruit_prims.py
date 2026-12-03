"""
The prims a fruit's pieces are made of on a USD stage: a rigid body weighing what the
piece weighs, its parts as meshes that are only seen, painted as the fruit looks, the
convex shapes it collides through, and the joints of pieces that stick together.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

import numpy as np
import trimesh
from fruit.adhesion import Adhesion
from fruit.appearance import PartSurface, TissueLook
from fruit.fruit_material import FruitMaterial
from fruit.texture import FruitTexture
from PIL import Image
from pxr import (
    Gf,
    Kind,
    Sdf,
    Usd,
    UsdGeom,
    UsdPhysics,
    UsdSemantics,
    UsdShade,
    UsdUtils,
    Vt,
)
import scipy.sparse
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, HalfspaceIntersection
from scipy.spatial.transform import Rotation
from semantic_digital_twin.semantic_annotations.qualities.quality import (
    MaterialElasticity,
    PhysicalQuantity,
    Ripeness,
)
from semantic_digital_twin.semantic_annotations.qualities.relationship import (
    HasQualities,
)
from semantic_digital_twin.world_description.inertial_properties import (
    InertiaTensor,
)
from semantic_digital_twin.world_description.world_entity import SemanticAnnotation
from typing_extensions import TYPE_CHECKING

from integrations.exceptions import CoreCentresNotFound

if TYPE_CHECKING:
    from semantic_digital_twin.semantic_annotations.semantic_annotations import (
        Avocado,
        AvocadoPiece,
    )

# %% names on the stage


class StagePath(StrEnum):
    """
    Where the prims of the stage that are not pieces lie.
    """

    WORLD = "/World"
    """
    The stage's root, which holds the pieces by the names of their bodies.
    """

    PHYSICS = "/World/physics"
    """
    The physics scene, with its gravity.
    """

    FLOOR = "/World/floor"
    """
    The floor the pieces lie on.
    """

    LOOKS = "/World/looks"
    """
    The materials the parts are painted with, by the names of the fruit's materials.
    """

    SKY = "/World/lights/sky"
    """
    The light from all round.
    """

    SUN = "/World/lights/sun"
    """
    The light from one direction, which casts shadows.
    """

    ADHESIONS = "/World/adhesions"
    """
    The joints of the pieces that stick together, by the names of their adhesions.
    """


class PreviewSurfaceName(StrEnum):
    """
    The names of the shaders, inputs and outputs of USD's preview surface materials,
    which Isaac Sim, cramera and the semantic digital twin's USD parser read.
    """

    SURFACE = "UsdPreviewSurface"
    TEXTURE = "UsdUVTexture"
    COORDINATE_READER = "UsdPrimvarReader_float2"
    DIFFUSE_COLOUR = "diffuseColor"
    ROUGHNESS = "roughness"
    METALLIC = "metallic"
    NORMAL = "normal"
    FILE = "file"
    COORDINATES = "st"
    VARIABLE_NAME = "varname"
    WRAP_ACROSS = "wrapS"
    WRAP_UP = "wrapT"
    COLOUR_SPACE = "sourceColorSpace"
    SCALE = "scale"
    BIAS = "bias"
    RESULT = "result"
    RED_GREEN_BLUE = "rgb"
    REPEAT = "repeat"
    CLAMP = "clamp"
    STANDARD_COLOURS = "sRGB"
    RAW = "raw"


class MaterialPurpose(StrEnum):
    """
    The purposes a material is bound to a prim for.
    """

    PHYSICS = "physics"
    """
    How the prim collides, after USD's physics schema.
    """


class PhysxMaterialName(StrEnum):
    """
    The names in Isaac Sim's PhysX schema of a physics material's compliant contact,
    a spring and damper pushing touching bodies apart; usd-core does not know them.
    """

    API = "PhysxMaterialAPI"
    STIFFNESS = "physxMaterial:compliantContactStiffness"
    DAMPING = "physxMaterial:compliantContactDamping"


class PiecePrimName(StrEnum):
    """
    The names of the prims under a piece's rigid body that are not its parts.
    """

    PHYSICS_MATERIAL = "physics_material"
    """
    The physics material its convex shapes are bound to.
    """

    COLLISION = "collision"
    """
    What the names of its convex shapes begin with, followed by their numbers.
    """

    CORE_PHYSICS_MATERIAL = "core_physics_material"
    """
    The physics material the cores of its convex shapes are bound to.
    """

    CORE = "core"
    """
    What the names of the cores of its convex shapes begin with, followed by the numbers
    of their shapes.
    """


class LabelTaxonomy(StrEnum):
    """
    The taxonomies of semantic labels the stage labels its prims under.
    """

    CLASS = "class"
    """
    What a prim is, as Isaac Sim's synthetic data names the segments of its images.
    """


class SemanticNamespace(StrEnum):
    """
    The namespaces of the attributes that say what a prim is and what qualities it has.
    """

    SEMANTIC_DIGITAL_TWIN = "sdt"
    """
    The semantic digital twin's, as cramera reads it.
    """


class SemanticAttributeName(StrEnum):
    """
    The names in :attr:`SemanticNamespace.SEMANTIC_DIGITAL_TWIN` of the attributes that
    are not named after a quality.
    """

    CLASS = "class"
    """
    The name of the class of the prim's annotation.
    """

    RIPENESS_STAGE = "ripenessStage"
    """
    The stage of ripeness of a prim's ripeness, in lower case.
    """

    YOUNGS_MODULUS = "youngsModulus"
    """
    The Young's modulus of a prim's material elasticity, in pascals.
    """

    POISSONS_RATIO = "poissonsRatio"
    """
    The Poisson's ratio of a prim's material elasticity.
    """


# %% the prims


@dataclass(kw_only=True)
class PieceCollider:
    """
    A convex shape a piece collides through, and its core.
    """

    shape: UsdGeom.Mesh
    """
    The convex shape.
    """

    core: UsdGeom.Mesh | None = None
    """
    The shape shrunk inward by the fruit's press depth, colliding more stiffly than the
    shape; None where the contacts are rigid or the shape is too thin to have a core.
    """


@dataclass(kw_only=True)
class FruitPrims:
    """
    Writes the prims of a fruit's pieces into a stage in metres with z up.
    """

    stage: Usd.Stage
    """
    The stage.
    """

    paintings_folder: Path
    """
    The folder the paintings of the fruit's materials are written into.
    """

    stage_folder: Path | None = None
    """
    The folder of the stage's file, which the stage refers to the paintings from; None
    for a stage without a file, which refers to them by their absolute paths.
    """

    restitution: float = 0.0
    """
    Share of its speed a piece keeps when it bounces.
    """

    core_stiffening: float = 10.0
    """
    How many times stiffer than its convex shape's compliant contact the contact of the
    shape's core is.
    """

    thinnest_core: float = 0.0005
    """
    The radius of the largest ball a core has to hold for it to be added, in metres.
    """

    # %% looks

    def add_look(
        self, *, material: FruitMaterial, tissue: TissueLook
    ) -> UsdShade.Material:
        """
        :param material: A material of the fruit.
        :param tissue: How it looks.
        :return: A preview surface material on the stage painted with the material's
            painting, bumped as its surface is.
        """
        path = f"{StagePath.LOOKS}/{material}"
        look = UsdShade.Material.Define(self.stage, path)
        surface = UsdShade.Shader.Define(self.stage, f"{path}/surface")
        surface.CreateIdAttr(PreviewSurfaceName.SURFACE)
        surface.CreateInput(PreviewSurfaceName.ROUGHNESS, Sdf.ValueTypeNames.Float).Set(
            tissue.roughness
        )
        surface.CreateInput(PreviewSurfaceName.METALLIC, Sdf.ValueTypeNames.Float).Set(
            0.0
        )
        reader = UsdShade.Shader.Define(self.stage, f"{path}/texture_coordinates")
        reader.CreateIdAttr(PreviewSurfaceName.COORDINATE_READER)
        reader.CreateInput(
            PreviewSurfaceName.VARIABLE_NAME, Sdf.ValueTypeNames.Token
        ).Set(UsdUtils.GetPrimaryUVSetName())
        coordinates = reader.CreateOutput(
            PreviewSurfaceName.RESULT, Sdf.ValueTypeNames.Float2
        )
        painting = self.add_texture(
            path=f"{path}/painting",
            file=self.write_image(name=f"{material}", image=tissue.colour),
            coordinates=coordinates,
            colour_space=PreviewSurfaceName.STANDARD_COLOURS,
        )
        surface.CreateInput(
            PreviewSurfaceName.DIFFUSE_COLOUR, Sdf.ValueTypeNames.Color3f
        ).ConnectToSource(painting)
        if tissue.bumps is not None:
            bumps = self.add_texture(
                path=f"{path}/bumps",
                file=self.write_image(name=f"{material}_bumps", image=tissue.bumps),
                coordinates=coordinates,
                colour_space=PreviewSurfaceName.RAW,
            )
            texture = UsdShade.Shader(bumps.GetPrim())
            texture.CreateInput(
                PreviewSurfaceName.SCALE, Sdf.ValueTypeNames.Float4
            ).Set(Gf.Vec4f(2.0, 2.0, 2.0, 1.0))
            texture.CreateInput(PreviewSurfaceName.BIAS, Sdf.ValueTypeNames.Float4).Set(
                Gf.Vec4f(-1.0, -1.0, -1.0, 0.0)
            )
            surface.CreateInput(
                PreviewSurfaceName.NORMAL, Sdf.ValueTypeNames.Normal3f
            ).ConnectToSource(bumps)
        look.CreateSurfaceOutput().ConnectToSource(surface.ConnectableAPI(), "surface")
        return look

    def add_texture(
        self,
        *,
        path: str,
        file: str,
        coordinates: UsdShade.Output,
        colour_space: PreviewSurfaceName,
    ) -> UsdShade.Output:
        """
        :param path: Where the texture's shader goes.
        :param file: The texture's image, as the stage refers to it.
        :param coordinates: The texture coordinates it is read at.
        :param colour_space: Whether the image holds colours or other values.
        :return: The texture's red, green and blue, which wrap round across and stop
            at the top and bottom.
        """
        texture = UsdShade.Shader.Define(self.stage, path)
        texture.CreateIdAttr(PreviewSurfaceName.TEXTURE)
        texture.CreateInput(PreviewSurfaceName.FILE, Sdf.ValueTypeNames.Asset).Set(file)
        texture.CreateInput(
            PreviewSurfaceName.COORDINATES, Sdf.ValueTypeNames.Float2
        ).ConnectToSource(coordinates)
        texture.CreateInput(
            PreviewSurfaceName.WRAP_ACROSS, Sdf.ValueTypeNames.Token
        ).Set(PreviewSurfaceName.REPEAT)
        texture.CreateInput(PreviewSurfaceName.WRAP_UP, Sdf.ValueTypeNames.Token).Set(
            PreviewSurfaceName.CLAMP
        )
        texture.CreateInput(
            PreviewSurfaceName.COLOUR_SPACE, Sdf.ValueTypeNames.Token
        ).Set(colour_space)
        return texture.CreateOutput(
            PreviewSurfaceName.RED_GREEN_BLUE, Sdf.ValueTypeNames.Float3
        )

    def write_image(self, *, name: str, image: np.ndarray) -> str:
        """
        :param name: The image's name.
        :param image: Its pixels, rows from the top down, in 8-bit red, green and blue.
        :return: The path the stage refers to the image written by: relative to
            :attr:`stage_folder` if there is one, else absolute.
        """
        self.paintings_folder.mkdir(parents=True, exist_ok=True)
        file = self.paintings_folder / f"{name}.png"
        Image.fromarray(image).save(file)
        if self.stage_folder is None:
            return str(file)
        return f"./{file.relative_to(self.stage_folder).as_posix()}"

    # %% pieces

    def add_rigid_body(
        self,
        *,
        path: str,
        position: np.ndarray,
        quaternion: np.ndarray,
        mass: float,
        centre: np.ndarray,
        inertia: np.ndarray,
    ) -> UsdGeom.Xform:
        """
        :param path: Where the body goes.
        :param position: Where its frame is, in metres.
        :param quaternion: Its orientation, scalar first.
        :param mass: Its mass, in kilograms.
        :param centre: Its centre of mass in its frame, in metres.
        :param inertia: Its inertia matrix about :paramref:`centre`, in its axes.
        :return: The body, a transform with rigid body and mass schemas.
        """
        prim = UsdGeom.Xform.Define(self.stage, path)
        prim.AddTranslateOp(UsdGeom.XformOp.PrecisionDouble).Set(Gf.Vec3d(*position))
        prim.AddOrientOp(UsdGeom.XformOp.PrecisionDouble).Set(Gf.Quatd(*quaternion))
        UsdPhysics.RigidBodyAPI.Apply(prim.GetPrim())
        mass_schema = UsdPhysics.MassAPI.Apply(prim.GetPrim())
        moments, axes = InertiaTensor(data=inertia).to_principal_moments_and_axes()
        mass_schema.CreateMassAttr(mass)
        mass_schema.CreateCenterOfMassAttr(Gf.Vec3f(*centre[:3]))
        mass_schema.CreateDiagonalInertiaAttr(Gf.Vec3f(*moments.to_values()))
        mass_schema.CreatePrincipalAxesAttr(
            Gf.Quatf(*Rotation.from_matrix(axes.data).as_quat(scalar_first=True))
        )
        return prim

    def add_part_mesh(
        self,
        *,
        path: str,
        surface: PartSurface,
        look: UsdShade.Material | None,
        colour: tuple[float, float, float],
    ) -> UsdGeom.Mesh:
        """
        :param path: Where the part's mesh goes.
        :param surface: The part's surface, in the frame of its piece's body.
        :param look: The material painted for the part's material; None for a part of
            one plain colour.
        :param colour: The plain colour, as red, green and blue from 0 to 1.
        :return: The part's mesh. A painted one is smooth over the fruit's own surface
            and flat over faces a knife cut, its points split where their corners
            differ, so each point has one texture coordinate.
        """
        if look is None or surface.texture_coordinates is None:
            mesh = self.add_mesh(
                path=path, vertices=surface.vertices, triangles=surface.triangles
            )
            mesh.CreateDisplayColorAttr([Gf.Vec3f(*colour)])
            return mesh
        normals = surface.corner_normals.reshape(-1, 3)
        coordinates = surface.texture_coordinates.reshape(-1, 2)
        first_corners, triangles = surface.split_vertices(
            corner_values=[normals, coordinates]
        )
        mesh = self.add_mesh(
            path=path,
            vertices=surface.vertices[surface.triangles.ravel()[first_corners]],
            triangles=triangles,
        )
        mesh.CreateNormalsAttr(
            Vt.Vec3fArray.FromNumpy(normals[first_corners].astype(np.float32))
        )
        mesh.SetNormalsInterpolation(UsdGeom.Tokens.vertex)
        UsdGeom.PrimvarsAPI(mesh).CreatePrimvar(
            UsdUtils.GetPrimaryUVSetName(),
            Sdf.ValueTypeNames.TexCoord2fArray,
            UsdGeom.Tokens.vertex,
        ).Set(Vt.Vec2fArray.FromNumpy(coordinates[first_corners].astype(np.float32)))
        UsdShade.MaterialBindingAPI.Apply(mesh.GetPrim()).Bind(look)
        return mesh

    def add_colliders(
        self,
        *,
        path: str,
        meshes: list[trimesh.Trimesh],
        friction: float | None,
        texture: FruitTexture | None,
        mass: float,
    ) -> list[PieceCollider]:
        """
        Add the convex shapes a piece collides through, unseen, bound to a physics
        material as slippery as :paramref:`friction`, if given, and soft as
        :meth:`soften_colliders` makes them where the fruit has a texture too.

        :param path: Where the piece's rigid body lies on the stage.
        :param meshes: The convex shapes, in the frame of the piece's body.
        :param friction: How hard they resist sliding; None for Isaac Sim's default.
        :param texture: How firm the fruit is; None for rigid contacts.
        :param mass: The piece's mass, in kilograms.
        :return: The collision meshes, with their cores.
        """
        physics_material = (
            None
            if friction is None
            else self.add_physics_material(
                path=f"{path}/{PiecePrimName.PHYSICS_MATERIAL}", friction=friction
            )
        )
        colliders = [
            PieceCollider(
                shape=self.add_collider(
                    path=f"{path}/{PiecePrimName.COLLISION}_{number}",
                    surface=surface,
                    physics_material=physics_material,
                )
            )
            for number, surface in enumerate(meshes)
        ]
        if texture is not None and friction is not None:
            self.soften_colliders(
                path=path,
                colliders=colliders,
                meshes=meshes,
                friction=friction,
                texture=texture,
                mass=mass,
            )
        return colliders

    def soften_colliders(
        self,
        *,
        path: str,
        colliders: list[PieceCollider],
        meshes: list[trimesh.Trimesh],
        friction: float,
        texture: FruitTexture,
        mass: float,
    ) -> None:
        """
        Let the compliant contacts of a piece's convex shapes sink in as far per newton
        as the fruit's standard press, critically damped for the piece's mass, and give
        each shape a core :attr:`core_stiffening` times stiffer, so a press deeper than
        the standard press meets a stiffer fruit.

        :param path: Where the piece's rigid body lies on the stage, with the physics
            material of :meth:`add_colliders`.
        :param colliders: Its convex shapes, given the cores they have room for.
        :param meshes: The surfaces of the shapes, in the frame of the piece's body.
        :param friction: How hard the cores resist sliding.
        :param texture: How firm the fruit is.
        :param mass: The piece's mass, in kilograms.
        """
        stiffness = texture.firmness / texture.texture.press_depth
        self.soften(
            physics_material=UsdShade.Material(
                self.stage.GetPrimAtPath(f"{path}/{PiecePrimName.PHYSICS_MATERIAL}")
            ),
            stiffness=stiffness,
            mass=mass,
        )
        core_material = self.add_physics_material(
            path=f"{path}/{PiecePrimName.CORE_PHYSICS_MATERIAL}", friction=friction
        )
        self.soften(
            physics_material=core_material,
            stiffness=self.core_stiffening * stiffness,
            mass=mass,
        )
        cores = self.cores_of(surfaces=meshes, depth=texture.texture.press_depth)
        for number, (collider, core) in enumerate(zip(colliders, cores)):
            if core is None:
                continue
            collider.core = self.add_collider(
                path=f"{path}/{PiecePrimName.CORE}_{number}",
                surface=core,
                physics_material=core_material,
            )

    def add_physics_material(self, *, path: str, friction: float) -> UsdShade.Material:
        """
        :param path: Where on the stage the material goes.
        :param friction: How hard what is bound to it resists sliding.
        :return: A physics material as slippery as :paramref:`friction`, bouncing back
            :attr:`restitution` of the speed.
        """
        material = UsdShade.Material.Define(self.stage, path)
        physics = UsdPhysics.MaterialAPI.Apply(material.GetPrim())
        physics.CreateStaticFrictionAttr(friction)
        physics.CreateDynamicFrictionAttr(friction)
        physics.CreateRestitutionAttr(self.restitution)
        return material

    def add_collider(
        self,
        *,
        path: str,
        surface: trimesh.Trimesh,
        physics_material: UsdShade.Material | None,
    ) -> UsdGeom.Mesh:
        """
        :param path: Where on the stage the collider goes.
        :param surface: Its convex shape, in the frame of the piece's body.
        :param physics_material: The material it is bound to; None for Isaac Sim's
            default.
        :return: An unseen mesh colliding as its convex hull.
        """
        mesh = self.add_mesh(
            path=path,
            vertices=np.asarray(surface.vertices),
            triangles=np.asarray(surface.faces),
        )
        mesh.CreatePurposeAttr(UsdGeom.Tokens.guide)
        UsdPhysics.CollisionAPI.Apply(mesh.GetPrim())
        UsdPhysics.MeshCollisionAPI.Apply(mesh.GetPrim()).CreateApproximationAttr(
            UsdPhysics.Tokens.convexHull
        )
        if physics_material is not None:
            UsdShade.MaterialBindingAPI.Apply(mesh.GetPrim()).Bind(
                physics_material,
                UsdShade.Tokens.weakerThanDescendants,
                MaterialPurpose.PHYSICS,
            )
        return mesh

    def cores_of(
        self, *, surfaces: list[trimesh.Trimesh], depth: float
    ) -> list[trimesh.Trimesh | None]:
        """
        :param surfaces: Convex shapes.
        :param depth: How far inward to shrink each, in metres.
        :return: For each shape, its points at least :paramref:`depth` inside it, as a
            convex shape; None where they hold no ball of radius :attr:`thinnest_core`.
        :raises CoreCentresNotFound: If the deepest point of a shrunk shape is not
            found.
        """
        halfspaces = []
        for surface in surfaces:
            equations = ConvexHull(np.asarray(surface.vertices)).equations.copy()
            equations[:, 3] += depth
            halfspaces.append(equations)
        # The deepest point of each shrunk shape and how deep it lies, negative where
        # the shape vanished, found for all shapes at once: x, y, z and depth each.
        deepest = linprog(
            c=np.tile([0.0, 0.0, 0.0, -1.0], len(surfaces)),
            A_ub=scipy.sparse.block_diag(
                [
                    scipy.sparse.coo_array(
                        np.column_stack(
                            [
                                equations[:, :3],
                                np.linalg.norm(equations[:, :3], axis=1),
                            ]
                        )
                    )
                    for equations in halfspaces
                ],
                format="csr",
            ),
            b_ub=-np.concatenate([equations[:, 3] for equations in halfspaces]),
            bounds=(None, None),
        )
        if not deepest.success:
            raise CoreCentresNotFound(solver_message=deepest.message)
        return [
            (
                None
                if centre[3] < self.thinnest_core
                else self.convex_hull(
                    points=HalfspaceIntersection(equations, centre[:3]).intersections
                )
            )
            for equations, centre in zip(halfspaces, deepest.x.reshape(-1, 4))
        ]

    @staticmethod
    def convex_hull(*, points: np.ndarray) -> trimesh.Trimesh:
        """
        :param points: Points in space, not all in one plane.
        :return: The smallest convex shape holding them, its triangles facing outward.
        """
        hull = ConvexHull(points)
        triangles = hull.simplices.copy()
        corners = points[triangles]
        facing = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
        inward = np.einsum("ij,ij->i", facing, hull.equations[:, :3]) < 0
        triangles[inward] = triangles[inward][:, ::-1]
        return trimesh.Trimesh(points, triangles, process=False)

    @staticmethod
    def soften(
        *, physics_material: UsdShade.Material, stiffness: float, mass: float
    ) -> None:
        """
        Give a piece's physics material compliant contacts, critically damped for the
        piece's mass.

        :param physics_material: The material.
        :param stiffness: How hard the contacts push back per metre they sink in, in
            newtons per metre.
        :param mass: The piece's mass, in kilograms.
        """
        prim = physics_material.GetPrim()
        prim.AddAppliedSchema(PhysxMaterialName.API)
        prim.CreateAttribute(PhysxMaterialName.STIFFNESS, Sdf.ValueTypeNames.Float).Set(
            stiffness
        )
        prim.CreateAttribute(PhysxMaterialName.DAMPING, Sdf.ValueTypeNames.Float).Set(
            2.0 * math.sqrt(stiffness * mass)
        )

    def add_adhesion(self, *, adhesion: Adhesion) -> UsdPhysics.FixedJoint:
        """
        :param adhesion: Two pieces that stick together, whose bodies lie under
            :attr:`StagePath.WORLD` by their names.
        :return: A fixed joint at the point they stick at, which breaks once it carries
            more force or torque than they stick with.
        """
        joint = UsdPhysics.FixedJoint.Define(
            self.stage, f"{StagePath.ADHESIONS}/{adhesion.name}"
        )
        joint.CreateBody0Rel().SetTargets(
            [Sdf.Path(f"{StagePath.WORLD}/{adhesion.held}")]
        )
        joint.CreateBody1Rel().SetTargets(
            [Sdf.Path(f"{StagePath.WORLD}/{adhesion.holder}")]
        )
        anchor = Gf.Vec3f(*adhesion.anchor)
        joint.CreateLocalPos0Attr(anchor)
        joint.CreateLocalPos1Attr(anchor)
        joint.CreateLocalRot0Attr(Gf.Quatf(1.0))
        joint.CreateLocalRot1Attr(Gf.Quatf(1.0))
        joint.CreateBreakForceAttr(adhesion.break_force)
        joint.CreateBreakTorqueAttr(adhesion.break_torque)
        return joint

    # %% meshes

    def add_mesh(
        self, *, path: str, vertices: np.ndarray, triangles: np.ndarray
    ) -> UsdGeom.Mesh:
        """
        :param path: Where on the stage the mesh goes.
        :param vertices: The mesh's vertices in the frame of the prim it goes under,
            one per row, in metres.
        :param triangles: Its triangles, as the indices of their vertices.
        :return: The mesh, added to the stage.
        """
        mesh = UsdGeom.Mesh.Define(self.stage, path)
        mesh.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(vertices.astype(np.float32)))
        mesh.CreateFaceVertexCountsAttr(
            Vt.IntArray.FromNumpy(np.full(len(triangles), 3, dtype=np.int32))
        )
        mesh.CreateFaceVertexIndicesAttr(
            Vt.IntArray.FromNumpy(triangles.astype(np.int32).ravel())
        )
        mesh.CreateExtentAttr(
            [Gf.Vec3f(*vertices.min(axis=0)), Gf.Vec3f(*vertices.max(axis=0))]
        )
        mesh.CreateSubdivisionSchemeAttr(UsdGeom.Tokens.none)
        return mesh

    # %% labels

    def describe_piece(self, *, path: str, annotation: Avocado | AvocadoPiece) -> None:
        """
        Make a piece's rigid body a component of the stage, and label it and each of its
        parts with what their annotations say they are; see :meth:`label`.

        :param path: Where the piece's rigid body lies, its parts below it by the names
            of their bodies.
        :param annotation: The piece's annotation.
        """
        piece = self.stage.GetPrimAtPath(path)
        Usd.ModelAPI(piece).SetKind(Kind.Tokens.component)
        self.label(prim=piece, annotation=annotation)
        for part in annotation.parts:
            self.label(
                prim=self.stage.GetPrimAtPath(f"{path}/{part.root.name.name}"),
                annotation=part,
            )

    @staticmethod
    def label(*, prim: Usd.Prim, annotation: SemanticAnnotation) -> None:
        """
        Label a prim with what its annotation says it is, as Isaac Sim's synthetic data
        reads it, and give it, in the semantic digital twin's namespace as cramera reads
        it, the annotation's class, each quantity of its qualities known as one number,
        named after the quality in lower camel case, and the stage of its ripeness.

        :param prim: The prim.
        :param annotation: Its annotation.
        """
        class_name = type(annotation).__name__
        UsdSemantics.LabelsAPI.Apply(prim, LabelTaxonomy.CLASS).CreateLabelsAttr().Set(
            [re.sub(r"(?<!^)(?=[A-Z])", "_", class_name).lower()]
        )
        values: dict[str, str | float] = {SemanticAttributeName.CLASS: class_name}
        qualities = annotation.qualities if isinstance(annotation, HasQualities) else []
        for quality in qualities:
            match quality:
                case MaterialElasticity():
                    intervals = {
                        SemanticAttributeName.YOUNGS_MODULUS: quality.youngs_modulus,
                        SemanticAttributeName.POISSONS_RATIO: quality.poissons_ratio,
                    }
                case PhysicalQuantity() | Ripeness():
                    quality_name = type(quality).__name__
                    intervals = {
                        quality_name[0].lower() + quality_name[1:]: quality.value
                    }
                case _:
                    intervals = {}
            values.update(
                {
                    name: interval.lower
                    for name, interval in intervals.items()
                    if interval.is_singleton()
                }
            )
            if isinstance(quality, Ripeness):
                values[SemanticAttributeName.RIPENESS_STAGE] = (
                    quality.stage.name.lower()
                )
        for name, value in values.items():
            prim.CreateAttribute(
                Sdf.Path.JoinIdentifier(SemanticNamespace.SEMANTIC_DIGITAL_TWIN, name),
                (
                    Sdf.ValueTypeNames.String
                    if isinstance(value, str)
                    else Sdf.ValueTypeNames.Double
                ),
                custom=True,
            ).Set(value)
