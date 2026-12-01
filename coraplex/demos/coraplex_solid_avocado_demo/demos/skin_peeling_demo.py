"""
The solid avocado, held by two poles, is peeled: a knife scores its skin lengthwise into
strips, cutting through the skin only, and two strips the poles do not pierce are peeled
off the flesh from their end, bending as they come off, and laid along the board.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from itertools import pairwise

import numpy as np
from fruit.cutting import BodyPose, CuttableFruit, CuttingPlane, FruitPiece
from fruit.fruit_material import FruitMaterial
from fruit.knife_strokes import ScoringStroke
from scipy.spatial.transform import Rotation

from demos.exceptions import FruitNotCut
from demos.held_avocado_demonstration import HeldAvocadoDemonstration

# %% the demonstration


@dataclass(kw_only=True)
class SkinPeelingDemonstration(HeldAvocadoDemonstration):
    """
    The knife scores the held avocado's skin into strips, some of which are then peeled
    off.
    """

    strip_count: int = 8
    """
    Number of strips the skin is scored into; even, as a stroke scores two lines.
    """

    peeled_strips: int = 2
    """
    Number of strips the poles do not pierce that are peeled off.
    """

    scoring_depth: float = 0.003
    """
    Depth under the surface to which the cutting edge scores, in metres.
    """

    hinge_spacing: float = 0.012
    """
    Distance between the lines a peeled strip bends along, in metres.
    """

    peel_duration: float = 3.0
    """
    Time peeling a strip off takes, in seconds.
    """

    strip_column: float = -0.19
    """
    Position along the board of the base end of each strip laid down, in metres.
    """

    strip_spacing: float = 0.038
    """
    Distance between neighbouring strips laid on the board, in metres.
    """

    def run(self) -> None:
        fruit = self.fruit
        with self.shown():
            middle = np.array([0.0, 0.0, self.fruit_length / 2])
            for number in range(self.strip_count // 2):
                angle = (number + 0.5) * 2 * np.pi / self.strip_count
                self.cut_along(
                    stroke=ScoringStroke(
                        through=middle,
                        across_blade=np.array([-np.sin(angle), np.cos(angle), 0.0]),
                        approach=np.array([-1.0, 0.0, 0.0]),
                        depth=self.scoring_depth,
                    )
                )
                if len(fruit.pieces) != 2 * (number + 1):
                    raise FruitNotCut(
                        expected_pieces=2 * (number + 1),
                        actual_pieces=len(fruit.pieces),
                    )
            self.put_knife_away()
            fruit.separate(
                piece=fruit.piece_with(material=FruitMaterial.FLESH),
                material=FruitMaterial.SKIN,
            )
            self.show_changes()
            loose = sorted(
                (
                    piece
                    for piece in fruit.pieces
                    if piece.materials() == {FruitMaterial.SKIN}
                    and not fruit.reaches_holder(
                        piece=piece, pose=fruit.pose_of(piece=piece)
                    )
                ),
                key=lambda piece: (
                    -self.simulation.centre_of_mass(body_name=piece.body_name)[2]
                ),
            )
            peeled = loose[: self.peeled_strips]
            for number, strip in enumerate(peeled):
                self.peel(
                    strip=strip,
                    row=(number - (len(peeled) - 1) / 2) * self.strip_spacing,
                )

    def peel(self, *, strip: FruitPiece, row: float) -> None:
        """
        Cut a strip into hinged segments, straighten its hinges one after another from
        the stem towards the base so that it comes off the flesh from its end, and lay
        it flat along the board, inside up, just above it.

        :param strip: A strip of skin on the avocado.
        :param row: Where across the board the strip is laid, in metres.
        """
        axis = self.whole_fruit.rotation() @ np.array([0.0, 0.0, 1.0])
        reach = (
            self.fruit.pose_of(piece=strip).to_world(points=strip.outline.vertices)
            - self.whole_fruit.position
        ) @ axis
        segments = self.fruit.hinge(
            piece=strip,
            planes=[
                CuttingPlane(
                    point=self.whole_fruit.position + position * axis, normal=axis
                )
                for position in np.arange(
                    reach.min() + self.hinge_spacing, reach.max(), self.hinge_spacing
                )
            ],
        )
        self.fruit.grip(pieces=segments)
        self.show_changes()
        hinged = HingedStrip.from_segments(fruit=self.fruit, segments=segments)
        hinge_count = len(hinged.flat_angles)
        from_stem = hinge_count - 1 - np.arange(hinge_count)
        steps = round(self.peel_duration / self.simulation.time_step)
        for step in range(1, steps + 1):
            straightened = np.clip(
                (step / steps * hinge_count - from_stem) / 2, 0.0, 1.0
            )
            straightened[0] = 0.0
            self.move_segments(
                hinged=hinged,
                straightened=straightened,
                rotation=np.eye(3),
                translation=np.zeros(3),
            )
            self.step()
        straight = np.ones(hinge_count)
        corners = np.vstack(
            [
                hinged.body_pose.to_world(points=segment.outline.vertices) @ turned.T
                + moved
                for segment, (turned, moved) in zip(
                    hinged.segments, hinged.placements(straightened=straight)
                )
            ]
        )
        offset = np.mean(hinged.centres, axis=0) - self.whole_fruit.position
        outward = offset - (offset @ axis) * axis
        along = hinged.chords[0]
        outside = outward - (outward @ along) * along
        outside /= np.linalg.norm(outside)
        rotation = (
            np.diag([1.0, -1.0, -1.0])
            @ np.column_stack([along, np.cross(outside, along), outside]).T
        )
        laid = corners @ rotation.T
        lowest, highest = laid.min(axis=0), laid.max(axis=0)
        centre = corners.mean(axis=0)
        end = (
            rotation @ centre
            + np.array([self.strip_column, row, self.board_size[2] + self.drop_height])
            - np.array([lowest[0], (lowest[1] + highest[1]) / 2, lowest[2]])
        )
        turn = Rotation.from_matrix(rotation).as_rotvec()
        carried = max(centre[2], end[2]) + self.lift_height
        steps = round(self.lay_aside_duration / self.simulation.time_step)
        for step in range(1, steps + 1):
            position, across = self.carried_position(
                start=centre, end=end, carried=carried, progress=step / steps
            )
            turning = Rotation.from_rotvec(across * turn).as_matrix()
            straightened = straight.copy()
            straightened[0] = across
            self.move_segments(
                hinged=hinged,
                straightened=straightened,
                rotation=turning,
                translation=position - turning @ centre,
            )
            self.step()
        self.fruit.release(pieces=segments)
        self.show_changes()
        self.simulate(duration=self.rest_duration)

    def move_segments(
        self,
        *,
        hinged: HingedStrip,
        straightened: np.ndarray,
        rotation: np.ndarray,
        translation: np.ndarray,
    ) -> None:
        """
        Put the gripped segments of a strip where straightening its hinges by given
        amounts, then turning and moving the whole strip, puts them.

        :param hinged: The strip.
        :param straightened: How far each hinge is straightened, from 0 for not at all
            to 1 for fully.
        :param rotation: How the whole strip is turned afterwards, in the world.
        :param translation: How far it is moved after turning, in the world, in metres.
        """
        start = hinged.body_pose
        for segment, (turned, moved) in zip(
            hinged.segments, hinged.placements(straightened=straightened)
        ):
            self.simulation.move_led_body(
                body_name=segment.body_name,
                position=rotation @ (turned @ start.position + moved) + translation,
                quaternion=Rotation.from_matrix(
                    rotation @ turned @ start.rotation()
                ).as_quat(scalar_first=True),
            )


# %% a strip that bends


@dataclass(kw_only=True)
class HingedStrip:
    """
    A strip of skin cut into segments, each joined to the next by a hinge, as it lay
    when it was cut; straightening its hinges lays its segments in a line.
    """

    segments: list[FruitPiece]
    """
    The segments, from the base to the stem; the first stays where it is.
    """

    body_pose: BodyPose
    """
    Where the bodies of all segments were when the strip was cut into them.
    """

    hinge_ends: list[list[np.ndarray]]
    """
    The two ends of the line each hinge turns about, in the world, in metres, from the
    hinge at the base to the one at the stem.
    """

    centres: list[np.ndarray]
    """
    The centre of mass of each segment, in the world, in metres.
    """

    chords: np.ndarray = field(init=False)
    """
    The direction of each segment, from where it begins to where it ends: its centre at
    either end of the strip, else the middles of its hinges.
    """

    flat_angles: np.ndarray = field(init=False)
    """
    How far each hinge turns the segments beyond it to bring them in line with the
    segment before it, in radians.
    """

    def __post_init__(self) -> None:
        """
        Work out :attr:`chords` and :attr:`flat_angles`.
        """
        middles = [(start + end) / 2 for start, end in self.hinge_ends]
        chords = np.diff(
            np.array([self.centres[0], *middles, self.centres[-1]]), axis=0
        )
        self.chords = chords / np.linalg.norm(chords, axis=1, keepdims=True)
        angles = []
        for (start, end), behind, ahead in zip(
            self.hinge_ends, self.chords, self.chords[1:]
        ):
            axis = (end - start) / np.linalg.norm(end - start)
            behind_across = behind - (behind @ axis) * axis
            ahead_across = ahead - (ahead @ axis) * axis
            angles.append(
                np.arctan2(
                    axis @ np.cross(ahead_across, behind_across),
                    ahead_across @ behind_across,
                )
            )
        self.flat_angles = np.array(angles)

    @classmethod
    def from_segments(
        cls, *, fruit: CuttableFruit, segments: list[FruitPiece]
    ) -> HingedStrip:
        """
        :param fruit: The fruit the strip is a piece of.
        :param segments: The segments :meth:`CuttableFruit.hinge` cut the strip into,
            still where they were cut.
        :return: The strip.
        """
        pose = fruit.pose_of(piece=segments[0])
        return cls(
            segments=segments,
            body_pose=pose,
            hinge_ends=[
                fruit.hinge_ends(first=first, second=second)
                for first, second in pairwise(segments)
            ],
            centres=[
                pose.to_world(points=segment.mass_distribution().centre[None])[0]
                for segment in segments
            ],
        )

    def placements(
        self, *, straightened: np.ndarray
    ) -> list[tuple[np.ndarray, np.ndarray]]:
        """
        :param straightened: How far each hinge is straightened, from 0 for not at all
            to 1 for fully.
        :return: For each segment, the rotation and then the translation, in the world,
            in metres, that move it from where it was cut to where it is then; each
            hinge turns about its line as it lay, after the hinges before it.
        """
        turned, moved = np.eye(3), np.zeros(3)
        placements = [(turned, moved)]
        for (start, end), fraction, angle in zip(
            self.hinge_ends, straightened, self.flat_angles
        ):
            axis = (end - start) / np.linalg.norm(end - start)
            matrix = Rotation.from_rotvec(fraction * angle * axis).as_matrix()
            moved = turned @ (start - matrix @ start) + moved
            turned = turned @ matrix
            placements.append((turned, moved))
        return placements


# %% entry point


if __name__ == "__main__":
    SkinPeelingDemonstration.run_from_command_line(
        description="Score the skin of a solid avocado held by two poles in MuJoCo and "
        "peel two strips off."
    )
