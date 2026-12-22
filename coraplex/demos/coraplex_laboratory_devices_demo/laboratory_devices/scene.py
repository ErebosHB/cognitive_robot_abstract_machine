"""
The scene a laboratory device is inspected in: the device on a lit floor, with a servo
on each of its joints, its loose parts welded to their seats and its contents in place.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from datetime import timedelta
from enum import StrEnum
from pathlib import Path

import mujoco
import numpy as np
from krrood_image.color import Color
from krrood_spatial_math.spatial_types import (
    HomogeneousTransformationMatrix3Dimensional,
)
from semantic_digital_twin.adapters.multi_sim import (
    ContactCategories,
    MujocoEquality,
    MujocoGeom,
    MujocoLight,
)
from semantic_digital_twin.adapters.package_resolver import (
    CompositePathResolver,
    SearchPathFileResolver,
)
from semantic_digital_twin.adapters.urdf import URDFParser
from semantic_digital_twin.datastructures.prefixed_name import PrefixedName
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.connection_properties import ServoGains
from semantic_digital_twin.world_description.connections import (
    Connection6DoF,
    FixedConnection,
    ScrewAxisConnection,
)
from semantic_digital_twin.world_description.geometry import Box, Scale
from semantic_digital_twin.world_description.shape_collection import ShapeCollection
from semantic_digital_twin.world_description.world_entity import (
    Body,
    GravityCompensation,
    PositionServo,
)
from typing_extensions import Any, Self

from laboratory_devices.devices import LaboratoryDevice
from laboratory_devices.models import LaboratoryModels

# %% names


class SceneBody(StrEnum):
    """
    The bodies the scene adds around the device.
    """

    SCENE = "scene"
    FLOOR = "floor"


class DeviceFile(StrEnum):
    """
    The files of a device's model the scene reads besides its URDF.
    """

    CONTENTS = "contents.json"


class ContentsKey(StrEnum):
    """
    The keys of a device's ``contents.json`` the scene reads.
    """

    PIECE_FILE = "piece_urdf"
    FRAME = "frame"
    NAMES = "names"
    POSES = "poses"


# %% the contents


@dataclass(kw_only=True)
class DeviceContents:
    """
    The pieces a device holds, as its ``contents.json`` lists them: one model of a
    piece, and the pose of each piece in a frame of the device.
    """

    piece_file_name: str
    """
    The URDF of one piece, in the device's folder.
    """

    frame: str
    """
    The link of the device the poses are given in.
    """

    names: list[str]
    """
    The name of each piece, such as the hole of a rack it stands in.
    """

    poses: list[HomogeneousTransformationMatrix3Dimensional]
    """
    The pose of each piece in :attr:`frame`, in the order of :attr:`names`.
    """

    @classmethod
    def from_json(cls, *, data: dict[str, Any]) -> Self:
        """
        :param data: The content of a ``contents.json``, whose poses are lists of
            ``x y z qx qy qz qw``.
        :return: The contents it lists.
        """
        return cls(
            piece_file_name=data[ContentsKey.PIECE_FILE],
            frame=data[ContentsKey.FRAME],
            names=data[ContentsKey.NAMES],
            poses=[
                HomogeneousTransformationMatrix3Dimensional.from_xyz_quaternion(
                    pos_x=x,
                    pos_y=y,
                    pos_z=z,
                    quat_x=quaternion_x,
                    quat_y=quaternion_y,
                    quat_z=quaternion_z,
                    quat_w=quaternion_w,
                )
                for x, y, z, quaternion_x, quaternion_y, quaternion_z, quaternion_w in data[
                    ContentsKey.POSES
                ]
            ],
        )


# %% the scene


@dataclass(kw_only=True)
class DeviceScene:
    """
    A laboratory device on a lit floor, set up to be inspected in a physical simulation:

    a servo on each of its joints, each loose part welded to its seat by a weld a viewer
    can release, and its contents fixed in their places.
    """

    device: LaboratoryDevice
    """
    The device the scene shows.
    """

    models: LaboratoryModels
    """
    Where the device's model is read from.
    """

    servo_time_constant: timedelta = timedelta(milliseconds=100)
    """
    How long a servo takes to close most of the way to a new position, without
    overshooting it: the damping of each servo is its stiffness times this time. No
    servo has a limit, as a capped servo loses the damping the integrator takes into
    its step, and the smallest parts then swing from one step to the next.
    """

    turning_stiffness_per_kilogram: float = 400.0
    """
    The stiffness of the servo on a joint of the mechanism that turns its part, per
    radian and per kilogram the joint moves, loose parts seated on it included: a knob
    of a few grams is turned gently, an arm with its probes firmly.
    """

    carried_turning_stiffness: float = 2.0
    """
    The stiffness of the servo on a joint that turns a part a loose part carries, such
    as a dispenser on its adapter, per radian: a weld holds a light part only as stiffly
    as it is heavy, and a stiffer servo would turn the loose part in its seat.
    """

    sliding_stiffness: float = 2000.0
    """
    The stiffness of the servo on a joint that only slides its part, per metre.
    """

    weld_torque_scale: float = 1.0
    """
    How a weld weighs its part's turn away from the seat against its shift, in metres.
    """

    weld_time_constant: timedelta = timedelta(milliseconds=2)
    """
    How fast a weld pulls its part back to its seat, critically damped.

    With MuJoCo's 20 ms, a light part that carries a lid or hangs on a moving arm leaves
    its seat by centimetres; MuJoCo stretches a time constant below two time steps to
    two.
    """

    floor_color: Color = field(
        default_factory=lambda: Color.from_red_green_blue(
            red=0.86, green=0.86, blue=0.84, opacity=1.0
        )
    )
    """
    The color of the floor.
    """

    lights: list[MujocoLight] = field(
        default_factory=lambda: [
            MujocoLight(
                name="key_light",
                directional=True,
                position=[0.5, -0.7, 1.5],
                direction=[-0.3, 0.45, -1.0],
                diffuse=[0.7, 0.7, 0.68],
                specular=[0.3, 0.3, 0.3],
                cast_shadow=True,
            ),
            MujocoLight(
                name="fill_light",
                directional=True,
                position=[-0.7, 0.6, 1.2],
                direction=[0.5, -0.4, -0.8],
                diffuse=[0.3, 0.32, 0.36],
                specular=[0.0, 0.0, 0.0],
                cast_shadow=False,
            ),
        ]
    )
    """
    The lights over the floor: one that casts shadows, and a weaker one that fills them.
    """

    def build_world(self) -> World:
        """
        :return: The scene's world, with the device's joints at their zero positions.
        """
        world = World()
        device_folder = self.models.device_folder(device=self.device)
        self._lay_out_floor(world=world)
        self._place_device(world=world, device_folder=device_folder)
        self._place_contents(world=world, device_folder=device_folder)
        self._drive_joints(world=world)
        self._weld_loose_parts(world=world)
        self._carry_mechanism(world=world)
        self._separate_assemblies(world=world)
        return world

    def _lay_out_floor(self, *, world: World) -> None:
        """
        Add the scene's root, the floor as a plane through its origin, and the lights,
        which hang on the root.
        """
        with world.modify_world():
            root = Body(name=PrefixedName(name=SceneBody.SCENE))
            floor = Body(name=PrefixedName(name=SceneBody.FLOOR))
            plane = Box(
                origin=HomogeneousTransformationMatrix3Dimensional(
                    reference_frame=floor
                ),
                scale=Scale(x=1.0, y=1.0, z=0.0),
                color=self.floor_color,
            )
            floor.visual = ShapeCollection(shapes=[plane], reference_frame=floor)
            floor.collision = ShapeCollection(shapes=[plane], reference_frame=floor)
            world.add_connection(connection=FixedConnection(parent=root, child=floor))
            for light in self.lights:
                light.body = root
                root.add_simulator_property(simulator_property=light)

    def _place_device(self, *, world: World, device_folder: Path) -> None:
        """
        Add the device, its origin held fixed at its holding height above the floor.

        :param device_folder: The folder of the device's model.
        """
        device_world = self._parsed_world(
            urdf=device_folder / self.device.model_file_name, prefix=None
        )
        with world.modify_world():
            world.merge_world(
                other=device_world,
                root_connection=FixedConnection(
                    parent=world.root,
                    child=device_world.root,
                    parent_T_connection_expression=HomogeneousTransformationMatrix3Dimensional.from_xyz_rpy(
                        z=self.device.holding_height
                    ),
                ),
            )

    def _place_contents(self, *, world: World, device_folder: Path) -> None:
        """
        Add the pieces the device's ``contents.json`` lists, each fixed in its pose to
        the device's contents holder; a device without a holder gets no contents.

        :param device_folder: The folder of the device's model.
        """
        if self.device.contents_holder is None:
            return
        contents = DeviceContents.from_json(
            data=json.loads((device_folder / DeviceFile.CONTENTS).read_text())
        )
        holder = world.get_body_by_name(name=self.device.contents_holder)
        holder_T_frame = world.compute_forward_kinematics(
            root=holder, tip=world.get_body_by_name(name=contents.frame)
        )
        pieces = [
            self._parsed_world(
                urdf=device_folder / contents.piece_file_name, prefix=name
            )
            for name in contents.names
        ]
        with world.modify_world():
            for piece, frame_T_piece in zip(pieces, contents.poses):
                world.merge_world(
                    other=piece,
                    root_connection=FixedConnection(
                        parent=holder,
                        child=piece.root,
                        parent_T_connection_expression=holder_T_frame @ frame_T_piece,
                    ),
                )

    def _weld_loose_parts(self, *, world: World) -> None:
        """
        Make each loose part of the device a free body of the scene, held to the part it
        is seated in by a weld named after it.
        """
        seats = {
            connection.child: connection.parent
            for connection in world.connections
            if isinstance(connection, Connection6DoF)
        }
        part_T_seats = {
            part: world.compute_forward_kinematics(root=part, tip=seat)
            for part, seat in seats.items()
        }
        with world.modify_world():
            for part, seat in seats.items():
                if seat is not world.root:
                    world.move_branch(branch_root=part, new_parent=world.root)
                world.add_simulator_property(
                    simulator_property=MujocoEquality(
                        name=part.name.name,
                        type=mujoco.mjtEq.mjEQ_WELD,
                        object_type=mujoco.mjtObj.mjOBJ_BODY,
                        name_1=part.name.name,
                        name_2=seat.name.name,
                        data=self._weld_data(part_T_seat=part_T_seats[part]),
                        solver_reference=[
                            self.weld_time_constant.total_seconds(),
                            1.0,
                        ],
                    )
                )

    def _weld_data(
        self, *, part_T_seat: HomogeneousTransformationMatrix3Dimensional
    ) -> list[float]:
        """
        :param part_T_seat: The pose of a seat in the frame of the loose part it holds.
        :return: The numbers of a MuJoCo weld that holds the part in this pose to its
            seat, measured at the seat's origin and weighing turns by
            :attr:`weld_torque_scale`.
        """
        anchor = [0.0, 0.0, 0.0]
        position = part_T_seat.position.to_np()[:3].tolist()
        quaternion = part_T_seat.quaternion
        orientation = [
            float(quaternion.w),
            float(quaternion.x),
            float(quaternion.y),
            float(quaternion.z),
        ]
        data = anchor + position + orientation + [self.weld_torque_scale]
        return data + [0.0] * (mujoco.mjNEQDATA - len(data))

    def _drive_joints(self, *, world: World) -> None:
        """
        Put a position servo, named after its joint, on each degree of freedom the
        device's joints move, coupled joints following their joint.

        The loose parts still sit in their seats, so that a joint is known to move the
        loose parts seated on it.
        """
        joints = [
            connection
            for connection in world.connections
            if isinstance(connection, ScrewAxisConnection)
        ]
        carried = {
            body
            for assembly in self._loose_assemblies(world=world)
            for body in assembly
        }
        degrees_of_freedom = {
            joint.raw_dof.name.name: joint.raw_dof for joint in joints
        }
        with world.modify_world():
            for name, degree_of_freedom in degrees_of_freedom.items():
                coupled = [
                    joint for joint in joints if joint.raw_dof is degree_of_freedom
                ]
                [joint] = [joint for joint in coupled if joint.name.name == name]
                servo = PositionServo(
                    name=PrefixedName(name=name),
                    gains=self._servo_gains(
                        stiffness=self._servo_stiffness(
                            world=world,
                            joint=joint,
                            coupled=coupled,
                            carried=joint.parent in carried,
                        )
                    ),
                )
                servo.add_dof(dof=degree_of_freedom)
                world.add_actuator(actuator=servo)

    def _servo_stiffness(
        self,
        *,
        world: World,
        joint: ScrewAxisConnection,
        coupled: list[ScrewAxisConnection],
        carried: bool,
    ) -> float:
        """
        :param joint: The joint a servo drives.
        :param coupled: The joint and the joints coupled to it, which the servo moves
            with it.
        :param carried: Whether a loose part carries the joint.
        :return: :attr:`sliding_stiffness` for a joint that only slides its part,
            :attr:`carried_turning_stiffness` for one a loose part carries and
            :attr:`turning_stiffness_per_kilogram` times the mass the joints move for
            any other.
        """
        if np.allclose(joint.screw_axis.rotation_per_unit_position.to_np()[:3], 0.0):
            return self.sliding_stiffness
        if carried:
            return self.carried_turning_stiffness
        moved = {
            entity
            for coupled_joint in coupled
            for entity in world.get_kinematic_structure_entities_of_branch(
                root=coupled_joint.child
            )
            if isinstance(entity, Body) and entity.inertial is not None
        }
        return self.turning_stiffness_per_kilogram * sum(
            body.inertial.mass for body in moved
        )

    def _servo_gains(self, *, stiffness: float) -> ServoGains:
        """
        :param stiffness: The stiffness of a servo.
        :return: The servo's gains: damped by :attr:`servo_time_constant`, unlimited.
        """
        return ServoGains(
            stiffness=stiffness,
            damping=stiffness * self.servo_time_constant.total_seconds(),
            torque_limit=math.inf,
        )

    def _carry_mechanism(self, *, world: World) -> None:
        """
        Let the simulation carry the weight of the device's mechanism, every part of the
        device but the loose parts and what they hold, as the mechanism and its stand do
        in reality.
        """
        loose_assemblies = self._loose_assemblies(world=world)
        with world.modify_world():
            for body in self._mechanism(world=world, loose_assemblies=loose_assemblies):
                body.add_simulator_property(simulator_property=GravityCompensation())

    def _separate_assemblies(self, *, world: World) -> None:
        """
        Give each assembly of the device, its mechanism and each loose part with what it
        holds, a contact category of its own: an assembly touches the floor and every
        other assembly, never itself, as its parts overlap where they meet.
        """
        loose_assemblies = self._loose_assemblies(world=world)
        assemblies = [
            self._mechanism(world=world, loose_assemblies=loose_assemblies)
        ] + loose_assemblies
        categories = [
            ContactCategories(1 << (index + 1)) for index in range(len(assemblies))
        ]
        with world.modify_world():
            for index, bodies in enumerate(assemblies):
                affinity = ContactCategories.DEFAULT
                for other_index, category in enumerate(categories):
                    if other_index != index:
                        affinity |= category
                for body in bodies:
                    for shape in body.collision.shapes:
                        shape.add_simulator_property(
                            simulator_property=MujocoGeom(
                                contact_type=categories[index],
                                contact_affinity=affinity,
                            )
                        )

    @staticmethod
    def _loose_assemblies(*, world: World) -> list[list[Body]]:
        """
        :return: The bodies of each loose part of the device: the part and what it
            holds.
        """
        return [
            [
                entity
                for entity in world.get_kinematic_structure_entities_of_branch(
                    root=connection.child
                )
                if isinstance(entity, Body)
            ]
            for connection in world.connections
            if isinstance(connection, Connection6DoF)
        ]

    @staticmethod
    def _mechanism(*, world: World, loose_assemblies: list[list[Body]]) -> list[Body]:
        """
        :param loose_assemblies: The bodies of each loose part of the device.
        :return: The bodies of the device that are no loose part and held by none.
        """
        loose = {body for assembly in loose_assemblies for body in assembly}
        scenery = {SceneBody.SCENE, SceneBody.FLOOR}
        return [
            body
            for body in world.bodies
            if body not in loose and body.name.name not in scenery
        ]

    @staticmethod
    def _parsed_world(*, urdf: Path, prefix: str | None) -> World:
        """
        :param urdf: A URDF whose meshes are given relative to its folder.
        :param prefix: The prefix of the names in the world, or ``None`` for the name
            the URDF gives its robot.
        :return: The world the URDF describes.
        """
        return URDFParser.from_file(
            file_path=str(urdf),
            prefix=prefix,
            path_resolver=CompositePathResolver(
                resolvers=[SearchPathFileResolver(root_directories=[str(urdf.parent)])]
            ),
        ).create_world()
