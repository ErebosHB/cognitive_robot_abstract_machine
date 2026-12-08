"""
Tracy halves the solid avocado round its pit with a kitchen knife in its right hand, the
board lying on its table.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import trimesh
from fruit.cutting import BodyPose
from fruit.knife_strokes import KnifeStroke
from semantic_digital_twin.adapters.package_resolver import CompositePathResolver
from semantic_digital_twin.adapters.urdf import URDFParser
from semantic_digital_twin.datastructures.definitions import StaticJointState
from semantic_digital_twin.robots.tracy import Tracy

from demos.cutting_demo import AvocadoCuttingDemonstration
from demos.robot_in_scene import ArmKinematics, RobotInScene
from demos.solid_avocado_demonstration import CutOff
from demos.studio import (
    LedTool,
    SceneName,
    StudioMaterial,
    StudioMesh,
    StudioShape,
)

# %% the knife


@dataclass(kw_only=True)
class MeshKnife:
    """
    A kitchen knife seen as a mesh read from a file, held by a gripper round the middle
    of its handle.
    """

    mesh_address: str = "package://iai_objects/objects/big-knife.stl"
    """
    The mesh file, in metres.
    """

    edge_middle: tuple[float, float, float] = (0.08, 0.0, -0.0184)
    """
    The middle of the cutting edge in the mesh's frame, in metres, measured off the
    mesh.
    """

    along_edge: tuple[float, float, float] = (1.0, 0.0, 0.0)
    """
    The direction the cutting edge runs in, in the mesh's frame.
    """

    into_blade: tuple[float, float, float] = (0.0, 0.0, 1.0)
    """
    The direction from the cutting edge to the spine, in the mesh's frame.
    """

    grip: tuple[float, float, float] = (-0.11, 0.0, 0.002)
    """
    The middle of the handle in the mesh's frame, where the gripper holds it, in metres,
    measured off the mesh.
    """

    handle_end: float = -0.03
    """
    How far along :attr:`along_edge` from the mesh's origin the handle ends and the
    blade begins, in metres, measured off the mesh.
    """

    def mesh_rotation(self) -> np.ndarray:
        """
        :return: The rotation from the mesh's frame into the blade's, whose axes run
            along the edge, from the edge into the blade and across the blade, as the
            knife's blade site has them.
        """
        along_edge = np.array(self.along_edge)
        into_blade = np.array(self.into_blade)
        return np.column_stack(
            [along_edge, into_blade, np.cross(along_edge, into_blade)]
        ).T

    def shapes(self) -> list[StudioShape]:
        """
        :return: The handle and the blade in the frame of the blade, touching nothing.
        """
        mesh = trimesh.load_mesh(CompositePathResolver().resolve(uri=self.mesh_address))
        on_handle = mesh.triangles_center @ np.array(self.along_edge) < self.handle_end
        rotation = self.mesh_rotation()
        shapes = []
        for name, triangles, material in [
            (SceneName.HANDLE, on_handle, StudioMaterial.HANDLE),
            (SceneName.BLADE, ~on_handle, StudioMaterial.STEEL),
        ]:
            part = mesh.submesh([np.flatnonzero(triangles)], append=True)
            part.vertices = (part.vertices - self.edge_middle) @ rotation.T
            shapes.append(
                StudioMesh(name=name, surface=part, material=material, collides=False)
            )
        return shapes

    def grip_pose(self) -> np.ndarray:
        """
        :return: The pose a gripper's tool frame holds the handle in, in the frame of the
            blade, as a 4x4 homogeneous transformation: approaching across the blade,
            the fingers closing from the edge's side to the spine's.
        """
        grip = np.eye(4)
        grip[:3, :3] = np.column_stack(
            [[0.0, 1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, -1.0]]
        )
        grip[:3, 3] = self.mesh_rotation() @ (
            np.array(self.grip) - np.array(self.edge_middle)
        )
        return grip


# %% the demonstration


@dataclass(kw_only=True)
class TracyCuttingDemonstration(AvocadoCuttingDemonstration):
    """
    Tracy, standing at the board, leads the knife round the pit with its right arm,
    whose gripper holds the handle; its left arm stays parked.

    The knife takes the way a knife led by hand takes, and the arm's joints follow it.
    """

    knife: MeshKnife = field(default_factory=MeshKnife)
    """
    The knife Tracy holds.
    """

    board_on_table: tuple[float, float] = (0.75, -0.3)
    """
    Where the middle of the board lies on Tracy's table, along the axes of the floor
    under it from Tracy's world's origin, in metres.
    """

    arm_start: tuple[float, float, float, float, float, float] = (
        3.49,
        -1.75,
        -1.81,
        -1.69,
        0.62,
        0.62,
    )
    """
    The positions Tracy's right arm starts in, from the shoulder to the last wrist
    joint, in radians: elbow up, the knife above the board, the last wrist joint turned
    to leave it room for the turn round the pit.
    """

    knuckle_closure: float = 0.62
    """
    How far the knuckles of Tracy's right gripper are turned, in radians: its pads then
    stand as far apart as the knife's handle is high.
    """

    robot: RobotInScene = field(init=False)
    """
    Tracy at the board.
    """

    knife_grip: np.ndarray = field(init=False)
    """
    The pose of the right gripper's tool frame in the frame of the knife's blade, as a
    4x4 homogeneous transformation.
    """

    def __post_init__(self) -> None:
        """
        Stand Tracy at the board, holding the knife, then build the scene; see
        :meth:`SolidAvocadoDemonstration.__post_init__`.
        """
        self.robot = self.tracy_at_the_board()
        self.knife_grip = self.knife.grip_pose()
        super().__post_init__()

    def tracy_at_the_board(self) -> RobotInScene:
        """
        :return: Tracy, read from its description, its left arm parked and its right arm
            in :attr:`arm_start`, the gripper closed to :attr:`knuckle_closure`, its
            table top under the board.
        """
        world = URDFParser.from_file(file_path=Tracy.get_ros_file_path()).create_world()
        tracy = Tracy.from_world(world=world)
        tracy.left_arm.get_joint_state_by_type(
            state_type=StaticJointState.PARK
        ).apply_to(world=world)
        arm = tracy.right_arm
        with world.batch_state_changes():
            for connection, position in zip(arm.active_connections, self.arm_start):
                connection.position = position
            arm.end_effector.knuckle_joint.position = self.knuckle_closure
        placement = np.eye(4)
        placement[:3, 3] = [*(-np.array(self.board_on_table)), -tracy.table.top_z]
        return RobotInScene(
            robot=tracy,
            kinematics=ArmKinematics(
                world=world, arm=arm, tip=arm.end_effector.tool_frame
            ),
            placement=placement,
        )

    # %% the scene

    def floor_height(self) -> float:
        """
        The floor under Tracy's table; see
        :meth:`SolidAvocadoDemonstration.floor_height`.
        """
        return float(self.robot.placement[2, 3])

    def fixed_shapes(self) -> list[StudioShape]:
        """
        The board and the links of Tracy its right arm does not move; see
        :meth:`SolidAvocadoDemonstration.fixed_shapes`.
        """
        return [*super().fixed_shapes(), *self.robot.fixed_shapes()]

    def led_tools(self) -> list[LedTool]:
        """
        The knife, in Tracy's right gripper, and the links of Tracy's right arm; see
        :meth:`SolidAvocadoDemonstration.led_tools`.
        """
        knife = BodyPose.from_transformation(
            transformation=self.robot.tip_pose() @ np.linalg.inv(self.knife_grip)
        )
        return [
            LedTool(
                name=SceneName.KNIFE,
                position=tuple(knife.position),
                quaternion=tuple(knife.quaternion),
                site_names=[SceneName.BLADE_EDGE],
                shapes=self.knife.shapes(),
            ),
            *self.robot.led_tools(),
        ]

    # %% moving

    def step(self) -> None:
        """
        Turn Tracy's right arm to hold the knife where it is first; see
        :meth:`SolidAvocadoDemonstration.step`.

        :raises PoseOutOfReach: If the arm cannot reach the knife's handle.
        """
        knife = self.simulation.led_body_pose(body_name=SceneName.KNIFE)
        self.robot.reach(
            simulation=self.simulation,
            tip_pose=np.vstack([knife.placement(), [0.0, 0.0, 0.0, 1.0]])
            @ self.knife_grip,
        )
        super().step()

    def cut_along(self, *, stroke: KnifeStroke) -> list[CutOff]:
        """
        Lead the knife to where the stroke starts first, as an arm cannot leap; see
        :meth:`SolidAvocadoDemonstration.cut_along`.
        """
        start = next(stroke.blade_path(demonstration=self, fruit_pose=self.whole_fruit))
        self.glide(
            body_name=SceneName.KNIFE,
            position=start.edge,
            quaternion=start.quaternion(),
            speed=self.tool_speed,
        )
        return super().cut_along(stroke=stroke)

    def run(self) -> None:
        """
        Halve the avocado and leave the halves where they lie; see
        :meth:`AvocadoCuttingDemonstration.run`.
        """
        with self.shown():
            self.fruit.hold(pieces=list(self.fruit.pieces))
            self.show_changes()
            self.cut_in_half()
            self.simulate(duration=self.rest_duration)


# %% entry point


if __name__ == "__main__":
    TracyCuttingDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado round its pit with a knife in "
        "MuJoCo."
    )
