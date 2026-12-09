"""
Tracy halves the solid avocado with both hands and opens it: it twists the upper half
off the lower one, which keeps the pit, and sets it down beside it.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from fruit.cutting import FruitPiece
from fruit.fruit_material import FruitMaterial

from demos.tracy_cutting_demo import TracyCuttingDemonstration

# %% the demonstration


@dataclass(kw_only=True)
class TracyOpeningDemonstration(TracyCuttingDemonstration):
    """
    Tracy halves the avocado with both hands, then grasps the upper half with its left
    hand, twists it off the lower half, which keeps the pit, and sets it down cut face
    down beside it.
    """

    def run(self) -> None:
        """
        Plan Tracy's motions, halve the avocado with both hands and open it; see
        :meth:`TracyCuttingDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.halve_with_both_hands()
            self.open_avocado()
            self.simulate(duration=self.rest_duration)

    def lower_half(self) -> FruitPiece:
        """
        :return: The half lying cut face up, which keeps the pit.
        """
        return self.fruit.piece_with(material=FruitMaterial.PIT)

    def open_avocado(self) -> FruitPiece:
        """
        Hold the lower half in place, as a second hand would, grasp the upper half with
        the left hand across its narrow side, twist it off and set it down
        :attr:`upper_half_set_aside` away, then park the left arm.

        :return: The upper half, set down.
        """
        lower = self.lower_half()
        upper = next(piece for piece in self.fruit.pieces if piece is not lower)
        self.fruit.hold(pieces=[lower])
        self.show_changes()
        self.grasp(piece=upper, closing_direction=np.array([1.0, 0.0, 0.0]))
        self.twist_hand(arm=self.holding_arm)
        self.set_held_piece_down(offset=self.upper_half_set_aside)
        self.fruit.release(pieces=[self.lower_half()])
        self.show_changes()
        self.park_holding_arm()
        return upper


# %% entry point


if __name__ == "__main__":
    TracyOpeningDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado with both hands and open it."
    )
