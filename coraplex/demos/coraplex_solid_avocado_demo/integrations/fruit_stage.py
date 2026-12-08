"""
The pieces of a fruit as a USD stage that Isaac Sim can open and simulate: each a rigid
body labelled with what it is, its parts painted as the fruit looks, colliding as
slippery and as soft as the fruit is, and joined to the pieces it sticks to.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from fruit.appearance import PartSurface
from fruit.cutting import CuttableFruit, FruitPiece
from fruit.fruit_material import FruitMaterial
from pxr import (
    Gf,
    Usd,
    UsdGeom,
    UsdLux,
    UsdPhysics,
    UsdShade,
)
from scipy.spatial.transform import Rotation
from semantic_digital_twin.world import Body
from semantic_digital_twin.world_description.geometry import Color

from integrations.fruit_prims import FruitPrims, StagePath
from integrations.fruit_world import FruitWorld

# %% names on the stage


# %% the stage


@dataclass(kw_only=True)
class FruitStage:
    """
    A USD stage, in metres with z up, holding each piece of a :class:`FruitWorld` as a
    rigid body where it is now, weighing what it weighs.

    Its parts are meshes that are only seen, and the convex shapes it collides through
    are meshes only collided with.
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
        default_factory=lambda: Color.from_red_green_blue(
            red=0.72, green=0.68, blue=0.62, opacity=1.0
        )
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
    Share of its speed a piece keeps when it bounces.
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
    Rotation of the light from one direction about x, then y, then z, in degrees.
    """

    def write(self, *, path: Path) -> None:
        """
        Write the stage, of the pieces as they are now, to a file, and the paintings of
        the fruit's materials into a folder named after it next to it. The stage is lit
        from all round and, casting shadows, from one direction, and has a static floor
        at :attr:`floor_height` if one is given.

        :param path: The file; its extension, such as ``.usda`` or ``.usd``, chooses the
            format.
        """
        stage = Usd.Stage.CreateInMemory()
        prims = FruitPrims(
            stage=stage,
            paintings_folder=path.parent / f"{path.stem}_paintings",
            stage_folder=path.parent,
            restitution=self.restitution,
        )
        UsdGeom.SetStageMetersPerUnit(stage, 1.0)
        UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
        stage.SetDefaultPrim(UsdGeom.Xform.Define(stage, StagePath.WORLD).GetPrim())
        scene = UsdPhysics.Scene.Define(stage, StagePath.PHYSICS)
        scene.CreateGravityDirectionAttr(Gf.Vec3f(0.0, 0.0, -1.0))
        scene.CreateGravityMagnitudeAttr(self.gravity)
        UsdLux.DomeLight.Define(stage, StagePath.SKY).CreateIntensityAttr(
            self.sky_intensity
        )
        sun = UsdLux.DistantLight.Define(stage, StagePath.SUN)
        sun.CreateIntensityAttr(self.sun_intensity)
        sun.AddRotateXYZOp().Set(Gf.Vec3f(*self.sun_rotation))
        if self.floor_height is not None:
            half = self.floor_size / 2.0
            floor = prims.add_mesh(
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
            floor.CreateDisplayColorAttr(
                [Gf.Vec3f(*self.floor_colour.to_red_green_blue())]
            )
            floor.AddTranslateOp().Set(Gf.Vec3d(0.0, 0.0, self.floor_height))
            UsdPhysics.CollisionAPI.Apply(floor.GetPrim())
            UsdPhysics.MeshCollisionAPI.Apply(floor.GetPrim()).CreateApproximationAttr(
                UsdPhysics.Tokens.none
            )
        looks = (
            {}
            if self.fruit is None or self.fruit.look is None
            else {
                material: prims.add_look(material=material, tissue=tissue)
                for material, tissue in self.fruit.look.tissues.items()
            }
        )
        for piece, connection in self.fruit_world.connections.items():
            self.add_piece(prims=prims, piece=piece, body=connection.child, looks=looks)
        if self.fruit is not None:
            for adhesion in self.fruit.adhesions:
                prims.add_adhesion(adhesion=adhesion)
        stage.Export(str(path))

    # %% pieces

    def add_piece(
        self,
        *,
        prims: FruitPrims,
        piece: FruitPiece,
        body: Body,
        looks: dict[FruitMaterial, UsdShade.Material],
    ) -> None:
        """
        Add a piece's rigid body, its parts and its collision shapes to a stage, the
        body and the parts labelled with what they are.

        :param prims: Writes the prims into the stage.
        :param piece: The piece.
        :param body: The piece's body in :attr:`fruit_world`.
        :param looks: The stage's material for each material of the fruit, if painted.
        """
        world = self.fruit_world.world
        path = f"{StagePath.WORLD}/{body.name.name}"
        transform = world.compute_forward_kinematics_np(root=world.root, tip=body)
        inertial = body.inertial
        prims.add_rigid_body(
            path=path,
            position=transform[:3, 3],
            quaternion=Rotation.from_matrix(transform[:3, :3]).as_quat(
                scalar_first=True
            ),
            mass=inertial.mass,
            centre=inertial.center_of_mass.to_np(),
            inertia=inertial.inertia.data,
        )
        parts = {f"{piece.body_name}_{part.material}": part for part in piece.parts}
        for part_body in body.child_kinematic_structure_entities:
            part = parts[part_body.name.name]
            [shape] = part_body.visual.shapes
            look = looks.get(part.material)
            surface = (
                PartSurface.from_triangle_mesh(
                    mesh=shape.mesh_in_frame(target_frame=body)
                )
                if look is None
                else self.fruit.look.part_surface(
                    material=part.material, solid=part.solid
                )
            )
            prims.add_part_mesh(
                path=f"{path}/{part_body.name.name}",
                surface=surface,
                look=look,
                colour=shape.color.to_red_green_blue(),
            )
        prims.add_colliders(
            path=path,
            meshes=[
                shape.mesh_in_frame(target_frame=body)
                for shape in body.collision.shapes
            ],
            friction=(
                None if self.fruit is None else self.fruit.simulation.sliding_friction
            ),
            texture=None if self.fruit is None else self.fruit.texture,
            mass=inertial.mass,
        )
        prims.describe_piece(path=path, annotation=self.fruit_world.annotations[piece])
