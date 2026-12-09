"""
Tracy halves the solid avocado with both hands, opens it and dices the upper half where
it set it down, cut face down, with the knife straight down through it.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from fruit.cutting import FruitPiece
from fruit.knife_strokes import DownwardStroke

from demos.studio import SceneName
from demos.tracy_opening_demo import TracyOpeningDemonstration

# %% the demonstration


@dataclass(kw_only=True)
class TracyDicingDemonstration(TracyOpeningDemonstration):
    """
    Tracy halves and opens the avocado, then dices the upper half, held where it lies
    cut face down, first with cuts across the board's width, then across its length, and
    lets the dice go.
    """

    dice_size: float = 0.016
    """
    How far apart neighbouring cuts of one direction are, in metres.
    """

    edge_overhang: float = 0.005
    """
    How far the knife's edge reaches past what it dices on the side of the other pieces,
    in metres; the rest of the edge reaches out the other way.
    """

    def run(self) -> None:
        """
        Plan Tracy's motions, halve the avocado with both hands, open it and dice the
        upper half; see :meth:`TracyOpeningDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.halve_with_both_hands()
            dice = self.dice(piece=self.open_avocado())
            self.bring_knife_back()
            self.fruit.release(pieces=dice)
            self.show_changes()
            self.simulate(duration=self.rest_duration)

    def dice(self, *, piece: FruitPiece) -> list[FruitPiece]:
        """
        Hold a piece where it lies and cut it straight down at :attr:`dice_size` apart
        across the board's width, then across its length.

        :param piece: A piece of the avocado lying on the board.
        :return: The dice, held where they were cut.
        """
        fruit = self.fruit
        fruit.hold(pieces=[piece])
        self.show_changes()
        dice = [piece]
        for normal in (np.array([0.0, 1.0, 0.0]), np.array([1.0, 0.0, 0.0])):
            for point in self.cut_points(pieces=dice, normal=normal):
                before = set(fruit.pieces)
                self.cut_straight_down(point=point, normal=normal, pieces=dice)
                dice = [
                    entry
                    for entry in fruit.pieces
                    if entry in dice or entry not in before
                ]
        return dice

    def cut_points(
        self, *, pieces: list[FruitPiece], normal: np.ndarray
    ) -> list[np.ndarray]:
        """
        :param pieces: Pieces lying on the board.
        :param normal: A level direction in the scene.
        :return: Points in the scene the cuts across the direction go through,
            :attr:`dice_size` apart and centred on what the pieces cover along it,
            each where the middle of the knife's edge cuts through.
        """
        corners = self.corners(pieces=pieces)
        middle = (corners.min(axis=0) + corners.max(axis=0)) / 2
        along_edge = np.cross([0.0, 0.0, 1.0], normal)
        others = self.corners(
            pieces=[piece for piece in self.fruit.pieces if piece not in pieces]
        )
        reach = corners @ along_edge
        edge_middle = (
            reach.min() - self.edge_overhang + self.blade.edge_length / 2
            if (others @ along_edge).mean() < middle @ along_edge
            else reach.max() + self.edge_overhang - self.blade.edge_length / 2
        )
        middle = middle + (edge_middle - middle @ along_edge) * along_edge
        cut_count = int(np.ceil(np.ptp(corners @ normal) / self.dice_size)) - 1
        return [
            middle + (index - (cut_count - 1) / 2) * self.dice_size * normal
            for index in range(cut_count)
        ]

    def corners(self, *, pieces: list[FruitPiece]) -> np.ndarray:
        """
        :param pieces: Pieces of the avocado.
        :return: The corners of their outlines in the scene, one row each.
        """
        return np.vstack(
            [np.empty((0, 3))]
            + [
                self.fruit.pose_of(piece=piece).to_world(points=piece.outline.vertices)
                for piece in pieces
            ]
        )

    def cut_straight_down(
        self, *, point: np.ndarray, normal: np.ndarray, pieces: list[FruitPiece]
    ) -> None:
        """
        Bring the knife over a point, cut straight down through the pieces there along
        the plane across a direction, hold what it cut where it lies, as a cook's other
        hand does, and lift the knife out again.

        :param point: A point of the plane, in the scene.
        :param normal: The plane's level normal, in the scene.
        :param pieces: The pieces the cut may cut.
        """
        whole = self.whole_fruit
        stroke = DownwardStroke(
            through=whole.rotation().T @ (point - whole.position),
            across_blade=whole.rotation().T @ normal,
            pieces=pieces,
        )
        above = next(iter(stroke.blade_path(demonstration=self, fruit_pose=whole)))
        self.move_knife_to(blade_pose=above)
        self.fruit.hold(pieces=[entry.piece for entry in self.cut_along(stroke=stroke)])
        self.show_changes()
        self.glide(
            body_name=SceneName.KNIFE,
            position=above.edge,
            quaternion=above.quaternion(),
            speed=self.tool_speed,
        )


# %% entry point


if __name__ == "__main__":
    TracyDicingDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado, open it and dice one half."
    )
