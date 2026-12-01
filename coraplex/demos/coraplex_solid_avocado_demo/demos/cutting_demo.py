"""
A knife halves the solid avocado, lying on a cutting board, round its pit; the upper
half is laid aside cut face up and the pit is lifted out.
"""

from __future__ import annotations

from dataclasses import dataclass

import mujoco
import numpy as np

from demos.solid_avocado_demonstration import SolidAvocadoDemonstration

# %% the demonstration


@dataclass(kw_only=True)
class AvocadoCuttingDemonstration(SolidAvocadoDemonstration):
    """
    The knife halves the avocado lying on its side on the board, held in place while it
    is cut, as a hand would hold it.
    """

    def place_avocado(self, *, avocado: mujoco.MjsBody) -> None:
        avocado.pos = [-0.055, 0, self.board_size[2] + 0.036]
        avocado.quat = [np.sqrt(0.5), 0, np.sqrt(0.5), 0]

    def run(self) -> None:
        with self.shown():
            self.fruit.hold(pieces=list(self.fruit.pieces))
            self.show_model()
            self.halve()


# %% entry point


if __name__ == "__main__":
    AvocadoCuttingDemonstration.run_from_command_line(
        description="Halve a solid avocado round its pit in MuJoCo and lift the pit out."
    )
