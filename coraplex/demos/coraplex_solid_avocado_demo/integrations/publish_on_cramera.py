"""
Runs a demonstration with the solid avocado while the cramera viewer follows its painted
pieces and the tools live, then saves the run as a recording the viewer can replay.

Needs cramera-bridge (https://github.com/AICOR-Solutions/cramera) installed.
"""

from __future__ import annotations

import argparse

from cramera_bridge.visualization import LiveVisualization

from demos.demonstrations import Demonstration
from integrations.fruit_world import FruitWorld
from integrations.mirrored_equipment import MirroredEquipment

# %% entry point


def main(
    demonstration: Demonstration,
    mujoco_viewer: bool,
    playback_speed: float,
    pit_seed: int | None,
    firmness: float | None = None,
    wait: bool = True,
) -> None:
    """
    Run a demonstration while the cramera viewer follows its world of pieces, the board
    and the tools.

    :param demonstration: The demonstration.
    :param mujoco_viewer: Whether to show the run in MuJoCo's viewer as well; without it
        the run still keeps to the playback speed, for cramera to follow.
    :param playback_speed: Simulated seconds shown per second.
    :param pit_seed: The seed of the avocado's random pit; None draws one.
    :param firmness: How firm the avocado is, in newtons; None draws a firmness from the
        seed.
    :param wait: Whether to keep serving the pieces until Enter is pressed.
    """
    running = demonstration.create(
        headless=not mujoco_viewer,
        paced=True,
        playback_speed=playback_speed,
        pit_seed=pit_seed,
        firmness=firmness,
        fruit_world=FruitWorld(equipment=MirroredEquipment()),
    )
    # The demonstrations publish no markers or images on ROS, and cramera-bridge's
    # threads reading them can deadlock with a change of the world's model.
    visualization = LiveVisualization(
        world=running.fruit_world.world,
        read_ros_markers=False,
        read_robokudo_images=False,
    ).start()
    try:
        print(
            f"Serving the avocado's world to cramera at {visualization.url()}. Start "
            f"the viewer with 'cramera' and open "
            f"http://127.0.0.1:8711/?live={visualization.url()}"
        )
        running.run()
        if wait:
            input(
                f"The {demonstration} demonstration has ended with "
                f"{len(running.fruit.pieces)} pieces. Press Enter to stop serving them "
                f"and save the recording."
            )
    finally:
        visualization.stop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Run a solid avocado demonstration while cramera follows its pieces."
    )
    parser.add_argument(
        "demonstration",
        type=Demonstration,
        choices=list(Demonstration),
        help="the demonstration to run",
    )
    parser.add_argument(
        "--mujoco", action="store_true", help="show the run in MuJoCo's viewer as well"
    )
    parser.add_argument(
        "--speed",
        type=float,
        default=1.0,
        help="simulated seconds shown per second; 1 is real time, 0.5 half speed",
    )
    parser.add_argument(
        "--seed", type=int, default=None, help="the seed of the random pit"
    )
    parser.add_argument(
        "--firmness",
        type=float,
        default=None,
        help="how firm the avocado is in newtons, from 200 (hard) to 7 (overripe)",
    )
    parser.add_argument(
        "--no-wait",
        action="store_true",
        help="stop serving and save the recording as soon as the demonstration ends",
    )
    arguments = parser.parse_args()
    main(
        arguments.demonstration,
        arguments.mujoco,
        arguments.speed,
        arguments.seed,
        arguments.firmness,
        wait=not arguments.no_wait,
    )
