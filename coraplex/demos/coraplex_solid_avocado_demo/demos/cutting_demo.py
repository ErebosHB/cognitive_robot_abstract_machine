"""
A knife halves the solid avocado, lying on a cutting board, round its pit; the upper
half is laid aside cut face up and the pit is lifted out.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from fruit.cutting import BodyPose
from scipy.spatial.transform import Rotation

from demos.solid_avocado_demonstration import SolidAvocadoDemonstration

# %% the demonstration


@dataclass(kw_only=True)
class AvocadoCuttingDemonstration(SolidAvocadoDemonstration):
    """
    The knife halves the avocado lying on its side on the board, held in place while it
    is cut, as a hand would hold it.
    """

    avocado_heading: float = 0.0
    """
    How far the avocado lying on its side is turned about the vertical through the
    middle of the board from lying along the board's length, its stem towards +x, in
    radians.
    """

    def avocado_placement(self) -> BodyPose:
        heading = Rotation.from_rotvec([0.0, 0.0, self.avocado_heading])
        return BodyPose(
            position=heading.apply([-0.055, 0.0, self.board_size[2] + 0.036]),
            quaternion=(
                heading * Rotation.from_quat([0.0, np.sqrt(0.5), 0.0, np.sqrt(0.5)])
            ).as_quat(scalar_first=True),
            velocity=np.zeros(6),
        )

    def run(self) -> None:
        with self.shown():
            self.fruit.hold(pieces=list(self.fruit.pieces))
            self.show_changes()
            self.halve()


# %% entry point


if __name__ == "__main__":
    AvocadoCuttingDemonstration.run_from_command_line(
        description="Halve a solid avocado round its pit in MuJoCo and lift the pit out."
    )
