"""
A knife halves the solid avocado, held by two poles, round its pit, and cuts the half
left on the poles crosswise into slices that fall onto the board.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from fruit.knife_strokes import DownwardStroke

from demos.exceptions import FruitNotCut
from demos.held_avocado_demonstration import HeldAvocadoDemonstration

# %% the demonstration


@dataclass(kw_only=True)
class AvocadoSlicingDemonstration(HeldAvocadoDemonstration):
    """
    The knife halves the held avocado and slices the half the poles hold.
    """

    slice_positions: list[float] = field(
        default_factory=lambda: [0.026, 0.038, 0.050, 0.062, 0.074]
    )
    """
    Positions of the crosswise cuts along the long axis from the base, in metres; the
    slices lie between neighbouring cuts.
    """

    fall_duration: float = 1.0
    """
    Time a slice is left to fall onto the board, in seconds.
    """

    def run(self) -> None:
        with self.shown():
            rest = self.halve()
            for position in self.slice_positions:
                expected_pieces = len(self.fruit.pieces) + 1
                cut_off = self.cut_along(
                    stroke=DownwardStroke(
                        through=np.array([0.0, 0.0, position]),
                        across_blade=np.array([0.0, 0.0, 1.0]),
                        pieces=[rest],
                    )
                )
                if len(self.fruit.pieces) != expected_pieces:
                    raise FruitNotCut(
                        expected_pieces=expected_pieces,
                        actual_pieces=len(self.fruit.pieces),
                    )
                self.simulate(duration=self.fall_duration)
                rest = next(entry.piece for entry in cut_off if entry.on_normal_side)


# %% entry point


if __name__ == "__main__":
    AvocadoSlicingDemonstration.run_from_command_line(
        description="Halve a solid avocado held by two poles in MuJoCo and slice a half."
    )
