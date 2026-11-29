"""
The pieces of a fruit as a USD stage that Isaac Sim can open and simulate: each a rigid
body labelled with what it is, its parts painted as the fruit looks, colliding as
slippery and as soft as the fruit is, and joined to the pieces it sticks to.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path

import mujoco
import numpy as np
from PIL import Image
from pxr import (
    Gf,
    Kind,
    Sdf,
    Usd,
    UsdGeom,
    UsdLux,
    UsdPhysics,
    UsdSemantics,
    UsdShade,
    UsdUtils,
    Vt,
)
from semantic_digital_twin.semantic_annotations.qualities.quality import (
    MaterialElasticity,
    PhysicalQuantity,
    Quality,
    Ripeness,
)
from semantic_digital_twin.semantic_annotations.qualities.relationship import (
    HasQualities,
)
from semantic_digital_twin.world import Body
from semantic_digital_twin.world_description.geometry import Color
from semantic_digital_twin.world_description.world_entity import SemanticAnnotation

from appearance import TissueLook
from cutting import CuttableFruit, FruitPart, FruitPiece
from fruit_material import FruitMaterial
from fruit_world import FruitWorld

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


# %% the stage


@dataclass(kw_only=True)
class FruitStage:
    """
    A USD stage, in metres with z up, holding each piece of a :class:`FruitWorld` as a
    rigid body where it is now, weighing what it weighs. Its parts are meshes that are
    only seen, and the convex shapes it collides through are meshes only collided with.
    """

    fruit_world: FruitWorld
    """
    The world of the pieces.
    """

    fruit: CuttableFruit | None = None
    """
    The fruit the world holds the pieces of, whose look paints the parts, whose friction
    and ripeness say how its pieces collide and whose adhesions join them; None for
    parts of one plain colour each, colliding as rigidly as Isaac Sim's defaults make
    them.
    """

    floor_height: float | None = None
    """
    The height in metres of a static floor the pieces lie on; None for no floor.
    """

    floor_size: float = 2.0
    """
    The length of the floor's sides, in metres.
    """

    floor_colour: Color = field(
        default_factory=lambda: Color.from_rgba(0.72, 0.68, 0.62, 1.0)
    )
    """
    The colour of the floor.
    """

    gravity: float = 9.81
    """
    The acceleration of gravity, pointing down, in metres per second squared.
    """

    restitution: float = 0.0
    """
    The share of its speed a piece keeps when it bounces off something: a fruit hardly
    bounces.
    """

    sky_intensity: float = 250.0
    """
    How bright the light from all round is, in nits.
    """

    sun_intensity: float = 700.0
    """
    How bright the light from one direction is, in nits.
    """

    sun_rotation: tuple[float, float, float] = (40.0, 0.0, 30.0)
    """
    How far the light from one direction is turned from shining straight down, about
    the x, then the y and then the z axis, in degrees.
    """

    def write(self, *, path: Path) -> None:
        """
        Write the stage, of the pieces as they are now, to a file, and the paintings of
        the fruit's materials into a folder named after it next to it.

        :param path: The file; its extension, such as ``.usda`` or ``.usd``, chooses
            the format.
        """
        stage = Usd.Stage.CreateInMemory()
        UsdGeom.SetStageMetersPerUnit(stage, 1.0)
        UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
        stage.SetDefaultPrim(UsdGeom.Xform.Define(stage, StagePath.WORLD).GetPrim())
        scene = UsdPhysics.Scene.Define(stage, StagePath.PHYSICS)
        scene.CreateGravityDirectionAttr(Gf.Vec3f(0.0, 0.0, -1.0))
        scene.CreateGravityMagnitudeAttr(self.gravity)
        self.add_lights(stage=stage)
        if self.floor_height is not None:
            self.add_floor(stage=stage)
        looks = self.add_looks(stage=stage, path=path)
        for piece, connection in self.fruit_world.connections.items():
            self.add_piece(stage=stage, piece=piece, body=connection.child, looks=looks)
        self.add_adhesions(stage=stage)
        stage.Export(str(path))

    def add_lights(self, *, stage: Usd.Stage) -> None:
        """
        Light the stage from all round and, casting shadows, from one direction.

        :param stage: The stage.
        """
        UsdLux.DomeLight.Define(stage, StagePath.SKY).CreateIntensityAttr(
            self.sky_intensity
        )
        sun = UsdLux.DistantLight.Define(stage, StagePath.SUN)
        sun.CreateIntensityAttr(self.sun_intensity)
        sun.AddRotateXYZOp().Set(Gf.Vec3f(*self.sun_rotation))

    def add_floor(self, *, stage: Usd.Stage) -> None:
        """
        Add a static floor at :attr:`floor_height` to a stage.

        :param stage: The stage.
        """
        # A square of two triangles, which Isaac Sim draws, unlike a plane.
        half = self.floor_size / 2.0
        floor = self.add_mesh(
            stage=stage,
            path=StagePath.FLOOR,
            vertices=np.array(
                [
                    [-half, -half, 0.0],
                    [half, -half, 0.0],
                    [half, half, 0.0],
                    [-half, half, 0.0],
                ]
            ),
            triangles=np.array([[0, 1, 2], [0, 2, 3]]),
        )
        floor.CreateDisplayColorAttr([Gf.Vec3f(*self.floor_colour.to_rgb())])
        floor.AddTranslateOp().Set(Gf.Vec3d(0.0, 0.0, self.floor_height))
        UsdPhysics.CollisionAPI.Apply(floor.GetPrim())
        UsdPhysics.MeshCollisionAPI.Apply(floor.GetPrim()).CreateApproximationAttr(
            UsdPhysics.Tokens.none
        )

    # %% looks

    def add_looks(
        self, *, stage: Usd.Stage, path: Path
    ) -> dict[FruitMaterial, UsdShade.Material]:
        """
        Write the painting of each material of :attr:`fruit` into a folder next to the
        stage's file, and add a material to the stage that shows it.

        :param stage: The stage.
        :param path: The stage's file.
        :return: The stage's material for each material of the fruit; none if the
            fruit has no look.
        """
        if self.fruit is None or self.fruit.look is None:
            return {}
        folder = path.parent / f"{path.stem}_paintings"
        folder.mkdir(parents=True, exist_ok=True)
        return {
            material: self.add_look(
                stage=stage, folder=folder, material=material, tissue=tissue
            )
            for material, tissue in self.fruit.look.tissues.items()
        }

    def add_look(
        self,
        *,
        stage: Usd.Stage,
        folder: Path,
        material: FruitMaterial,
        tissue: TissueLook,
    ) -> UsdShade.Material:
        """
        :param stage: The stage.
        :param folder: The folder next to the stage's file the paintings go into.
        :param material: A material of the fruit.
        :param tissue: How it looks.
        :return: A preview surface material on the stage painted with the material's
            painting, bumped as its surface is.
        """
        path = f"{StagePath.LOOKS}/{material}"
        look = UsdShade.Material.Define(stage, path)
        surface = UsdShade.Shader.Define(stage, f"{path}/surface")
        surface.CreateIdAttr(PreviewSurfaceName.SURFACE)
        surface.CreateInput(PreviewSurfaceName.ROUGHNESS, Sdf.ValueTypeNames.Float).Set(
            tissue.roughness
        )
        surface.CreateInput(PreviewSurfaceName.METALLIC, Sdf.ValueTypeNames.Float).Set(
            0.0
        )
        reader = UsdShade.Shader.Define(stage, f"{path}/texture_coordinates")
        reader.CreateIdAttr(PreviewSurfaceName.COORDINATE_READER)
        reader.CreateInput(
            PreviewSurfaceName.VARIABLE_NAME, Sdf.ValueTypeNames.Token
        ).Set(UsdUtils.GetPrimaryUVSetName())
        coordinates = reader.CreateOutput(
            PreviewSurfaceName.RESULT, Sdf.ValueTypeNames.Float2
        )
        painting = self.add_texture(
            stage=stage,
            path=f"{path}/painting",
            file=self.write_image(
                folder=folder, name=f"{material}", image=tissue.colour
            ),
            coordinates=coordinates,
            colour_space=PreviewSurfaceName.STANDARD_COLOURS,
        )
        surface.CreateInput(
            PreviewSurfaceName.DIFFUSE_COLOUR, Sdf.ValueTypeNames.Color3f
        ).ConnectToSource(painting)
        if tissue.bumps is not None:
            bumps = self.add_texture(
                stage=stage,
                path=f"{path}/bumps",
                file=self.write_image(
                    folder=folder, name=f"{material}_bumps", image=tissue.bumps
                ),
                coordinates=coordinates,
                colour_space=PreviewSurfaceName.RAW,
            )
            # A normal map holds directions from -1 to 1 as colours from 0 to 1.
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

    @staticmethod
    def add_texture(
        *,
        stage: Usd.Stage,
        path: str,
        file: str,
        coordinates: UsdShade.Output,
        colour_space: PreviewSurfaceName,
    ) -> UsdShade.Output:
        """
        :param stage: The stage.
        :param path: Where the texture's shader goes.
        :param file: The texture's image, relative to the stage's file.
        :param coordinates: The texture coordinates it is read at.
        :param colour_space: Whether the image holds colours or other values.
        :return: The texture's red, green and blue, which wrap round across and stop
            at the top and bottom.
        """
        texture = UsdShade.Shader.Define(stage, path)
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

    @staticmethod
    def write_image(*, folder: Path, name: str, image: np.ndarray) -> str:
        """
        :param folder: The folder next to the stage's file the image goes into.
        :param name: The image's name.
        :param image: Its pixels, rows from the top down, in 8-bit red, green and blue.
        :return: The path of the image written, relative to the stage's file.
        """
        Image.fromarray(image).save(folder / f"{name}.png")
        return f"./{folder.name}/{name}.png"

    # %% pieces

    def add_piece(
        self,
        *,
        stage: Usd.Stage,
        piece: FruitPiece,
        body: Body,
        looks: dict[FruitMaterial, UsdShade.Material],
    ) -> None:
        """
        Add a piece's rigid body, its parts and its collision shapes to a stage, each
        labelled with what it is.

        :param stage: The stage.
        :param piece: The piece.
        :param body: The piece's body in :attr:`fruit_world`.
        :param looks: The stage's material for each material of the fruit, if painted.
        """
        world = self.fruit_world.world
        path = f"{StagePath.WORLD}/{body.name.name}"
        prim = UsdGeom.Xform.Define(stage, path)
        transform = world.compute_forward_kinematics_np(world.root, body)
        prim.AddTranslateOp(UsdGeom.XformOp.PrecisionDouble).Set(
            Gf.Vec3d(*transform[:3, 3])
        )
        prim.AddOrientOp(UsdGeom.XformOp.PrecisionDouble).Set(
            Gf.Quatd(*self.rotation_quaternion(rotation=transform[:3, :3]))
        )
        Usd.ModelAPI(prim.GetPrim()).SetKind(Kind.Tokens.component)
        UsdPhysics.RigidBodyAPI.Apply(prim.GetPrim())
        mass = UsdPhysics.MassAPI.Apply(prim.GetPrim())
        inertial = body.inertial
        moments, axes = inertial.inertia.to_principal_moments_and_axes()
        mass.CreateMassAttr(inertial.mass)
        mass.CreateCenterOfMassAttr(Gf.Vec3f(*inertial.center_of_mass.to_np()[:3]))
        mass.CreateDiagonalInertiaAttr(Gf.Vec3f(*moments.to_values()))
        mass.CreatePrincipalAxesAttr(
            Gf.Quatf(*self.rotation_quaternion(rotation=axes.data))
        )
        annotation = self.fruit_world.annotations[piece]
        self.label(prim=prim.GetPrim(), annotation=annotation)
        part_annotations = {part.root.name: part for part in annotation.parts}
        parts = {f"{piece.body_name}_{part.material}": part for part in piece.parts}
        for part_body in body.child_kinematic_structure_entities:
            part = parts[part_body.name.name]
            part_path = f"{path}/{part_body.name.name}"
            if part.material in looks:
                mesh = self.add_painted_part(
                    stage=stage, path=part_path, part=part, look=looks[part.material]
                )
            else:
                mesh = self.add_plain_part(
                    stage=stage, path=part_path, part_body=part_body, body=body
                )
            self.label(prim=mesh.GetPrim(), annotation=part_annotations[part_body.name])
        self.add_colliders(stage=stage, path=path, body=body)

    def add_plain_part(
        self, *, stage: Usd.Stage, path: str, part_body: Body, body: Body
    ) -> UsdGeom.Mesh:
        """
        :param stage: The stage.
        :param path: Where the part's mesh goes.
        :param part_body: The part's body in :attr:`fruit_world`.
        :param body: The body of the part's piece.
        :return: The part's mesh as the world draws it, in its one plain colour.
        """
        [shape] = part_body.visual.shapes
        surface = shape.mesh_in_frame(body)
        mesh = self.add_mesh(
            stage=stage,
            path=path,
            vertices=np.asarray(surface.vertices),
            triangles=np.asarray(surface.faces),
        )
        mesh.CreateDisplayColorAttr([Gf.Vec3f(*shape.color.to_rgb())])
        return mesh

    def add_painted_part(
        self,
        *,
        stage: Usd.Stage,
        path: str,
        part: FruitPart,
        look: UsdShade.Material,
    ) -> UsdGeom.Mesh:
        """
        :param stage: The stage.
        :param path: Where the part's mesh goes.
        :param part: The part, of a piece of :attr:`fruit`.
        :param look: The stage's material painted for the part's material.
        :return: The part's mesh, painted where it lay in the fruit, smooth over the
            fruit's own surface and flat over faces a knife cut; its points are split
            where their corners differ, so each point has one texture coordinate.
        """
        surface = self.fruit.look.part_surface(material=part.material, solid=part.solid)
        normals = surface.corner_normals.reshape(-1, 3)
        coordinates = surface.texture_coordinates.reshape(-1, 2)
        first_corners, triangles = surface.split_vertices(
            corner_values=[normals, coordinates]
        )
        mesh = self.add_mesh(
            stage=stage,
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

    def add_colliders(self, *, stage: Usd.Stage, path: str, body: Body) -> None:
        """
        Add the convex shapes a piece collides through, unseen, as slippery and as soft
        as the fruit is.

        :param stage: The stage.
        :param path: Where the piece's rigid body lies on the stage.
        :param body: The piece's body in :attr:`fruit_world`.
        """
        physics_material = self.add_physics_material(
            stage=stage, path=f"{path}/physics_material", body=body
        )
        for number, shape in enumerate(body.collision.shapes):
            surface = shape.mesh_in_frame(body)
            mesh = self.add_mesh(
                stage=stage,
                path=f"{path}/collision_{number}",
                vertices=np.asarray(surface.vertices),
                triangles=np.asarray(surface.faces),
            )
            mesh.CreatePurposeAttr(UsdGeom.Tokens.guide)
            UsdPhysics.CollisionAPI.Apply(mesh.GetPrim())
            UsdPhysics.MeshCollisionAPI.Apply(mesh.GetPrim()).CreateApproximationAttr(
                UsdPhysics.Tokens.convexHull
            )
            if physics_material is None:
                continue
            UsdShade.MaterialBindingAPI.Apply(mesh.GetPrim()).Bind(
                physics_material,
                UsdShade.Tokens.weakerThanDescendants,
                MaterialPurpose.PHYSICS,
            )

    def add_physics_material(
        self, *, stage: Usd.Stage, path: str, body: Body
    ) -> UsdShade.Material | None:
        """
        :param stage: The stage.
        :param path: Where the material goes.
        :param body: The body of the piece it is for.
        :return: A physics material as slippery as :attr:`fruit`, whose compliant
            contacts, if the fruit has a texture, sink in as far per newton as its
            standard press, critically damped for the piece's mass; None without a
            fruit.
        """
        if self.fruit is None:
            return None
        material = UsdShade.Material.Define(stage, path)
        physics = UsdPhysics.MaterialAPI.Apply(material.GetPrim())
        physics.CreateStaticFrictionAttr(self.fruit.sliding_friction)
        physics.CreateDynamicFrictionAttr(self.fruit.sliding_friction)
        physics.CreateRestitutionAttr(self.restitution)
        texture = self.fruit.texture
        if texture is None:
            return material
        stiffness = texture.firmness / texture.texture.press_depth
        prim = material.GetPrim()
        prim.AddAppliedSchema(PhysxMaterialName.API)
        prim.CreateAttribute(PhysxMaterialName.STIFFNESS, Sdf.ValueTypeNames.Float).Set(
            stiffness
        )
        prim.CreateAttribute(PhysxMaterialName.DAMPING, Sdf.ValueTypeNames.Float).Set(
            2.0 * math.sqrt(stiffness * body.inertial.mass)
        )
        return material

    def add_adhesions(self, *, stage: Usd.Stage) -> None:
        """
        Join each two pieces of :attr:`fruit` that stick together by a fixed joint at
        the point they stick at, which breaks once it carries more force or torque than
        they stick with.

        :param stage: The stage.
        """
        if self.fruit is None:
            return
        for adhesion in self.fruit.adhesions:
            joint = UsdPhysics.FixedJoint.Define(
                stage, f"{StagePath.ADHESIONS}/{adhesion.name}"
            )
            joint.CreateBody0Rel().SetTargets(
                [Sdf.Path(f"{StagePath.WORLD}/{adhesion.held}")]
            )
            joint.CreateBody1Rel().SetTargets(
                [Sdf.Path(f"{StagePath.WORLD}/{adhesion.holder}")]
            )
            # Both bodies have the frame of the fruit they were cut from.
            anchor = Gf.Vec3f(*adhesion.anchor)
            joint.CreateLocalPos0Attr(anchor)
            joint.CreateLocalPos1Attr(anchor)
            joint.CreateLocalRot0Attr(Gf.Quatf(1.0))
            joint.CreateLocalRot1Attr(Gf.Quatf(1.0))
            joint.CreateBreakForceAttr(adhesion.break_force)
            joint.CreateBreakTorqueAttr(adhesion.break_torque)

    # %% labels

    def label(self, *, prim: Usd.Prim, annotation: SemanticAnnotation) -> None:
        """
        Label a prim with what its annotation says it is, as Isaac Sim's synthetic data
        and the semantic digital twin's USD parser read it, and give it the annotation's
        class and qualities in the semantic digital twin's namespace, as cramera reads
        them.

        :param prim: The prim.
        :param annotation: Its annotation in :attr:`fruit_world`.
        """
        class_name = type(annotation).__name__
        UsdSemantics.LabelsAPI.Apply(prim, LabelTaxonomy.CLASS).CreateLabelsAttr().Set(
            [re.sub(r"(?<!^)(?=[A-Z])", "_", class_name).lower()]
        )
        values: dict[str, str | float] = {SemanticAttributeName.CLASS: class_name}
        if isinstance(annotation, HasQualities):
            for quality in annotation.qualities:
                values.update(self.quality_values(quality=quality))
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

    @staticmethod
    def quality_values(*, quality: Quality) -> dict[str, str | float]:
        """
        :param quality: A quality of an annotation.
        :return: The value of each of its quantities known as a single number, by the
            name of its attribute, named after the quality in lower camel case, and the
            stage of a ripeness.
        """
        match quality:
            case MaterialElasticity():
                intervals = {
                    SemanticAttributeName.YOUNGS_MODULUS: quality.youngs_modulus,
                    SemanticAttributeName.POISSONS_RATIO: quality.poissons_ratio,
                }
            case PhysicalQuantity() | Ripeness():
                class_name = type(quality).__name__
                intervals = {class_name[0].lower() + class_name[1:]: quality.value}
            case _:
                intervals = {}
        values: dict[str, str | float] = {
            name: interval.lower
            for name, interval in intervals.items()
            if interval.is_singleton()
        }
        if isinstance(quality, Ripeness):
            values[SemanticAttributeName.RIPENESS_STAGE] = quality.stage.name.lower()
        return values

    # %% meshes and rotations

    @staticmethod
    def add_mesh(
        *, stage: Usd.Stage, path: str, vertices: np.ndarray, triangles: np.ndarray
    ) -> UsdGeom.Mesh:
        """
        :param stage: The stage.
        :param path: Where on the stage the mesh goes.
        :param vertices: The mesh's vertices in the frame of the prim it goes under,
            one per row, in metres.
        :param triangles: Its triangles, as the indices of their vertices.
        :return: The mesh, added to the stage.
        """
        mesh = UsdGeom.Mesh.Define(stage, path)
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

    @staticmethod
    def rotation_quaternion(*, rotation: np.ndarray) -> np.ndarray:
        """
        :param rotation: A rotation matrix.
        :return: The rotation as a unit quaternion, scalar first.
        """
        quaternion = np.zeros(4)
        mujoco.mju_mat2Quat(quaternion, np.ascontiguousarray(rotation).ravel())
        return quaternion
