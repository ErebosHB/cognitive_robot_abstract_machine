"""
A cuttable fruit's simulation in Isaac Sim's PhysX, on the live USD stage. PhysX takes
bodies, joints and changes of pose while it simulates, so changes take effect at once.

.. warning:: Import this module only once :class:`isaacsim.SimulationApp` has started,
    as Isaac Sim's modules need it.
"""

from __future__ import annotations

import dataclasses
import math
from dataclasses import dataclass, field
from enum import StrEnum

import carb
import numpy as np
import omni.usd
import trimesh
from fruit.cutting import BodyPose, ContactPatch, FruitPart
from fruit.exceptions import FruitPartNotFound, UnstableSimulation
from fruit.simulation import (
    Frame,
    FruitSimulation,
    PaintedPart,
    PieceBody,
    SimulationViewer,
    Wrench,
)
from isaacsim import SimulationApp
from isaacsim.core.utils.viewports import set_camera_view
from omni.physx import (
    get_physx_interface,
    get_physx_scene_query_interface,
    get_physx_simulation_interface,
)
from omni.physx.bindings._physx import ContactEventType
from pxr import (
    Gf,
    PhysicsSchemaTools,
    PhysxSchema,
    Sdf,
    Usd,
    UsdGeom,
    UsdPhysics,
    UsdShade,
)
from typing_extensions import TYPE_CHECKING

from integrations.fruit_prims import FruitPrims, PieceCollider, StagePath

if TYPE_CHECKING:
    from fruit.adhesion import Adhesion
    from fruit.appearance import FruitLook
    from fruit.fruit_material import FruitMaterial
    from fruit.texture import FruitTexture

    from integrations.stage_recording import StageRecording

# %% names


class PhysxBodyName(StrEnum):
    """
    The attributes of a rigid body PhysX reads, and writes back after each step.
    """

    LINEAR_VELOCITY = "physics:velocity"
    """
    The velocity of the centre of mass in the world, in metres per second.
    """

    ANGULAR_VELOCITY = "physics:angularVelocity"
    """
    The angular velocity in the world, in degrees per second.
    """

    TRANSLATE = "xformOp:translate"
    """
    The position of the body's frame.
    """

    ORIENT = "xformOp:orient"
    """
    The orientation of the body's frame.
    """

    KINEMATIC = "physics:kinematicEnabled"
    """
    Whether the body is moved by hand instead of by forces.
    """


class JointAxisName(StrEnum):
    """
    The axes of a joint USD's physics schema drives.
    """

    ACROSS_X = "transX"
    ACROSS_Y = "transY"
    ACROSS_Z = "transZ"
    ABOUT_X = "rotX"
    ABOUT_Y = "rotY"
    ABOUT_Z = "rotZ"


class DriveKind(StrEnum):
    """
    How a joint's drive acts.
    """

    ACCELERATION = "acceleration"
    """
    It accelerates the bodies as its stiffness and damping say, whatever they weigh.
    """


class StageGroupPath(StrEnum):
    """
    Where the prims the simulation adds besides pieces lie.
    """

    HINGES = "/World/hinges"
    """
    The joints of pieces hinged together.
    """


# %% bodies


@dataclass(kw_only=True)
class IsaacBody:
    """
    A rigid body on the stage that the simulation keeps track of.
    """

    path: str
    """
    Where its prim lies on the stage.
    """

    mass: float
    """
    Its mass, in kilograms.
    """

    centre: np.ndarray
    """
    Its centre of mass in its frame, in metres.
    """

    inertia: np.ndarray
    """
    Its 3x3 inertia tensor about its centre of mass, in its frame's axes, in kilogram
    square metres.
    """

    kinematic: bool
    """
    Whether it is fixed in place or led by hand instead of moving under forces.
    """

    collision_meshes: list[trimesh.Trimesh] = field(default_factory=list)
    """
    The shapes it collides through, in its frame.
    """

    colliders: list[PieceCollider] = field(default_factory=list)
    """
    The prims of :attr:`collision_meshes`, in the same order, with their cores.
    """


@dataclass(kw_only=True)
class Hinge:
    """
    Two pieces joined so that they turn about the line between two points.
    """

    joint_path: str
    """
    Where the revolute joint lies on the stage.
    """

    anchors: list[np.ndarray]
    """
    The two ends of the line, in the frame both bodies shared when they were joined.
    """


