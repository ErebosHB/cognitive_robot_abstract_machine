"""
The solid avocado demonstrations' scene built on Isaac Sim's live stage: the avocado
read from its MuJoCo model, the board and poles as static colliders, the tools as
kinematic bodies, a floor and studio lights.

.. warning:: Import this module only once :class:`isaacsim.SimulationApp` has started,
    as Isaac Sim's modules need it.
"""

from __future__ import annotations

import tempfile
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path

import carb
import mujoco
import numpy as np
import omni.usd
import trimesh
from demos.exceptions import StudioShapeNotBuilt
from demos.avocado_model import AvocadoMeshes
from demos.studio import (
    LedTool,
    SceneName,
    SimulatorName,
    Studio,
    StudioBox,
    StudioCapsule,
    StudioEllipsoid,
    StudioMesh,
    StudioScene,
    StudioShape,
)
from fruit.appearance import PartSurface
from fruit.cutting import BodyPose, FruitPart, FruitPiece
from fruit.mujoco_simulation import MuJoCoFruitSimulation
from fruit.simulation import PaintedPart, PieceBody
from isaacsim import SimulationApp
from krrood.patterns.classproperty import classproperty
from pxr import Gf, PhysxSchema, UsdGeom, UsdLux, UsdPhysics, UsdShade

from integrations.fruit_prims import FruitPrims, MaterialPurpose, StagePath
from integrations.fruit_world import FruitWorld
from integrations.isaac_simulation import IsaacFruitSimulation
from integrations.stage_recording import StageRecording

# %% names


class PhysxSettingName(StrEnum):
    """
    The settings of Isaac Sim's PhysX the simulation relies on.
    """

    POSES_TO_STAGE = "/physics/updateToUsd"
    """
    Whether PhysX writes the bodies' poses back to the stage after each step.
    """

    VELOCITIES_TO_STAGE = "/physics/updateVelocitiesToUsd"
    """
    Whether PhysX writes the bodies' velocities back to the stage after each step.
    """


# %% the studio


