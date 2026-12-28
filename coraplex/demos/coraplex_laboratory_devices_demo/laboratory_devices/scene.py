"""
The scene a laboratory device is inspected in: the device on a lit floor, with a servo
on each of its joints, its loose parts welded to their seats and its contents in place.
"""

from __future__ import annotations

import json
import math
import re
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
    MujocoBuilder,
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
from semantic_digital_twin.world_description.contact import (
    ContactFriction,
    ContactParameters,
    ContactStiffness,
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
from laboratory_devices.exceptions import TooManyAssemblies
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
class SeatedPiece:
    """
    A loose piece that touches nothing while its weld holds it in its holder, and the
    contacts it takes up once the weld is released.
    """

    weld_name: str
    """
    The name of the weld that holds the piece.
    """

    body_names: list[str]
    """
    The names of the piece's bodies.
    """

    category: ContactCategories
    """
    The contact category the piece's collision shapes offer once released.
    """

    affinity: ContactCategories
    """
    The contact categories they accept once released.
    """


@dataclass(kw_only=True)
class DeviceScene:
    """
    A laboratory device on a lit floor, set up to be inspected in a physical simulation:

    a servo on each of its joints, each loose part welded to its seat by a weld a viewer
    can release, and its contents fixed in their places or welded into them.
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
    The stiffness of the servo on a joint of the mechanism that only slides its part,
    per metre.
    """

    carried_torque_limit: float = 0.05
    """
    The largest torque of the servo on a joint that turns a part a loose part carries,
    in newton metres: enough to turn a cap or a dispenser quickly, too little to twist
    the loose part in its weld and shove what it is seated in when the slider jumps by
    several turns, as 12 Nm turning a vial's cap by 6 rad did.
    """

    minimum_body_mass: float = MujocoBuilder.minimum_mass
    """
    The mass, in kilograms, MuJoCo gives a body at least, as a servo counts the bodies
    it moves: a vial's cap of 0.3 g on two frames weighs 3 g there.
    """

    carried_sliding_stiffness_per_kilogram: float = 20000.0
    """
    The stiffness of the servo on a joint that slides a part a loose part carries, such
    as the cap of a vial, per metre and per kilogram the joint moves: the part sags by
    0.5 mm under its own weight, and a light cap driven against an obstacle does not
    shove its vial out of the seat.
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

    contact_friction: ContactFriction = field(
        default_factory=lambda: ContactFriction(sliding=0.3, torsional=0.0, rolling=0.0)
    )
    """
    The friction of the device's surfaces, plastic, glass and metal on each other.

    The floor keeps MuJoCo's 1.0, as two surfaces in contact take the larger of their
    two frictions; with 1.0 between them, a probe pulled at a slant jams in its clip.
    """

    contact_time_constant: timedelta = timedelta(milliseconds=2)
    """
    How fast a contact of the scene, the floor's too, pushes two surfaces apart,
    critically damped, as fast as a weld.

    With MuJoCo's 20 ms, a tip dropped 2 cm into its hole sinks 5 mm through the ledge
    its collar rests on.
    """

    contact_category_count: int = 30
    """
    How many contact categories the assemblies can have: MuJoCo's ``contype`` has 32
    bits, the first is the floor's and the sign bit is left alone.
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
        self._give_surfaces_contact_parameters(world=world)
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
        contents = self._contents(device_folder=device_folder)
        holder = world.get_body_by_name(name=self.device.contents_holder)
        holder_T_frame = world.compute_forward_kinematics(
            root=holder, tip=world.get_body_by_name(name=contents.frame)
        )
        if self.device.loose_piece_file_name is not None:
            self._place_loose_pieces(
                world=world,
                device_folder=device_folder,
                contents=contents,
                holder=holder,
                holder_T_frame=holder_T_frame,
            )
            return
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

    @staticmethod
    def _contents(*, device_folder: Path) -> DeviceContents:
        """
        :param device_folder: The folder of the device's model.
        :return: The pieces the device's ``contents.json`` lists.
        """
        return DeviceContents.from_json(
            data=json.loads((device_folder / DeviceFile.CONTENTS).read_text())
        )

    def _place_loose_pieces(
        self,
        *,
        world: World,
        device_folder: Path,
        contents: DeviceContents,
        holder: Body,
        holder_T_frame: HomogeneousTransformationMatrix3Dimensional,
    ) -> None:
        """
        Add each piece the contents list as the device's
        :attr:`~laboratory_devices.devices.DeviceSetup.loose_piece_file_name`, loose in
        its pose in the holder, its links and joints named after the piece.

        :param device_folder: The folder of the device's model.
        :param contents: The pieces and their poses in their frame.
        :param holder: The link that holds the pieces.
        :param holder_T_frame: The frame of the poses in the holder's frame.
        """
        urdf = (device_folder / self.device.loose_piece_file_name).read_text()
        for name, frame_T_piece in zip(contents.names, contents.poses):
            piece = self._parsed_text(
                urdf=self._renamed_piece(urdf=urdf, piece_name=name),
                folder=device_folder,
            )
            piece_root = piece.root
            with world.modify_world():
                world.merge_world(
                    other=piece,
                    root_connection=Connection6DoF.create_with_dofs(
                        parent=holder, child=piece_root, world=world
                    ),
                )
            piece_root.parent_connection.origin = (
                holder_T_frame @ frame_T_piece
            ).copy_with_new_reference_frames(
                new_reference_frame=holder, new_child_frame=piece_root
            )

    def _renamed_piece(self, *, urdf: str, piece_name: str) -> str:
        """
        :param urdf: The URDF of a piece, whose links and joints begin with the name of
            the device's model folder.
        :param piece_name: The name of one piece, such as the place it stands in.
        :return: The URDF with the piece's name after the folder's name in every link
            and joint, so that each piece has names of its own.
        """
        folder = re.escape(self.device.model_folder)
        return re.sub(
            rf'((?:name|link|joint)="{folder})_', rf"\g<1>_{piece_name}_", urdf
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
                        ),
                        torque_limit=(
                            self.carried_torque_limit
                            if joint.parent in carried and not self._slides(joint=joint)
                            else math.inf
                        ),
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
        :return: For a joint that only slides its part, :attr:`sliding_stiffness`, or,
            if a loose part carries it, :attr:`carried_sliding_stiffness_per_kilogram`
            times the mass the joints move. For a joint that turns its part,
            :attr:`carried_turning_stiffness` if a loose part carries it, else
            :attr:`turning_stiffness_per_kilogram` times the mass the joints move,
            each body weighing at least :attr:`minimum_body_mass`.
        """
        sliding = self._slides(joint=joint)
        if sliding and not carried:
            return self.sliding_stiffness
        if carried and not sliding:
            return self.carried_turning_stiffness
        moved = {
            entity
            for coupled_joint in coupled
            for entity in world.get_kinematic_structure_entities_of_branch(
                root=coupled_joint.child
            )
            if isinstance(entity, Body)
        }
        moved_mass = sum(
            max(
                0.0 if body.inertial is None else body.inertial.mass,
                self.minimum_body_mass,
            )
            for body in moved
        )
        if sliding:
            return self.carried_sliding_stiffness_per_kilogram * moved_mass
        return self.turning_stiffness_per_kilogram * moved_mass

    @staticmethod
    def _slides(*, joint: ScrewAxisConnection) -> bool:
        """
        :return: Whether the joint only slides its part, without turning it.
        """
        return bool(
            np.allclose(joint.screw_axis.rotation_per_unit_position.to_np()[:3], 0.0)
        )

    def _servo_gains(self, *, stiffness: float, torque_limit: float) -> ServoGains:
        """
        :param stiffness: The stiffness of a servo.
        :param torque_limit: The largest torque, or force, the servo may exert.
        :return: The servo's gains, damped by :attr:`servo_time_constant`.
        """
        return ServoGains(
            stiffness=stiffness,
            damping=stiffness * self.servo_time_constant.total_seconds(),
            torque_limit=torque_limit,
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

    def seated_pieces(self, *, world: World) -> list[SeatedPiece]:
        """
        :param world: The scene's world, as :meth:`build_world` returns it.
        :return: The loose pieces that touch nothing while their welds hold them, with
            the contacts they take up once released; none if the device's seated pieces
            touch.
        """
        seated_roots = self._roots_of_seated_pieces(world=world)
        return [
            SeatedPiece(
                weld_name=root.name.name,
                body_names=[body.name.name for body in bodies],
                category=category,
                affinity=affinity,
            )
            for bodies, category, affinity in self._contact_plan(world=world)
            for root in seated_roots
            if root in bodies
        ]

    def _separate_assemblies(self, *, world: World) -> None:
        """
        Give each assembly of several bodies its own contact category, so it touches the
        floor and every other assembly, never itself; single loose parts share one. A
        seated piece of a device whose seated pieces do not touch gets none until the
        viewer releases its weld.

        :raises TooManyAssemblies: If MuJoCo has too few contact categories for the
            assemblies of several bodies.
        """
        seated_roots = self._roots_of_seated_pieces(world=world)
        with world.modify_world():
            for bodies, category, affinity in self._contact_plan(world=world):
                seated = any(root in bodies for root in seated_roots)
                self._categorize(
                    bodies=bodies,
                    category=ContactCategories.NONE if seated else category,
                    affinity=ContactCategories.NONE if seated else affinity,
                )

    def _contact_plan(
        self, *, world: World
    ) -> list[tuple[list[Body], ContactCategories, ContactCategories]]:
        """
        :return: The bodies of each assembly, the contact category they offer and the
            categories they accept, as :meth:`_separate_assemblies` describes.
        :raises TooManyAssemblies: If MuJoCo has too few contact categories for the
            assemblies of several bodies.
        """
        loose_assemblies = self._loose_assemblies(world=world)
        assemblies = [
            self._mechanism(world=world, loose_assemblies=loose_assemblies)
        ] + [assembly for assembly in loose_assemblies if len(assembly) > 1]
        single_parts = [assembly for assembly in loose_assemblies if len(assembly) == 1]
        category_count = len(assemblies) + (1 if single_parts else 0)
        if category_count > self.contact_category_count:
            raise TooManyAssemblies(
                device_name=self.device.command_line_name,
                assembly_count=len(assemblies),
                category_count=self.contact_category_count - (1 if single_parts else 0),
            )
        categories = [
            ContactCategories(1 << (index + 1)) for index in range(category_count)
        ]
        every_category = ContactCategories.DEFAULT
        for category in categories:
            every_category |= category
        plan = []
        for index, bodies in enumerate(assemblies):
            affinity = ContactCategories.DEFAULT
            for other_index, category in enumerate(categories):
                if other_index != index:
                    affinity |= category
            plan.append((bodies, categories[index], affinity))
        return plan + [
            (bodies, categories[-1], every_category) for bodies in single_parts
        ]

    def _roots_of_seated_pieces(self, *, world: World) -> list[Body]:
        """
        :return: The bodies that carry the loose pieces of a device whose seated pieces
            touch nothing, the loose pieces of other devices being none.
        """
        if self.device.loose_piece_file_name is None or self.device.seated_pieces_touch:
            return []
        prefixes = tuple(
            f"{self.device.model_folder}_{name}_"
            for name in self._contents(
                device_folder=self.models.device_folder(device=self.device)
            ).names
        )
        return [
            connection.child
            for connection in world.connections
            if isinstance(connection, Connection6DoF)
            and connection.child.name.name.startswith(prefixes)
        ]

    @staticmethod
    def _categorize(
        *,
        bodies: list[Body],
        category: ContactCategories,
        affinity: ContactCategories,
    ) -> None:
        """
        :param bodies: The bodies of one assembly.
        :param category: The contact category the assembly's collision shapes offer.
        :param affinity: The contact categories they accept.
        """
        for body in bodies:
            for shape in body.collision.shapes:
                shape.add_simulator_property(
                    simulator_property=MujocoGeom(
                        contact_type=category, contact_affinity=affinity
                    )
                )

    def _give_surfaces_contact_parameters(self, *, world: World) -> None:
        """
        Give every collision shape of the scene contacts as stiff as
        :attr:`contact_time_constant`, with :attr:`contact_friction` on the device and
        MuJoCo's friction on the floor.
        """
        scenery = {SceneBody.SCENE, SceneBody.FLOOR}
        stiffness = ContactStiffness(time_constant=self.contact_time_constant)
        with world.modify_world():
            for body in world.bodies:
                friction = (
                    ContactFriction()
                    if body.name.name in scenery
                    else self.contact_friction
                )
                for shape in body.collision.shapes:
                    shape.add_simulator_property(
                        simulator_property=ContactParameters(
                            friction=friction, stiffness=stiffness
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
    def _parsed_text(*, urdf: str, folder: Path) -> World:
        """
        :param urdf: A URDF whose meshes are given relative to ``folder``.
        :param folder: The folder the meshes are found in.
        :return: The world the URDF describes, its names prefixed by its robot's name.
        """
        return URDFParser(
            urdf=urdf,
            path_resolver=CompositePathResolver(
                resolvers=[SearchPathFileResolver(root_directories=[str(folder)])]
            ),
        ).create_world()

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
