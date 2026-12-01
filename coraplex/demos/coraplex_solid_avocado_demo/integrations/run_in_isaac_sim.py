"""
Runs a demonstration with the solid avocado in Isaac Sim's PhysX instead of MuJoCo, in
Isaac Sim's window or headless, from this folder with a Python that has Isaac Sim and
the workspace's packages: ``python -m integrations.run_in_isaac_sim slicing --seed 7``.
"""

from __future__ import annotations

import argparse
import importlib
from enum import StrEnum

from demos.demonstrations import Demonstration
from isaacsim import SimulationApp

# %% names


class IsaacModuleName(StrEnum):
    """
    The modules that need Isaac Sim running before they are imported.
    """

    STUDIO = "integrations.isaac_studio"
    """
    The studio that builds the scene on Isaac Sim's stage.
    """


# %% entry point


def main() -> None:
    """
    Start Isaac Sim, run the demonstration chosen on the command line in it, print the
    seed and what the avocado's material put up against the tools, and close Isaac Sim.
    """
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "demonstration",
        choices=[demonstration.value for demonstration in Demonstration],
    )
    parser.add_argument(
        "--headless", action="store_true", help="run without Isaac Sim's window"
    )
    parser.add_argument(
        "--speed",
        type=float,
        default=1.0,
        help="simulated seconds shown per second; 1 is real time, 0.5 half speed",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="the seed of the avocado's pit, ripeness and look",
    )
    parser.add_argument(
        "--firmness",
        type=float,
        default=None,
        help="how firm the avocado is in newtons, from 200 (hard) to 7 (overripe)",
    )
    arguments = parser.parse_args()
    app = SimulationApp({"headless": arguments.headless})
    studio = importlib.import_module(IsaacModuleName.STUDIO).IsaacStudio(app=app)
    demonstration = Demonstration(arguments.demonstration).create(
        headless=arguments.headless,
        playback_speed=arguments.speed,
        pit_seed=arguments.seed,
        firmness=arguments.firmness,
        studio=studio,
    )
    demonstration.run()
    print(f"The avocado came from seed {demonstration.pit_seed}.")
    print(demonstration.texture_report())
    app.close()


if __name__ == "__main__":
    main()
