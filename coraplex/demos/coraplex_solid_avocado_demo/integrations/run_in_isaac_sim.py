"""
Runs a demonstration with the solid avocado in Isaac Sim's PhysX instead of MuJoCo, in
Isaac Sim's window or headless, from this folder with a Python that has Isaac Sim and
the workspace's packages: ``python -m integrations.run_in_isaac_sim slicing --seed 7``.
"""

from __future__ import annotations

import argparse
import importlib
from enum import StrEnum
from pathlib import Path

from demos.demonstrations import Demonstration
from isaacsim import SimulationApp

# %% names


class DeferredModuleName(StrEnum):
    """
    The modules imported only once they are needed: Isaac Sim's once it runs, and ROS's
    and cramera's only for a run published on them.
    """

    STUDIO = "integrations.isaac_studio"
    """
    The studio that builds the scene on Isaac Sim's stage.
    """

    ROS_PUBLISHING = "integrations.publish_on_ros"
    """
    Runs a demonstration while its world of pieces is published on ROS 2.
    """

    CRAMERA_PUBLISHING = "integrations.publish_on_cramera"
    """
    Runs a demonstration while the cramera viewer follows its pieces and tools.
    """


# %% entry point


def main() -> None:
    """
    Start Isaac Sim, run the demonstration chosen on the command line in it, print the
    seed and what the avocado's material put up against the tools, write the stage or
    the recording of the run if asked, and close Isaac Sim.
    """
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "demonstration",
        type=Demonstration,
        choices=list(Demonstration),
        help="the demonstration to run",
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
    writing = parser.add_mutually_exclusive_group()
    writing.add_argument(
        "--save-usd",
        type=Path,
        default=None,
        help="write the stage as the run leaves it to this USD file, its paintings "
        "into a folder named after it next to it",
    )
    writing.add_argument(
        "--record-usd",
        type=Path,
        default=None,
        help="record the run to this USD file, which Isaac Sim plays back smoothly on "
        "its timeline, its paintings into a folder named after it next to it",
    )
    parser.add_argument(
        "--prepare-cuts",
        action="store_true",
        help="work out what a begun cut will make in another process while the blade "
        "goes on, so a cut pauses the run only for adding the pieces' bodies",
    )
    publishing = parser.add_mutually_exclusive_group()
    publishing.add_argument(
        "--ros",
        action="store_true",
        help="publish the world of the pieces on ROS 2 while running, and until Enter "
        "is pressed",
    )
    publishing.add_argument(
        "--cramera",
        action="store_true",
        help="serve the pieces, the board and the tools to the cramera viewer while "
        "running, and until Enter is pressed",
    )
    parser.add_argument(
        "--name",
        default=None,
        help="with --cramera, save the recording under this name once Enter is pressed, "
        "listed as the demonstration, seed and simulator",
    )
    arguments = parser.parse_args()
    if arguments.name is not None and not arguments.cramera:
        parser.error("--name saves a cramera recording, so it needs --cramera")
    app = SimulationApp({"headless": arguments.headless})
    studio_module = importlib.import_module(DeferredModuleName.STUDIO)
    output = arguments.save_usd or arguments.record_usd
    studio = (
        studio_module.IsaacStudio(app=app)
        if output is None
        else studio_module.IsaacStudio(
            app=app,
            paintings_folder=output.parent / f"{output.stem}_paintings",
            stage_folder=output.parent,
            records_stage=arguments.record_usd is not None,
        )
    )
    if arguments.cramera:
        demonstration = importlib.import_module(
            DeferredModuleName.CRAMERA_PUBLISHING
        ).main(
            arguments.demonstration,
            not arguments.headless,
            arguments.speed,
            arguments.seed,
            arguments.firmness,
            name=arguments.name,
            studio=studio,
            prepares_cuts=arguments.prepare_cuts,
        )
    elif arguments.ros:
        demonstration = importlib.import_module(DeferredModuleName.ROS_PUBLISHING).main(
            arguments.demonstration,
            arguments.headless,
            arguments.speed,
            arguments.seed,
            arguments.firmness,
            studio=studio,
            prepares_cuts=arguments.prepare_cuts,
        )
    else:
        demonstration = arguments.demonstration.create(
            headless=arguments.headless,
            playback_speed=arguments.speed,
            pit_seed=arguments.seed,
            firmness=arguments.firmness,
            studio=studio,
            prepares_cuts=arguments.prepare_cuts,
        )
        demonstration.run()
    print(f"The avocado came from seed {demonstration.pit_seed}.")
    print(demonstration.texture_report())
    if arguments.save_usd is not None:
        demonstration.update_fruit_world()
        studio.write_stage(path=output, fruit_world=demonstration.fruit_world)
        print(f"Wrote the stage to {output}.")
    if arguments.record_usd is not None:
        simulation = demonstration.simulation
        simulation.recording.write(path=output, time=simulation.time)
        print(f"Recorded the run to {output}; play it in Isaac Sim's timeline.")
    app.close()


if __name__ == "__main__":
    main()
