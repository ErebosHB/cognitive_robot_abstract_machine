"""
Tracy halves the solid avocado with both hands, opens it, takes the pit out of the lower
half, scores a grid into its flesh down to the skin with the knife's tip and scoops the
dice out of the skin with a spoon.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import manifold3d
import numpy as np
import trimesh
from fruit.cutting import (
    BodyPose,
    CuttingPlane,
    FruitPiece,
    SkinFloor,
    SpoonBowl,
)
from fruit.fruit_material import FruitMaterial
from fruit.knife_strokes import FleshScoringStroke, KnifeStroke
from semantic_digital_twin.adapters.package_resolver import CompositePathResolver
from semantic_digital_twin.world_description.geometry import Mesh
from semantic_digital_twin.world_description.world_entity import Body

from demos.robot_in_scene import HeldBody
from demos.exceptions import NoRoomOnBoard
from demos.scooping_demo import SpoonName
from demos.studio import LedTool, StudioMaterial, StudioMesh, StudioShape
from demos.tracy_demonstration import BoardArea
from demos.tracy_dicing_demo import TracyDicingDemonstration
from demos.tracy_pit_removal_demo import TracyPitRemovalDemonstration

# %% the spoon


@dataclass(kw_only=True)
class MeshSpoon:
    """
    A spoon seen as a mesh read from a file, held by a gripper round its handle; its
    frame lies in the middle of the bowl, its x axis pointing to the bowl's tip and its
    z axis out of the bowl's back.
    """

    mesh_address: str = "package://iai_objects/objects/spoon.stl"
    """
    The mesh file, in metres.
    """

    bowl_middle: tuple[float, float, float] = (0.066, 0.0, -0.0012)
    """
    The middle of the bowl in the mesh's frame, in metres, measured off the mesh.
    """

    bowl_size: tuple[float, float, float] = (0.041, 0.0233, 0.005)
    """
    Half the length, width and thickness of the bowl, in metres, measured off the mesh.
    """

    grip: tuple[float, float, float] = (-0.06, 0.0012, 0.0047)
    """
    The middle of the handle where the gripper holds it, in the mesh's frame, in metres,
    measured off the mesh.
    """

    handle_width: float = 0.0133
    """
    How wide the handle is where the gripper holds it, in metres, measured off the mesh.
    """

    touching_parts_along: int = 8
    """
    Into how many parts of equal length the spoon is divided along its length for
    :meth:`touching_parts`.
    """

    touching_parts_across: int = 3
    """
    Into how many parts of equal width the spoon is divided across its width for
    :meth:`touching_parts`.
    """

    def mesh_rotation(self) -> np.ndarray:
        """
        :return: The rotation from the mesh's frame, whose x axis points to the bowl's
            tip and whose z axis out of the bowl's hollow, into the spoon's.
        """
        return np.diag([1.0, -1.0, -1.0])

    def surface(self) -> trimesh.Trimesh:
        """
        :return: The spoon's surface in its frame.
        """
        mesh = trimesh.load_mesh(CompositePathResolver().resolve(uri=self.mesh_address))
        mesh.vertices = (mesh.vertices - self.bowl_middle) @ self.mesh_rotation().T
        return mesh

    def touching_parts(self) -> list[trimesh.Trimesh]:
        """
        :return: Convex parts that together follow the spoon's surface, in its frame:
            the convex hulls of its surface in a grid of :attr:`touching_parts_along`
            by :attr:`touching_parts_across` cells along and across it.
        """
        surface = self.surface()
        corners = surface.vertices[surface.faces]
        parts = []
        for axis, count in (
            (0, self.touching_parts_along),
            (1, self.touching_parts_across),
        ):
            edges = np.linspace(
                surface.vertices[:, axis].min(),
                surface.vertices[:, axis].max(),
                count + 1,
            )
            parts.append(
                [
                    ((corners[:, :, axis] >= low) & (corners[:, :, axis] <= high)).any(
                        axis=1
                    )
                    for low, high in zip(edges[:-1], edges[1:])
                ]
            )
        hulls = []
        for along in parts[0]:
            for across in parts[1]:
                points = surface.vertices[np.unique(surface.faces[along & across])]
                if len(points) > 3 and np.linalg.matrix_rank(points - points[0]) == 3:
                    hulls.append(trimesh.Trimesh(vertices=points).convex_hull)
        return hulls

    def shapes(self) -> list[StudioShape]:
        """
        :return: The spoon in its frame, shown as its mesh and touching nothing but the
            avocado's pieces, with :meth:`touching_parts`.
        """
        return [
            StudioMesh(
                surface=self.surface(),
                material=StudioMaterial.STEEL,
                collides=False,
            ),
            *(
                StudioMesh(
                    surface=part,
                    material=StudioMaterial.STEEL,
                    collides=False,
                    touches_fruit=True,
                    shown=False,
                )
                for part in self.touching_parts()
            ),
        ]

    def bowl(self) -> SpoonBowl:
        """
        :return: The bowl of the spoon.
        """
        return SpoonBowl(body_name=SpoonName.SPOON, half_size=self.bowl_size)

    def grip_pose(self) -> np.ndarray:
        """
        :return: The pose a gripper's tool frame holds the handle in, in the spoon's
            frame, as a 4x4 homogeneous transformation: approaching the handle from the
            hollow's side, the fingers closing across it.
        """
        grip = np.eye(4)
        grip[:3, :3] = np.column_stack(
            [[0.0, 1.0, 0.0], [-1.0, 0.0, 0.0], [0.0, 0.0, 1.0]]
        )
        grip[:3, 3] = self.mesh_rotation() @ (
            np.array(self.grip) - np.array(self.bowl_middle)
        )
        return grip


# %% the spoon's way


@dataclass(kw_only=True)
class SpoonPose:
    """
    Where the spoon is on its way along the skin.
    """

    tip: np.ndarray
    """
    Where the tip of its bowl's back is, on the line along the back's middle, in the
    scene, in metres.
    """

    rotation: np.ndarray
    """
    Its orientation in the scene.
    """

    def transformation(self, *, spoon: MeshSpoon) -> np.ndarray:
        """
        :param spoon: The spoon.
        :return: The pose of its frame in the scene, as a 4x4 homogeneous
            transformation.
        """
        transformation = np.eye(4)
        transformation[:3, :3] = self.rotation
        length, _, thickness = spoon.bowl_size
        transformation[:3, 3] = (
            self.tip - length * self.rotation[:, 0] - thickness * self.rotation[:, 2]
        )
        return transformation


@dataclass(kw_only=True)
class SpoonWay:
    """
    The spoon's way through a half: down into it, along the inside of its skin and up
    out of it again.
    """

    poses: list[SpoonPose]
    """
    The spoon's poses, one per step.
    """

    rise: int
    """
    The index of the pose from which on the spoon rises out of the half.
    """


# %% the demonstration


@dataclass(kw_only=True)
class TracyScoopingDemonstration(
    TracyPitRemovalDemonstration, TracyDicingDemonstration
):
    """
    Tracy halves and opens the avocado and takes the pit out, then scores a grid into
    the lower half's flesh with the knife's tip drawn along the inside of the skin,
    which the dice stick to, and scoops them out with a spoon in its left hand.
    """

    scoring_depth: float = 0.001
    """
    How far below the flesh the knife's tip runs while it scores, into the skin, in
    metres.
    """

    scoring_lean: float = 0.5
    """
    How far the knife's handle leans back against the way its tip is drawn while it
    scores, from upright, in radians.
    """

    knife_rest_shoulder_turn: float = -0.3
    """
    How far the right arm's shoulder stands turned once the knife is brought back, out
    of the left arm's way while it scoops; see
    :attr:`TracyDemonstration.knife_rest_shoulder_turn`.
    """

    spoon: MeshSpoon = field(default_factory=MeshSpoon)
    """
    The spoon Tracy scoops with.
    """

    pit_place: np.ndarray = field(default_factory=lambda: np.array([0.05, -0.1, 0.0]))
    """
    Where on the board the pit is laid, in metres, clear of where the left hand comes
    down with the spoon; see :attr:`TracyPitRemovalDemonstration.pit_place`.
    """

    spoon_place: np.ndarray = field(
        default_factory=lambda: np.array([-0.14, -0.06, 0.0])
    )
    """
    Where on the board the middle of the spoon's bowl lies, hollow up, its tip pointing
    to Tracy's right, in metres; only the horizontal part counts.
    """

    dice_place: np.ndarray = field(default_factory=lambda: np.array([0.1, 0.1, 0.0]))
    """
    Where on the board Tracy lets the dice it scoops out fall if nothing lies there, in
    metres; only the horizontal part counts.

    See :meth:`dice_offset`.
    """

    scoop_direction: np.ndarray = field(
        default_factory=lambda: np.array([0.0, 1.0, 0.0])
    )
    """
    The direction on the board the spoon runs nearest to: of the two directions along
    the half's length, it runs along the one closer to this.
    """

    scoop_offsets: tuple[float, ...] = (0.0, -0.008, 0.008, -0.016, 0.016)
    """
    How far from the middle of the half, across it, each of the spoon's ways along its
    length runs, in metres.
    """

    scoop_clearance: float = 0.001
    """
    How far above the skin the tip of the spoon's bowl runs, in metres.
    """

    slope_span: float = 0.005
    """
    How far to either side of the spoon's way, across it, the slope of the skin under
    the way is taken, in metres.
    """

    roll_limit: float = 0.5
    """
    The farthest the spoon rolls from level about its length to follow the skin, in
    radians.
    """

    scoop_speed: float = 0.02
    """
    How fast the spoon runs along the skin, in metres per second.
    """

    tilting_speed: float = 0.5
    """
    How fast the spoon tilts its tip up or down, or rolls about its length, at most, in
    radians per second.
    """

    slide_step: float = 0.0005
    """
    Step in which the spoon's bowl slides off the skin in its way, in metres.
    """

    slide_limit: float = 0.02
    """
    Farthest the spoon's bowl slides off its way, in metres.
    """

    slide_spacing: float = 0.001
    """
    How far apart along its way the spoon's bowl is slid off the skin, in metres; in
    between, it slides as far as there.
    """

    scooped_space: manifold3d.Manifold = field(
        init=False, default_factory=manifold3d.Manifold
    )
    """
    The space the spoon's bowl has held on its ways through the half, in the scene.
    """

    pieces_scooped: frozenset[str] = field(init=False, default_factory=frozenset)
    """
    The names of the bodies of the dice the spoon's bowl is scooping through now, which
    it passes through.
    """

    planner_spoon: Body | None = field(init=False, default=None)
    """
    The spoon in :attr:`planner`'s world while Tracy's left hand holds it, which the
    planned motions keep clear of what the hand may not touch.
    """

    def run(self) -> None:
        """
        Plan Tracy's motions, halve the avocado with both hands, open it, take the pit
        out, score a grid into the lower half and scoop it out; see
        :meth:`TracyOpeningDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.halve_with_both_hands()
            self.open_avocado()
            skin = self.score_grid(piece=self.take_pit_out())
            self.bring_knife_back()
            self.pick_up_spoon()
            for offset in self.scoop_offsets:
                self.tip_out(dice=self.scoop(skin=skin, offset=offset))
            self.lay_spoon_down()
            self.park_holding_arm()
            self.simulate(duration=self.rest_duration)

    # %% the scene

    def led_tools(self) -> list[LedTool]:
        """
        The spoon at :attr:`spoon_place`, and the tools of
        :meth:`TracyDemonstration.led_tools`.
        """
        pose = self.spoon_lying()
        return [
            LedTool(
                name=SpoonName.SPOON,
                position=tuple(pose.position),
                quaternion=tuple(pose.quaternion),
                shapes=self.spoon.shapes(),
            ),
            *super().led_tools(),
        ]

    def areas_kept_free(self) -> list[BoardArea]:
        """
        Also the area under the spoon where it lies, and the area round
        :attr:`dice_place` as long as the spoon's bowl, where the dice are tipped out;
        see :meth:`TracyPitRemovalDemonstration.areas_kept_free`.
        """
        spoon = self.spoon_lying().to_world(points=self.spoon.surface().vertices)
        reach = self.spoon.bowl_size[0]
        return [
            *super().areas_kept_free(),
            BoardArea(low=spoon.min(axis=0)[:2], high=spoon.max(axis=0)[:2]),
            BoardArea(
                low=self.dice_place[:2] - reach, high=self.dice_place[:2] + reach
            ),
        ]

    def spoon_lying(self) -> BodyPose:
        """
        :return: The spoon lying at :attr:`spoon_place` on the board, hollow up, its
            tip pointing to Tracy's right.
        """
        transformation = np.eye(4)
        transformation[:3, :3] = np.column_stack(
            [[0.0, -1.0, 0.0], [-1.0, 0.0, 0.0], [0.0, 0.0, -1.0]]
        )
        transformation[:3, 3] = [
            *self.spoon_place[:2],
            self.board_size[2] + self.spoon.bowl_size[2],
        ]
        return BodyPose.from_transformation(transformation=transformation)

    # %% scoring

    def score_grid(self, *, piece: FruitPiece) -> FruitPiece:
        """
        Score a grid into the flesh of a half lying cut face up, down to its skin, and
        take the flesh the grid left with the skin off it as a die of its own, which
        sticks to the skin as the others do.

        :param piece: The half.
        :return: The skin.
        """
        fruit = self.fruit
        kept = next(
            entry
            for entry in self.dice(piece=piece)
            if FruitMaterial.SKIN in entry.materials()
        )
        before = set(fruit.pieces)
        skin = fruit.separate(piece=kept, material=FruitMaterial.SKIN)
        fruit.stick_peel(
            pieces=[entry for entry in fruit.pieces if entry not in before],
            materials=frozenset({FruitMaterial.FLESH}),
        )
        fruit.simulation.commit_changes(placed={})
        self.show_changes()
        return skin

    def dicing_stroke(
        self, *, point: np.ndarray, normal: np.ndarray, pieces: list[FruitPiece]
    ) -> KnifeStroke:
        """
        The knife's tip drawn along the inside of the skin; see
        :meth:`TracyDicingDemonstration.dicing_stroke`.
        """
        whole = self.whole_fruit
        return FleshScoringStroke(
            through=whole.rotation().T @ (point - whole.position),
            across_blade=whole.rotation().T @ normal,
            pieces=pieces,
            tip_depth=self.scoring_depth,
            lean=self.scoring_lean,
        )

    # %% the spoon

    def pick_up_spoon(self) -> None:
        """
        Open the left gripper, bring it down onto the spoon's handle from above, close
        it round the handle and hold the spoon, in :attr:`planner`'s world too.
        """
        arm = self.holding_arm
        grip = (
            self.simulation.led_body_pose(body_name=SpoonName.SPOON).transformation()
            @ self.spoon.grip_pose()
        )
        above = grip.copy()
        above[2, 3] += self.lift_height
        self.turn_gripper(closure=0.0)
        self.move_tip_to(arm=arm, tip_pose=above)
        self.move_hand_to(point=grip[:3, 3])
        self.turn_gripper(
            closure=self.closure_for_width(
                width=self.spoon.handle_width - self.grip_squeeze
            )
        )
        arm.held = HeldBody(
            body_name=SpoonName.SPOON, tip_in_body=self.spoon.grip_pose()
        )
        self.planner_spoon = self.planner.attach_to_hand(
            arm=self.planner_arm(arm=arm),
            name=SpoonName.SPOON,
            tool_T_held=np.linalg.inv(arm.held.tip_in_body),
            shapes=[
                Mesh.from_trimesh(mesh=part) for part in self.spoon.touching_parts()
            ],
        )

    def lay_spoon_down(self) -> None:
        """
        Carry the spoon back above where it lay, slide it straight down there, let go of
        it, in :attr:`planner`'s world too, and slide the hand straight up again.
        """
        arm = self.holding_arm
        grip = self.spoon_lying().transformation() @ self.spoon.grip_pose()
        above = grip.copy()
        above[2, 3] += self.lift_height
        self.move_tip_to(arm=arm, tip_pose=above)
        self.slide_hand_to(point=grip[:3, 3])
        arm.held = None
        self.planner.remove_obstacle(obstacle=self.planner_spoon)
        self.planner_spoon = None
        self.turn_gripper(closure=0.0)
        self.slide_hand_to(point=above[:3, 3])

    # %% scooping

    def scoop(self, *, skin: FruitPiece, offset: float) -> list[FruitPiece]:
        """
        Bring the spoon above the start of a way along the inside of a scored half's
        skin, at an offset across it, lower it in through the dice and run its tip along
        the way, handle trailing; the dice its bowl passed under on this and earlier
        ways come loose at the far end and ride on it out of the half.

        :param skin: The half's skin.
        :param offset: How far from the half's middle across it the way runs, in metres.
        :return: The dice on the bowl.
        """
        fruit = self.fruit
        stuck_names = {
            adhesion.held
            for adhesion in fruit.adhesions
            if adhesion.holder == skin.body_name
        }
        stuck = [piece for piece in fruit.pieces if piece.body_name in stuck_names]
        corners = fruit.pose_of(piece=skin).to_world(points=skin.outline.vertices)
        middle = (corners.min(axis=0) + corners.max(axis=0)) / 2
        along = self.scooping_direction(skin=skin)
        way = self.spoon_way(
            skin=skin,
            through=middle + offset * np.cross([0.0, 0.0, 1.0], along),
            top=corners[:, 2].max(),
            along=along,
        )
        if not stuck or not way.poses:
            return []
        arm = self.holding_arm
        bowl = self.spoon.bowl()
        poses = self.slid_off_skin(way=way.poses, bowl=bowl)
        above = poses[0].copy()
        above[2, 3] += max(
            0.0,
            corners[:, 2].max()
            + self.room_gap
            - (self.spoon.surface().vertices @ poses[0][:3, :3].T)[:, 2].min()
            - poses[0][2, 3],
        )
        self.plan_and_move_arm(
            arm=arm,
            joint_positions=arm.kinematics.unwind(
                joint_positions=arm.kinematics.joint_positions_reaching(
                    tip_pose=self.in_tracys_world(
                        transformation=above @ arm.held.tip_in_body
                    ),
                    start=arm.joint_positions,
                )
            ),
        )
        self.pieces_scooped = frozenset(piece.body_name for piece in stuck)
        for staging in (above, poses[0]):
            pose = BodyPose.from_transformation(transformation=staging)
            self.glide(
                body_name=SpoonName.SPOON,
                position=pose.position,
                quaternion=pose.quaternion,
                speed=self.tool_speed,
            )
        last_space, last_centre = None, None
        loose = []
        for index, transformation in enumerate(poses):
            self.robot.reach(
                arm=arm,
                simulation=self.simulation,
                tip_pose=transformation @ arm.held.tip_in_body,
            )
            self.robot.lead_held_body(arm=arm, simulation=self.simulation)
            self.step()
            if index == way.rise:
                loose = fruit.loosen(region=self.scooped_space, pieces=stuck)
                if loose:
                    self.carry_on_spoon(dice=loose)
            centre = transformation[:3, 3]
            if index >= way.rise or (
                last_centre is not None
                and np.linalg.norm(centre - last_centre) < fruit.sweep_spacing
            ):
                continue
            space = bowl.holding_space().transform(transformation[:3, :])
            self.scooped_space += (
                space
                if last_space is None
                else manifold3d.Manifold.batch_hull([last_space, space])
            )
            last_space, last_centre = space, centre
        self.pieces_scooped = frozenset()
        return loose

    def pieces_let_through(self) -> dict[str, frozenset[str]]:
        """
        The spoon also passes through the dice it scoops through and those it carries;
        see :meth:`TracyDemonstration.pieces_let_through`.
        """
        return {
            **super().pieces_let_through(),
            SpoonName.SPOON: self.pieces_scooped
            | {carried.body_name for carried in self.holding_arm.carried},
        }

    def carry_on_spoon(self, *, dice: list[FruitPiece]) -> None:
        """
        Let the spoon in the left hand carry dice where they are on it.

        :param dice: The dice.
        """
        self.fruit.grip(pieces=dice)
        self.show_changes()
        arm = self.holding_arm
        tip = self.robot.tip_pose(arm=arm)
        arm.carried.extend(
            HeldBody(
                body_name=die.body_name,
                tip_in_body=np.linalg.inv(
                    self.simulation.led_body_pose(
                        body_name=die.body_name
                    ).transformation()
                )
                @ tip,
            )
            for die in dice
        )

    def scooping_direction(self, *, skin: FruitPiece) -> np.ndarray:
        """
        :param skin: The skin of a half lying cut face up.
        :return: The level direction along the half's length nearer to
            :attr:`scoop_direction`, in the scene.
        """
        length = self.fruit.pose_of(piece=skin).rotation() @ np.array([0.0, 0.0, 1.0])
        length[2] = 0.0
        length /= np.linalg.norm(length)
        return length if length @ self.scoop_direction >= 0.0 else -length

    def spoon_way(
        self, *, skin: FruitPiece, through: np.ndarray, top: float, along: np.ndarray
    ) -> SpoonWay:
        """
        :param skin: The skin of a half lying cut face up.
        :param through: A point the way goes through, in the scene.
        :param top: The height of the half's top, in the scene, in metres.
        :param along: The level direction the way runs, in the scene.
        :return: The spoon's way along the half's length upright through the point:
            the tip of its bowl coming down above the near end of the skin's floor
            there, along it :attr:`scoop_clearance` above, past the far end and up
            again, its bowl tilted at least as far as resting on the floor at its tip
            and on the highest floor behind the tip as far back as the bowl is long,
            rolled after the floor's slope across, tilting and rolling no faster than
            :attr:`tilting_speed`, and turning no more once it rises.
        """
        across = np.cross([0.0, 0.0, 1.0], along)
        floors = [
            SkinFloor(pieces=[skin]).points(
                fruit=self.fruit,
                plane=CuttingPlane(point=through + side * across, normal=across),
                along=along,
            )
            for side in (-self.slope_span, 0.0, self.slope_span)
        ]
        floor = floors[1]
        if len(floor) < 2:
            return SpoonWay(poses=[], rise=0)
        floor[:, 2] += self.scoop_clearance
        reach = floor @ along
        heights = [
            np.interp(reach, side @ along, side[:, 2]) if len(side) else floor[:, 2]
            for side in floors
        ]
        rolls = np.clip(
            np.arctan((heights[2] - heights[0]) / (2 * self.slope_span)),
            -self.roll_limit,
            self.roll_limit,
        )
        height = top + self.stroke_clearance
        beyond = floor[-1] + self.stroke_overshoot * along
        corners = np.vstack(
            [[*floor[0, :2], height], floor, beyond, [*beyond[:2], height]]
        )
        travelled = np.concatenate(
            [[0.0], np.cumsum(np.linalg.norm(np.diff(corners, axis=0), axis=1))]
        )
        distances = np.arange(
            0.0, travelled[-1], self.scoop_speed * self.simulation.time_step
        )
        tips = np.column_stack(
            [np.interp(distances, travelled, corners[:, axis]) for axis in range(3)]
        )
        chord = 2 * self.spoon.bowl_size[0]
        tilts = []
        for tip in tips:
            behind = (tip @ along - reach > 0.0) & (tip @ along - reach <= chord)
            tilts.append(
                np.arctan(
                    np.max(
                        (floor[behind, 2] - tip[2]) / (tip @ along - reach[behind]),
                        initial=max(
                            0.0,
                            (
                                np.interp(tip @ along - chord, reach, floor[:, 2])
                                - tip[2]
                            )
                            / chord,
                        ),
                    )
                )
            )
        rise = int(np.searchsorted(distances, travelled[-2]))
        reached = self.tilts_reached_in_time(tilts=np.array(tilts[: rise + 1]))
        change = self.tilting_speed * self.simulation.time_step
        poses = []
        roll = np.interp(tips[0] @ along, reach, rolls)
        for index, tip in enumerate(tips):
            tilt = reached[min(index, rise)]
            to_tip = np.cos(tilt) * along - np.sin(tilt) * np.array([0.0, 0.0, 1.0])
            if index <= rise:
                roll = np.clip(
                    np.interp(tip @ along, reach, rolls), roll - change, roll + change
                )
            unrolled = np.cross(across, to_tip)
            back = np.cos(roll) * unrolled + np.sin(roll) * np.cross(to_tip, unrolled)
            poses.append(
                SpoonPose(
                    tip=tip,
                    rotation=np.column_stack([to_tip, np.cross(back, to_tip), back]),
                )
            )
        return SpoonWay(poses=poses, rise=rise)

    def tilts_reached_in_time(self, *, tilts: np.ndarray) -> np.ndarray:
        """
        :param tilts: How far the spoon has to tilt its tip down at least at each step
            of its way, in radians.
        :return: The tilts, each raised as little as possible for the spoon to tilt no
            faster than :attr:`tilting_speed` from one step to the next.
        """
        change = self.tilting_speed * self.simulation.time_step
        reached = tilts.copy()
        for index in range(1, len(reached)):
            reached[index] = max(reached[index], reached[index - 1] - change)
        for index in range(len(reached) - 2, -1, -1):
            reached[index] = max(reached[index], reached[index + 1] - change)
        return reached

    def slid_off_skin(
        self, *, way: list[SpoonPose], bowl: SpoonBowl
    ) -> list[np.ndarray]:
        """
        :param way: The spoon's poses on its way, one per step.
        :param bowl: Its bowl.
        :return: The spoon's poses, each slid towards its hollow side in steps of
            :attr:`slide_step` until its bowl reaches into no skin, but no farther than
            :attr:`slide_limit`, as 4x4 homogeneous transformations in the scene.
        """
        transformations = [pose.transformation(spoon=self.spoon) for pose in way]
        tips = np.array([pose.tip for pose in way])
        travelled = np.concatenate(
            [[0.0], np.cumsum(np.linalg.norm(np.diff(tips, axis=0), axis=1))]
        )
        checked = np.unique(
            np.searchsorted(
                travelled, np.arange(0.0, travelled[-1], self.slide_spacing)
            )
        )
        flesh = frozenset({FruitMaterial.FLESH})
        slides, slide = [], 0.0
        for index in checked:
            transformation = transformations[index]
            slid = transformation.copy()
            for slide in np.arange(
                max(0.0, slide - self.slide_step), self.slide_limit, self.slide_step
            ):
                slid[:3, 3] = transformation[:3, 3] - slide * transformation[:3, 2]
                if not self.fruit.bowl_blocked(
                    bowl=bowl,
                    pose=BodyPose.from_transformation(transformation=slid),
                    materials=flesh,
                ):
                    break
            slides.append(slide)
        slid_poses = []
        for index, transformation in enumerate(transformations):
            slid = transformation.copy()
            slid[:3, 3] -= (
                np.interp(travelled[index], travelled[checked], slides)
                * transformation[:3, 2]
            )
            slid_poses.append(slid)
        return slid_poses

    def tip_out(self, *, dice: list[FruitPiece]) -> None:
        """
        Lift the spoon by :attr:`lift_height`, carry it by :meth:`dice_offset`, lower it
        until it or a die on it is :attr:`drop_height` above the board, each motion
        ending gliding straight to where it was meant to, let the dice fall and glide
        the spoon straight up by :attr:`lift_height`.

        :param dice: The dice on the spoon's bowl.
        """
        if not dice:
            return
        arm = self.holding_arm
        tip = self.robot.tip_pose(arm=arm)[:3, 3]
        spoon = self.simulation.led_body_pose(body_name=SpoonName.SPOON)
        carried = np.vstack(
            [
                spoon.to_world(points=self.spoon.surface().vertices),
                *(
                    self.fruit.pose_of(piece=die).to_world(points=die.outline.vertices)
                    for die in dice
                ),
            ]
        )
        up = np.array([0.0, 0.0, self.lift_height])
        across = self.dice_offset(dice=dice, carried=carried, tip=tip + up)
        down = np.array(
            [0.0, 0.0, self.board_size[2] + self.drop_height - carried[:, 2].min()]
        )
        for point in (tip + up, tip + up + across, tip + across + down):
            self.move_hand_to(point=point)
            carried = self.simulation.led_body_pose(body_name=SpoonName.SPOON)
            self.glide(
                body_name=SpoonName.SPOON,
                position=carried.position + point - self.robot.tip_pose(arm=arm)[:3, 3],
                quaternion=carried.quaternion,
                speed=self.tool_speed,
            )
        self.fruit.release(pieces=dice)
        self.show_changes()
        arm.carried = []
        spoon = self.simulation.led_body_pose(body_name=SpoonName.SPOON)
        self.glide(
            body_name=SpoonName.SPOON,
            position=spoon.position + up,
            quaternion=spoon.quaternion,
            speed=self.tool_speed,
        )
        self.simulate(duration=self.rest_duration)

    def dice_offset(
        self, *, dice: list[FruitPiece], carried: np.ndarray, tip: np.ndarray
    ) -> np.ndarray:
        """
        :param dice: The dice on the spoon's bowl.
        :param carried: Points of the spoon and the dice where they are, in the scene.
        :param tip: Where the left hand's tool frame is lifted to, in the scene.
        :return: How far Tracy carries the dice, level, to let them fall: to the place
            nearest :attr:`dice_place` of :meth:`board_places` where they lie
            :attr:`room_gap` clear of every other piece, the spoon over none, and the
            left arm reaches to carry them and lower them onto the board.
        :raises NoRoomOnBoard: If there is no such place.
        """
        corners = np.vstack(
            [
                self.fruit.pose_of(piece=die).to_world(points=die.outline.vertices)
                for die in dice
            ]
        )
        footprint = BoardArea(
            low=corners[:, :2].min(axis=0), high=corners[:, :2].max(axis=0)
        )
        spoon = BoardArea(
            low=carried[:, :2].min(axis=0), high=carried[:, :2].max(axis=0)
        )
        others = [
            self.footprint(piece=piece)
            for piece in self.fruit.pieces
            if piece not in dice
        ]
        places = self.board_places(footprint=footprint)
        lowest = self.board_size[2] + self.drop_height - carried[:, 2].min()
        for place in places[
            np.argsort(
                np.linalg.norm(places - self.dice_place[:2], axis=1), kind="stable"
            )
        ]:
            offset = place - (footprint.low + footprint.high) / 2
            if all(
                footprint.moved(offset=offset).is_apart_from(
                    other=other, gap=self.room_gap
                )
                and spoon.moved(offset=offset).is_apart_from(other=other, gap=0.0)
                for other in others
            ) and self.hand_reaches_points(
                points=[
                    tip + [*offset, 0.0],
                    tip + [*offset, lowest - self.lift_height],
                ]
            ):
                return np.array([*offset, 0.0])
        raise NoRoomOnBoard(piece_name=dice[0].body_name)


# %% entry point


if __name__ == "__main__":
    TracyScoopingDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado, open it, take the pit out, score "
        "a grid into one half and scoop it out."
    )