@dataclass(kw_only=True)
class IsaacStudio(Studio):
    """
    Builds the scene on Isaac Sim's stage, replacing whatever it held, and hands it to
    PhysX stepping on the CPU.
    """

    app: SimulationApp
    """
    The running Isaac Sim.
    """

    paintings_folder: Path = field(
        default_factory=lambda: Path(tempfile.mkdtemp(prefix="avocado_paintings_"))
    )
    """
    The folder the paintings of the avocado are written into for the stage to show.
    """

    gravity: float = 9.81
    """
    The acceleration of gravity, pointing down, in metres per second squared.
    """

    floor_size: float = 6.0
    """
    The length of the floor's sides, in metres.
    """

    floor_colour: tuple[float, float, float] = (0.82, 0.82, 0.8)
    """
    The colour of the floor.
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

    stage_folder: Path | None = None
    """
    The folder of the file the stage will be written to, which it refers to the
    paintings from; None for a stage that refers to them by their absolute paths.
    """

    records_stage: bool = False
    """
    Whether the simulation records the run on a stage of its own, for Isaac Sim to play
    it back.
    """

    @classproperty
    def simulator_name(cls) -> SimulatorName:
        return SimulatorName.ISAAC_SIM

    def build(self, *, scene: StudioScene) -> IsaacFruitSimulation:
        avocado = self.read_avocado(scene=scene)
        parts = avocado.fruit_parts(body_name=SceneName.AVOCADO)
        settings = carb.settings.get_settings()
        settings.set(PhysxSettingName.POSES_TO_STAGE, True)
        settings.set(PhysxSettingName.VELOCITIES_TO_STAGE, True)
        context = omni.usd.get_context()
        context.new_stage()
        stage = context.get_stage()
        UsdGeom.SetStageMetersPerUnit(stage, 1.0)
        UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
        stage.SetDefaultPrim(UsdGeom.Xform.Define(stage, StagePath.WORLD).GetPrim())
        physics_scene = UsdPhysics.Scene.Define(stage, StagePath.PHYSICS)
        physics_scene.CreateGravityDirectionAttr(Gf.Vec3f(0.0, 0.0, -1.0))
        physics_scene.CreateGravityMagnitudeAttr(self.gravity)
        physx_scene = PhysxSchema.PhysxSceneAPI.Apply(physics_scene.GetPrim())
        physx_scene.CreateTimeStepsPerSecondAttr(round(1.0 / avocado.time_step))
        physx_scene.CreateEnableGPUDynamicsAttr(False)
        UsdLux.DomeLight.Define(stage, StagePath.SKY).CreateIntensityAttr(
            self.sky_intensity
        )
        sun = UsdLux.DistantLight.Define(stage, StagePath.SUN)
        sun.CreateIntensityAttr(self.sun_intensity)
        sun.AddRotateXYZOp().Set(Gf.Vec3f(*self.sun_rotation))
        prims = FruitPrims(
            stage=stage,
            paintings_folder=self.paintings_folder,
            stage_folder=self.stage_folder,
        )
        self.add_floor(prims=prims, height=scene.floor_height)
        for number, shape in enumerate(scene.shapes):
            self.add_shape(
                prims=prims,
                path=f"{StagePath.WORLD}/studio/{shape.name or f'shape_{number}'}",
                shape=shape,
            )
        simulation = IsaacFruitSimulation(
            app=self.app,
            prims=prims,
            fruit_body_name=SceneName.AVOCADO,
            whole_fruit_parts=parts,
            part_colours={
                part.geom_class: avocado.part_colour(part=part) for part in parts
            },
            fruit_friction=avocado.sliding_friction,
            step_duration=avocado.time_step,
            recording=StageRecording(stage=stage) if self.records_stage else None,
        )
        simulation.add_piece_body(
            body=PieceBody(
                name=SceneName.AVOCADO,
                pose=scene.avocado_pose,
                held=False,
                distribution=FruitPiece(
                    body_name=SceneName.AVOCADO, parts=parts
                ).mass_distribution(),
                parts=[
                    PaintedPart(
                        part=part,
                        surface=PartSurface.from_triangle_mesh(
                            mesh=FruitPart.triangle_mesh_of(solid=part.solid)
                        ),
                    )
                    for part in parts
                ],
                collision_surfaces=[
                    PartSurface.from_triangle_mesh(mesh=mesh)
                    for mesh in self.convex_shapes(avocado=avocado)
                ],
                texture=None,
            )
        )
        for tool in scene.tools:
            self.add_tool(simulation=simulation, tool=tool)
        simulation.start()
        return simulation

    def write_stage(self, *, path: Path, fruit_world: FruitWorld) -> None:
        """
        Write the stage Isaac Sim has open, as the simulation has left it, to a file
        that Isaac Sim can open and simulate, each piece and its parts labelled with
        what they are, as :class:`integrations.fruit_stage.FruitStage` labels them.

        :param path: The file; its extension, such as ``.usda`` or ``.usd``, chooses
            the format.
        :param fruit_world: The world of the pieces, up to date with the simulation.
        """
        stage = omni.usd.get_context().get_stage()
        prims = FruitPrims(
            stage=stage,
            paintings_folder=self.paintings_folder,
            stage_folder=self.stage_folder,
        )
        for piece, annotation in fruit_world.annotations.items():
            prims.describe_piece(
                path=f"{StagePath.WORLD}/{piece.body_name}", annotation=annotation
            )
        stage.Export(str(path))

    def read_avocado(self, *, scene: StudioScene) -> MuJoCoFruitSimulation:
        """
        :param scene: The scene, whose pit seed varies the avocado.
        :return: The avocado alone, as its MuJoCo model describes it, with its random
            pit.
        """
        spec = AvocadoMeshes().spec()
        if scene.random_pit is not None:
            scene.random_pit.apply_to(
                spec=spec, body_name=SceneName.AVOCADO, seed=scene.pit_seed
            )
        model = spec.compile()
        return MuJoCoFruitSimulation(spec=spec, model=model, data=mujoco.MjData(model))

    @staticmethod
    def convex_shapes(*, avocado: MuJoCoFruitSimulation) -> list[trimesh.Trimesh]:
        """
        :param avocado: The avocado alone, its parts read.
        :return: The convex shapes the whole avocado collides through besides the parts
            that collide as they are, in the frame of its body.
        """
        return [
            avocado.mesh_in_body_frame(
                geom_id=mujoco.mj_name2id(
                    avocado.model, mujoco.mjtObj.mjOBJ_GEOM, geom.name
                )
            )
            for geom in avocado.spec.body(SceneName.AVOCADO).geoms
            if geom.classname.name == avocado.collision_class
        ]

    # %% the studio's things

    def add_floor(self, *, prims: FruitPrims, height: float) -> None:
        """
        Add a static floor, a mesh, as Isaac Sim's renderer draws no plane.

        :param prims: Writes into the stage.
        :param height: The height the floor lies at, in metres.
        """
        half = self.floor_size / 2.0
        floor = prims.add_mesh(
            path=StagePath.FLOOR,
            vertices=np.array(
                [
                    [-half, -half, height],
                    [half, -half, height],
                    [half, half, height],
                    [-half, half, height],
                ]
            ),
            triangles=np.array([[0, 1, 2], [0, 2, 3]]),
        )
        floor.CreateDisplayColorAttr([Gf.Vec3f(*self.floor_colour)])
        UsdPhysics.CollisionAPI.Apply(floor.GetPrim())
        UsdPhysics.MeshCollisionAPI.Apply(floor.GetPrim()).CreateApproximationAttr(
            UsdPhysics.Tokens.none
        )

    def add_tool(self, *, simulation: IsaacFruitSimulation, tool: LedTool) -> None:
        """
        Add a tool as a kinematic rigid body that touches nothing but the pieces that
        move freely, through its shapes that touch the fruit, with its sites at its
        frame's origin.

        :param simulation: The simulation to track the tool's body.
        :param tool: The tool.
        """
        path = f"{StagePath.WORLD}/{tool.name}"
        body = UsdGeom.Xform.Define(simulation.stage, path)
        body.AddTranslateOp(UsdGeom.XformOp.PrecisionDouble).Set(
            Gf.Vec3d(*tool.position)
        )
        body.AddOrientOp(UsdGeom.XformOp.PrecisionDouble).Set(
            Gf.Quatd(*tool.quaternion)
        )
        UsdPhysics.RigidBodyAPI.Apply(body.GetPrim()).CreateKinematicEnabledAttr(True)
        for number, shape in enumerate(tool.shapes):
            shape_path = f"{path}/{shape.name or f'shape_{number}'}"
            self.add_shape(prims=simulation.prims, path=shape_path, shape=shape)
            if shape.touches_fruit and not shape.collides:
                simulation.fruit_touching_shapes.setdefault(tool.name, []).append(
                    shape_path
                )
        simulation.add_led_body(
            body_name=tool.name,
            path=path,
            pose=BodyPose(
                position=np.array(tool.position, dtype=float),
                quaternion=np.array(tool.quaternion, dtype=float),
                velocity=np.zeros(6),
            ),
        )
        for site_name in tool.site_names:
            simulation.site_bodies[site_name] = tool.name

    def add_shape(self, *, prims: FruitPrims, path: str, shape: StudioShape) -> None:
        """
        :param prims: Writes into the stage.
        :param path: Where the shape goes, under the prim of its frame.
        :param shape: The shape, in that frame; one that collides or touches the fruit
            gets a collider, and one that collides a physics material with its friction.
        :raises StudioShapeNotBuilt: For a kind of shape Isaac Sim has no prim for here.
        """
        stage = prims.stage
        match shape:
            case StudioBox():
                geometry = UsdGeom.Cube.Define(stage, path)
                geometry.CreateSizeAttr(2.0)
                geometry.AddTranslateOp().Set(Gf.Vec3d(*shape.centre))
                geometry.AddScaleOp().Set(Gf.Vec3f(*shape.half_size))
            case StudioEllipsoid():
                geometry = UsdGeom.Sphere.Define(stage, path)
                geometry.CreateRadiusAttr(1.0)
                geometry.AddTranslateOp().Set(Gf.Vec3d(*shape.centre))
                geometry.AddScaleOp().Set(Gf.Vec3f(*shape.half_size))
            case StudioCapsule():
                along = np.asarray(shape.end, dtype=float) - shape.start
                geometry = UsdGeom.Capsule.Define(stage, path)
                geometry.CreateAxisAttr(UsdGeom.Tokens.z)
                geometry.CreateRadiusAttr(shape.radius)
                geometry.CreateHeightAttr(float(np.linalg.norm(along)))
                geometry.AddTranslateOp().Set(
                    Gf.Vec3d(*((shape.start + shape.end) / 2))
                )
                geometry.AddOrientOp().Set(
                    Gf.Quatf(
                        Gf.Rotation(Gf.Vec3d(0.0, 0.0, 1.0), Gf.Vec3d(*along)).GetQuat()
                    )
                )
            case StudioMesh():
                geometry = prims.add_mesh(
                    path=path,
                    vertices=np.asarray(shape.surface.vertices),
                    triangles=np.asarray(shape.surface.faces),
                )
            case _:
                raise StudioShapeNotBuilt(
                    shape_kind=type(shape).__name__,
                    studio_kind=type(self).__name__,
                )
        geometry.CreateDisplayColorAttr([Gf.Vec3f(*shape.material.colour[:3])])
        if not shape.shown:
            geometry.MakeInvisible()
        if not (shape.collides or shape.touches_fruit):
            return
        UsdPhysics.CollisionAPI.Apply(geometry.GetPrim())
        if shape.friction is None or not shape.collides:
            return
        material = UsdShade.Material.Define(stage, f"{path}_physics_material")
        physics = UsdPhysics.MaterialAPI.Apply(material.GetPrim())
        physics.CreateStaticFrictionAttr(shape.friction[0])
        physics.CreateDynamicFrictionAttr(shape.friction[0])
        UsdShade.MaterialBindingAPI.Apply(geometry.GetPrim()).Bind(
            material, UsdShade.Tokens.weakerThanDescendants, MaterialPurpose.PHYSICS
        )