# %% the simulation


@dataclass(kw_only=True)
class IsaacFruitSimulation(FruitSimulation):
    """
    A fruit on Isaac Sim's live stage, simulated by PhysX step by step without the
    timeline. A body fixed in place or led by hand is a kinematic rigid body; a site
    is the frame of the body it is on.
    """

    app: SimulationApp
    """
    The running Isaac Sim, which draws the stage.
    """

    prims: FruitPrims
    """
    Writes the prims of the pieces into the live stage.
    """

    fruit_body_name: str
    """
    The name of the body of the whole fruit.
    """

    whole_fruit_parts: list[FruitPart]
    """
    The parts of the whole fruit, in the frame of its body.
    """

    part_colours: dict[str, np.ndarray]
    """
    The plain colour of the parts of each class, as red, green, blue and alpha.
    """

    fruit_friction: float
    """
    How hard the fruit's convex shapes resist sliding, as a coefficient of friction.
    """

    step_duration: float = 0.002
    """
    The simulated time of one step, in seconds.
    """

    recording: StageRecording | None = None
    """
    Records the stage after each step, for Isaac Sim to play the run back; None records
    nothing.
    """

    site_bodies: dict[str, str] = field(default_factory=dict)
    """
    The name of the body each site is on, by the site's name.
    """

    convex_hull_vertex_limit: int = 255
    """
    The most vertices PhysX keeps of a convex shape.
    """

    bodies: dict[str, IsaacBody] = field(init=False, default_factory=dict)
    """
    The rigid bodies the simulation tracks, by their names.
    """

    led_poses: dict[str, BodyPose] = field(init=False, default_factory=dict)
    """
    Where each body led by hand was last moved, by its name.
    """

    wrenches: dict[str, Wrench] = field(init=False, default_factory=dict)
    """
    The force and torque each body is pushed with at every step, by its name.
    """

    adhesion_joints: dict[str, str] = field(init=False, default_factory=dict)
    """
    The path of the joint of each adhesion, by the adhesion's name.
    """

    hinges: dict[str, dict[str, Hinge]] = field(init=False, default_factory=dict)
    """
    The hinges, by the name of the first body and then of the second.
    """

    inactive_joints: dict[str, list[str]] = field(init=False, default_factory=dict)
    """
    The names of the two bodies each joint joins that waits inactive for either to move
    freely, by the joint's path.
    """

    looks: dict[FruitMaterial, UsdShade.Material] = field(
        init=False, default_factory=dict
    )
    """
    The painted material of each of the fruit's materials, once painted.
    """

    shapes_of_cores: dict[int, int] = field(init=False, default_factory=dict)
    """
    The convex shape each core of a piece belongs to, both by PhysX's number of their
    prim paths.
    """

    contact_report: tuple[list, list] = field(
        init=False, default_factory=lambda: ([], [])
    )
    """
    The contact report PhysX gave for the last step: a header per pair of colliders that
    touched and the contacts all headers point into.
    """

    body_names_by_id: dict[int, str] = field(init=False, default_factory=dict)
    """
    The name of each body a contact report named, by the id PhysX names it by.
    """

    poses: dict[str, BodyPose] = field(init=False, default_factory=dict)
    """
    The pose of each body read since the last step or change, by its name.
    """

    elapsed: float = field(init=False, default=0.0)
    """
    The simulated time so far, in seconds.
    """

    fruit_touching_shapes: dict[str, list[str]] = field(
        init=False, default_factory=dict
    )
    """
    Where the prims of each led body's shapes that touch the fruit's pieces though
    nothing else lie, by the body's name.
    """

    passing: dict[str, frozenset[str]] = field(init=False, default_factory=dict)
    """
    The names of the pieces' bodies each led body passes through, by its name, as
    :meth:`let_bodies_pass` last gave them.
    """

    @property
    def stage(self) -> Usd.Stage:
        """
        The live stage.
        """
        return self.prims.stage

    def start(self) -> None:
        """
        Let PhysX take up the stage as built.
        """
        get_physx_interface().start_simulation()

    # %% time

    @property
    def time_step(self) -> float:
        return self.step_duration

    @property
    def time(self) -> float:
        return self.elapsed

    def step(self) -> None:
        """
        Push the bodies with their wrenches, advance PhysX by one step, keep its contact
        report and record the stage if :attr:`recording` asks; see
        :meth:`FruitSimulation.step`.
        """
        simulation = get_physx_simulation_interface()
        stage_id = omni.usd.get_context().get_stage_id()
        for body_name, wrench in self.wrenches.items():
            body = self.bodies[body_name]
            prim_id = PhysicsSchemaTools.sdfPathToInt(body.path)
            centre = self.centre_of_mass(body_name=body_name)
            simulation.apply_force_at_pos(
                stage_id,
                prim_id,
                carb.Float3(*wrench.force),
                carb.Float3(*centre),
                "Force",
            )
            simulation.apply_torque(stage_id, prim_id, carb.Float3(*wrench.torque))
        simulation.simulate(self.step_duration, self.elapsed)
        simulation.fetch_results()
        self.elapsed += self.step_duration
        self.poses.clear()
        self.contact_report = get_physx_simulation_interface().get_contact_report()
        physx = get_physx_interface()
        for body in self.bodies.values():
            if body.kinematic:
                continue
            position = physx.get_rigidbody_transformation(body.path)["position"]
            if not all(math.isfinite(coordinate) for coordinate in position):
                raise UnstableSimulation(simulation_time=self.elapsed)
        if self.recording is not None:
            self.recording.record(time=self.elapsed)

    # %% the whole fruit

    def fruit_parts(self, *, body_name: str) -> list[FruitPart]:
        if body_name != self.fruit_body_name:
            raise FruitPartNotFound(part_name=body_name)
        return self.whole_fruit_parts

    def paint_fruit(
        self, *, body_name: str, look: FruitLook, parts: list[PaintedPart]
    ) -> None:
        self.looks = {
            material: self.prims.add_look(material=material, tissue=tissue)
            for material, tissue in look.tissues.items()
        }
        path = self.bodies[body_name].path
        for painted in parts:
            part_path = f"{path}/{body_name}_{painted.part.material}"
            self.stage.RemovePrim(part_path)
            self.prims.add_part_mesh(
                path=part_path,
                surface=painted.surface,
                look=self.looks.get(painted.part.material),
                colour=tuple(self.part_colour(part=painted.part)[:3]),
            )

    def soften_fruit(
        self, *, body_name: str, mass: float, texture: FruitTexture
    ) -> None:
        """
        Make the compliant contacts of the fruit's convex shapes as soft as its texture,
        with stiffer cores; see :meth:`FruitSimulation.soften_fruit`.
        """
        body = self.bodies[body_name]
        self.prims.soften_colliders(
            path=body.path,
            colliders=body.colliders,
            meshes=body.collision_meshes,
            friction=self.fruit_friction,
            texture=texture,
            mass=mass,
        )
        self.track_colliders(colliders=body.colliders)

    @property
    def sliding_friction(self) -> float:
        return self.fruit_friction

    def part_colour(self, *, part: FruitPart) -> np.ndarray:
        return self.part_colours[part.geom_class]

    def collision_meshes(self, *, body_name: str) -> list[trimesh.Trimesh]:
        return self.bodies[body_name].collision_meshes

    # %% bodies

    def body_pose(self, *, body_name: str) -> BodyPose:
        """
        See :meth:`FruitSimulation.body_pose`; the velocity is that of the body's
        frame, linear in the world's axes and angular in the body's.
        """
        known = self.poses.get(body_name)
        if known is not None:
            return BodyPose(
                position=known.position.copy(),
                quaternion=known.quaternion.copy(),
                velocity=known.velocity.copy(),
            )
        body = self.bodies[body_name]
        transform = get_physx_interface().get_rigidbody_transformation(body.path)
        x, y, z, w = transform["rotation"]
        pose = BodyPose(
            position=np.array(transform["position"], dtype=float),
            quaternion=np.array([w, x, y, z], dtype=float),
            velocity=np.zeros(6),
        )
        self.poses[body_name] = pose
        if body.kinematic:
            return self.body_pose(body_name=body_name)
        prim = self.stage.GetPrimAtPath(body.path)
        rotation = pose.rotation()
        angular = np.radians(
            np.array(
                prim.GetAttribute(PhysxBodyName.ANGULAR_VELOCITY).Get() or (0, 0, 0)
            )
        )
        centre_velocity = np.array(
            prim.GetAttribute(PhysxBodyName.LINEAR_VELOCITY).Get() or (0, 0, 0)
        )
        pose.velocity = np.concatenate(
            [
                centre_velocity - np.cross(angular, rotation @ body.centre),
                rotation.T @ angular,
            ]
        )
        return self.body_pose(body_name=body_name)

    def centre_of_mass(self, *, body_name: str) -> np.ndarray:
        pose = self.body_pose(body_name=body_name)
        return pose.position + pose.rotation() @ self.bodies[body_name].centre

    def moves_freely(self, *, body_name: str) -> bool:
        return not self.bodies[body_name].kinematic

    def body_mass(self, *, body_name: str) -> float:
        return self.bodies[body_name].mass

    def body_inertia(self, *, body_name: str) -> np.ndarray:
        rotation = self.body_pose(body_name=body_name).rotation()
        return rotation @ self.bodies[body_name].inertia @ rotation.T

    def point_velocity(self, *, body_name: str, point: np.ndarray) -> np.ndarray:
        pose = self.body_pose(body_name=body_name)
        turning = pose.rotation() @ pose.velocity[3:]
        return pose.velocity[:3] + np.cross(turning, point - pose.position)

    def site_frame(self, *, site_name: str) -> Frame:
        if site_name not in self.site_bodies:
            raise FruitPartNotFound(part_name=site_name)
        pose = self.body_pose(body_name=self.site_bodies[site_name])
        return Frame(position=pose.position, axes=pose.rotation())

    def led_body_pose(self, *, body_name: str) -> BodyPose:
        return self.led_poses[body_name]

    def move_led_body(
        self, *, body_name: str, position: np.ndarray, quaternion: np.ndarray
    ) -> None:
        self.write_frame(body_name=body_name, position=position, quaternion=quaternion)
        self.led_poses[body_name] = BodyPose(
            position=np.array(position, dtype=float),
            quaternion=np.array(quaternion, dtype=float),
            velocity=np.zeros(6),
        )

    def write_frame(
        self, *, body_name: str, position: np.ndarray, quaternion: np.ndarray
    ) -> None:
        """
        :param body_name: The name of a body.
        :param position: Where its frame goes, in the world, in metres.
        :param quaternion: Its orientation, scalar first.
        """
        self.poses.pop(body_name, None)
        prim = self.stage.GetPrimAtPath(self.bodies[body_name].path)
        prim.GetAttribute(PhysxBodyName.TRANSLATE).Set(Gf.Vec3d(*position))
        prim.GetAttribute(PhysxBodyName.ORIENT).Set(Gf.Quatd(*quaternion))

    def put_free_body(self, *, body_name: str, pose: BodyPose) -> None:
        """
        Move the body, let PhysX take the move, then give it the velocity; see
        :meth:`FruitSimulation.put_free_body`.
        """
        self.write_frame(
            body_name=body_name, position=pose.position, quaternion=pose.quaternion
        )
        get_physx_simulation_interface().flush_changes()
        rotation = pose.rotation()
        angular = rotation @ pose.velocity[3:]
        centre_velocity = pose.velocity[:3] + np.cross(
            angular, rotation @ self.bodies[body_name].centre
        )
        prim = self.stage.GetPrimAtPath(self.bodies[body_name].path)
        prim.GetAttribute(PhysxBodyName.LINEAR_VELOCITY).Set(Gf.Vec3f(*centre_velocity))
        prim.GetAttribute(PhysxBodyName.ANGULAR_VELOCITY).Set(
            Gf.Vec3f(*np.degrees(angular))
        )

    def apply_wrench(
        self, *, body_name: str, force: np.ndarray, torque: np.ndarray
    ) -> None:
        pushed = self.wrenches.get(body_name)
        if pushed is None:
            self.wrenches[body_name] = Wrench(
                force=np.array(force), torque=np.array(torque)
            )
            return
        pushed.force = pushed.force + force
        pushed.torque = pushed.torque + torque

    def clear_wrench(self, *, body_name: str) -> None:
        self.wrenches.pop(body_name, None)

    # %% tools passing through pieces

    @property
    def fruit_touching_bodies(self) -> frozenset[str]:
        return frozenset(self.fruit_touching_shapes)

    def let_bodies_pass(self, *, passing: dict[str, frozenset[str]]) -> None:
        """
        Filter out the contacts of each led body with the pieces it passes through, as
        pairs of PhysX's; see :meth:`FruitSimulation.let_bodies_pass`.
        """
        for body_name in self.fruit_touching_shapes:
            passed = passing.get(body_name, frozenset())
            if passed == self.passing.get(body_name, frozenset()):
                continue
            UsdPhysics.FilteredPairsAPI.Apply(
                self.stage.GetPrimAtPath(self.bodies[body_name].path)
            ).GetFilteredPairsRel().SetTargets(
                [
                    Sdf.Path(self.bodies[name].path)
                    for name in sorted(passed)
                    if name in self.bodies
                ]
            )
        self.passing = dict(passing)

    def bodies_reached_into(
        self, *, body_name: str, body_names: frozenset[str]
    ) -> frozenset[str]:
        """
        See :meth:`FruitSimulation.bodies_reached_into`; PhysX overlaps the convex
        hulls of the shapes.
        """
        paths = {
            self.bodies[name].path: name for name in body_names if name in self.bodies
        }
        reached = set()

        def keep(hit: object) -> bool:
            """
            :param hit: A shape PhysX found overlapping.
            :return: That PhysX is to go on looking, having noted the hit's body.
            """
            name = paths.get(hit.rigid_body)
            if name is not None:
                reached.add(name)
            return True

        query = get_physx_scene_query_interface()
        for path in self.fruit_touching_shapes.get(body_name, []):
            query.overlap_shape(
                *PhysicsSchemaTools.encodeSdfPath(Sdf.Path(path)), keep, False
            )
        return frozenset(reached)

    def contact_patches(self, *, ignored_bodies: frozenset[str]) -> list[ContactPatch]:
        """
        See :meth:`FruitSimulation.contact_patches`; one patch per pair of colliders, a
        shape's core counted as the shape.
        """
        headers, contacts = self.contact_report
        sums: dict[tuple[int, int], list[float]] = {}
        names: dict[tuple[int, int], frozenset[str]] = {}
        for header in headers:
            if header.type == ContactEventType.CONTACT_LOST:
                continue
            body_names = frozenset(
                self.actor_body_name(actor=int(actor))
                for actor in (header.actor0, header.actor1)
            )
            if body_names <= ignored_bodies:
                continue
            key = tuple(
                sorted(
                    self.shapes_of_cores.get(int(collider), int(collider))
                    for collider in (header.collider0, header.collider1)
                )
            )
            if key not in sums:
                sums[key] = [0.0, 0.0, 0.0, 0.0]
                names[key] = body_names
            total = sums[key]
            first = header.contact_data_offset
            for contact in contacts[first : first + header.num_contact_data]:
                impulse, normal, position = (
                    contact.impulse,
                    contact.normal,
                    contact.position,
                )
                force = (
                    abs(
                        impulse[0] * normal[0]
                        + impulse[1] * normal[1]
                        + impulse[2] * normal[2]
                    )
                    / self.step_duration
                )
                total[0] += force
                total[1] += force * position[0]
                total[2] += force * position[1]
                total[3] += force * position[2]
        return [
            ContactPatch(
                body_names=names[key],
                force=total[0],
                weighted_position=np.array(total[1:]),
            )
            for key, total in sums.items()
            if total[0] > 0.0
        ]

    def actor_body_name(self, *, actor: int) -> str:
        """
        :param actor: The id PhysX names a body by in a contact report.
        :return: The name of the body's prim.
        """
        name = self.body_names_by_id.get(actor)
        if name is None:
            name = PhysicsSchemaTools.intToSdfPath(actor).name
            self.body_names_by_id[actor] = name
        return name

    # %% changing the bodies

    def add_piece_body(self, *, body: PieceBody) -> None:
        """
        Add a rigid body with a mesh for each part, colliding through its convex shapes
        and the parts that collide as they are, and reporting its contacts; see
        :meth:`FruitSimulation.add_piece_body`. The body is written on a stage of its
        own and copied onto the live stage at once, so PhysX takes it in one change.
        """
        path = f"{StagePath.WORLD}/{body.name}"
        distribution = body.distribution
        draft = Usd.Stage.CreateInMemory()
        prims = dataclasses.replace(self.prims, stage=draft)
        prim = prims.add_rigid_body(
            path=path,
            position=body.pose.position,
            quaternion=body.pose.quaternion,
            mass=distribution.mass,
            centre=distribution.centre,
            inertia=distribution.inertia,
        )
        UsdPhysics.RigidBodyAPI(prim.GetPrim()).CreateKinematicEnabledAttr(body.held)
        PhysxSchema.PhysxContactReportAPI.Apply(prim.GetPrim()).CreateThresholdAttr(0.0)
        for painted in body.parts:
            prims.add_part_mesh(
                path=f"{path}/{body.name}_{painted.part.material}",
                surface=painted.surface,
                look=self.looks.get(painted.part.material),
                colour=tuple(self.part_colour(part=painted.part)[:3]),
            )
        surfaces = body.collision_surfaces + [
            painted.surface for painted in body.parts if painted.part.collides_as_is
        ]
        meshes = [
            trimesh.Trimesh(surface.vertices, surface.triangles, process=False)
            for surface in surfaces
        ]
        drafted = prims.add_colliders(
            path=path,
            meshes=meshes,
            friction=self.fruit_friction,
            texture=body.texture,
            mass=distribution.mass,
        )
        self.track_colliders(colliders=drafted)
        with Sdf.ChangeBlock():
            Sdf.CopySpec(
                draft.GetRootLayer(),
                path,
                self.stage.GetEditTarget().GetLayer(),
                path,
            )
        get_physx_simulation_interface().flush_changes()
        self.bodies[body.name] = IsaacBody(
            path=path,
            mass=distribution.mass,
            centre=np.asarray(distribution.centre, dtype=float),
            inertia=np.asarray(distribution.inertia, dtype=float),
            kinematic=body.held,
            collision_meshes=meshes,
            colliders=[
                PieceCollider(
                    shape=UsdGeom.Mesh(
                        self.stage.GetPrimAtPath(collider.shape.GetPath())
                    ),
                    core=(
                        None
                        if collider.core is None
                        else UsdGeom.Mesh(
                            self.stage.GetPrimAtPath(collider.core.GetPath())
                        )
                    ),
                )
                for collider in drafted
            ],
        )

    def track_colliders(self, *, colliders: list[PieceCollider]) -> None:
        """
        Let PhysX build each collider's convex hull from as many vertices as
        :attr:`convex_hull_vertex_limit` allows, and count the contacts of each core as
        those of its shape.

        :param colliders: Convex shapes of a piece, with their cores.
        """
        for collider in colliders:
            for mesh in (collider.shape, collider.core):
                if mesh is None:
                    continue
                PhysxSchema.PhysxConvexHullCollisionAPI.Apply(
                    mesh.GetPrim()
                ).CreateHullVertexLimitAttr(self.convex_hull_vertex_limit)
            if collider.core is not None:
                self.shapes_of_cores[
                    PhysicsSchemaTools.sdfPathToInt(collider.core.GetPath())
                ] = PhysicsSchemaTools.sdfPathToInt(collider.shape.GetPath())

    def add_led_body(self, *, body_name: str, path: str, pose: BodyPose) -> None:
        """
        Track a kinematic rigid body already on the stage, such as a tool, as led by
        hand.

        :param body_name: The name of the body.
        :param path: Where its prim lies.
        :param pose: Where it is.
        """
        self.bodies[body_name] = IsaacBody(
            path=path,
            mass=0.0,
            centre=np.zeros(3),
            inertia=np.zeros((3, 3)),
            kinematic=True,
        )
        self.led_poses[body_name] = pose

    def remove_body(self, *, body_name: str) -> None:
        self.poses.pop(body_name, None)
        body = self.bodies.pop(body_name)
        self.led_poses.pop(body_name, None)
        self.wrenches.pop(body_name, None)
        for first, joined in list(self.hinges.items()):
            for second, hinge in list(joined.items()):
                if body_name in (first, second):
                    self.remove_joint(path=hinge.joint_path)
                    del joined[second]
        self.stage.RemovePrim(body.path)
        # PhysX takes a removal or an added body together with later changes far more
        # slowly than each on its own.
        get_physx_simulation_interface().flush_changes()

    def set_kinematic(self, *, body_names: list[str], kinematic: bool) -> None:
        """
        Turn the joints waiting for one of the bodies to move freely on once it does.

        :param body_names: The names of bodies.
        :param kinematic: Whether they are to be moved by hand from now on.
        """
        for body_name in body_names:
            body = self.bodies[body_name]
            if body.kinematic == kinematic:
                continue
            self.stage.GetPrimAtPath(body.path).GetAttribute(
                PhysxBodyName.KINEMATIC
            ).Set(kinematic)
            body.kinematic = kinematic
            self.poses.pop(body_name, None)
        for path, joined in list(self.inactive_joints.items()):
            if all(self.bodies[name].kinematic for name in joined):
                continue
            self.stage.GetPrimAtPath(path).SetActive(True)
            del self.inactive_joints[path]

    def wait_for_a_free_body(
        self, *, joint: UsdPhysics.Joint, first: str, second: str
    ) -> None:
        """
        Leave a new joint inactive while both bodies it joins are held, as PhysX joins
        no two bodies that both stay put and does not join them once one moves freely;
        :meth:`set_kinematic` turns it on then.

        :param joint: The joint.
        :param first: The name of one body it joins.
        :param second: The name of the other.
        """
        if not (self.bodies[first].kinematic and self.bodies[second].kinematic):
            return
        joint.GetPrim().SetActive(False)
        self.inactive_joints[str(joint.GetPath())] = [first, second]

    def remove_joint(self, *, path: str) -> None:
        """
        :param path: Where a joint lies on the stage, active or waiting.
        """
        self.inactive_joints.pop(path, None)
        self.stage.RemovePrim(path)

    def hold_bodies(self, *, body_names: list[str]) -> None:
        self.set_kinematic(body_names=body_names, kinematic=True)

    def grip_bodies(self, *, body_names: list[str]) -> None:
        for body_name in body_names:
            self.led_poses[body_name] = self.body_pose(body_name=body_name)
        self.set_kinematic(body_names=body_names, kinematic=True)

    def release_bodies(self, *, body_names: list[str]) -> None:
        for body_name in body_names:
            self.led_poses.pop(body_name, None)
        self.set_kinematic(body_names=body_names, kinematic=False)

    def add_adhesion(self, *, adhesion: Adhesion) -> None:
        """
        Join the two bodies by a soft weld: a joint free along and about every axis,
        whose drives pull the bodies back together as fast as the adhesion's time
        constant, so it stretches under a load as MuJoCo's weld does, and keeps the two
        from touching while it holds; see :meth:`FruitSimulation.add_adhesion`.
        """
        joint = UsdPhysics.Joint.Define(
            self.stage, f"{StagePath.ADHESIONS}/{adhesion.name}"
        )
        joint.CreateBody0Rel().SetTargets([Sdf.Path(self.bodies[adhesion.held].path)])
        joint.CreateBody1Rel().SetTargets([Sdf.Path(self.bodies[adhesion.holder].path)])
        joint.CreateCollisionEnabledAttr(False)
        anchor = Gf.Vec3f(*adhesion.anchor)
        joint.CreateLocalPos0Attr(anchor)
        joint.CreateLocalPos1Attr(anchor)
        joint.CreateLocalRot0Attr(Gf.Quatf(1.0))
        joint.CreateLocalRot1Attr(Gf.Quatf(1.0))
        stiffness = 1.0 / adhesion.time_constant**2
        damping = 2.0 / adhesion.time_constant
        degree = math.pi / 180.0
        for axis in JointAxisName:
            angular = axis in (
                JointAxisName.ABOUT_X,
                JointAxisName.ABOUT_Y,
                JointAxisName.ABOUT_Z,
            )
            drive = UsdPhysics.DriveAPI.Apply(joint.GetPrim(), axis)
            drive.CreateTypeAttr(DriveKind.ACCELERATION)
            drive.CreateStiffnessAttr(stiffness * (degree if angular else 1.0))
            drive.CreateDampingAttr(damping * (degree if angular else 1.0))
            drive.CreateTargetPositionAttr(0.0)
        self.adhesion_joints[adhesion.name] = str(joint.GetPath())
        self.wait_for_a_free_body(
            joint=joint, first=adhesion.held, second=adhesion.holder
        )

    def remove_adhesion(self, *, adhesion: Adhesion) -> None:
        self.remove_joint(path=self.adhesion_joints.pop(adhesion.name))

    def adhesion_load(self, *, adhesion: Adhesion) -> Wrench:
        """
        See :meth:`FruitSimulation.adhesion_load`. PhysX reports no joint's load, so
        the force is the soft weld's pull over how far it is stretched, on the reduced
        mass of the bodies that move; the torque is not known and given as none.
        """
        free_masses = [
            self.bodies[name].mass
            for name in (adhesion.held, adhesion.holder)
            if not self.bodies[name].kinematic
        ]
        if not free_masses:
            return Wrench(force=np.zeros(3), torque=np.zeros(3))
        reduced_mass = 1.0 / sum(1.0 / mass for mass in free_masses)
        held = self.body_pose(body_name=adhesion.held)
        holder = self.body_pose(body_name=adhesion.holder)
        stretch = (
            held.to_world(points=adhesion.anchor[None])[0]
            - holder.to_world(points=adhesion.anchor[None])[0]
        )
        return Wrench(
            force=reduced_mass * stretch / adhesion.time_constant**2,
            torque=np.zeros(3),
        )

    def add_hinge(
        self,
        *,
        first: str,
        second: str,
        anchors: list[np.ndarray],
        time_constant: float,
    ) -> None:
        """
        Join the bodies by one revolute joint about the line between the anchors, as
        stiff as PhysX makes it, whatever the time constant, which keeps them from
        touching; see
        :meth:`FruitSimulation.add_hinge`.
        """
        start, end = (np.asarray(anchor, dtype=float) for anchor in anchors)
        axis = (end - start) / np.linalg.norm(end - start)
        turn = Gf.Rotation(Gf.Vec3d(1.0, 0.0, 0.0), Gf.Vec3d(*axis)).GetQuat()
        middle = Gf.Vec3f(*((start + end) / 2))
        joint = UsdPhysics.RevoluteJoint.Define(
            self.stage, f"{StageGroupPath.HINGES}/{first}__{second}"
        )
        joint.CreateBody0Rel().SetTargets([Sdf.Path(self.bodies[first].path)])
        joint.CreateBody1Rel().SetTargets([Sdf.Path(self.bodies[second].path)])
        joint.CreateCollisionEnabledAttr(False)
        joint.CreateAxisAttr(UsdPhysics.Tokens.x)
        for position, rotation in (
            (joint.CreateLocalPos0Attr(), joint.CreateLocalRot0Attr()),
            (joint.CreateLocalPos1Attr(), joint.CreateLocalRot1Attr()),
        ):
            position.Set(middle)
            rotation.Set(Gf.Quatf(turn))
        self.hinges.setdefault(first, {})[second] = Hinge(
            joint_path=str(joint.GetPath()), anchors=[start, end]
        )
        self.wait_for_a_free_body(joint=joint, first=first, second=second)

    def hinge_anchors(self, *, first: str, second: str) -> list[np.ndarray]:
        hinge = self.hinges.get(first, {}).get(second)
        if hinge is None:
            return []
        return [anchor.copy() for anchor in hinge.anchors]

    def commit_changes(self, *, placed: dict[str, BodyPose]) -> None:
        self.poses.clear()
        get_physx_simulation_interface().flush_changes()
        for body_name, pose in placed.items():
            if self.moves_freely(body_name=body_name):
                self.put_free_body(body_name=body_name, pose=pose)

    def open_viewer(self, *, camera_target: np.ndarray) -> IsaacViewer:
        return IsaacViewer(app=self.app, camera_target=camera_target)


# %% the viewer


@dataclass(kw_only=True)
class IsaacViewer(SimulationViewer):
    """
    Isaac Sim's window, drawing the live stage the simulation changes in place.
    """

    app: SimulationApp
    """
    The running Isaac Sim, started with a window.
    """

    camera_target: np.ndarray
    """
    The point the camera looks at, in metres.
    """

    camera_offset: np.ndarray = field(
        default_factory=lambda: np.array([-0.26, 0.45, 0.30])
    )
    """
    Where the camera is from :attr:`camera_target`, in metres.
    """

    def __post_init__(self) -> None:
        """
        Point the camera at :attr:`camera_target`.
        """
        set_camera_view(
            eye=self.camera_target + self.camera_offset, target=self.camera_target
        )

    def is_open(self) -> bool:
        return self.app.is_running()

    def show_changes(self) -> None:
        """
        Nothing: the window draws the live stage, which every change already edits.
        """

    def draw(self) -> None:
        self.app.update()

    def close(self) -> None:
        """
        Nothing: the window stays until whoever started Isaac Sim closes it.
        """
