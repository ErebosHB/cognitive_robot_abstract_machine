"""
The laboratory devices #174 to #185 of ``private_meshes`` in MuJoCo, one at a time, to
inspect them: move their joints with the viewer's control sliders, and take their loose
parts off by releasing their welds in the viewer's equality panel.

Run it from this folder::

    python demo.py bench_meter
    python demo.py sample_cup --checkout ~/workspace/src/private_meshes
    python demo.py sample_cup --headless
    python demo.py --headless
"""

from __future__ import annotations

import argparse
import logging
from enum import StrEnum
from pathlib import Path

from laboratory_devices.devices import LaboratoryDevice
from laboratory_devices.inspection import DeviceInspection
from laboratory_devices.models import (
    CheckedOutModels,
    LaboratoryModels,
    PublishedModels,
)
from laboratory_devices.scene import DeviceScene

# %% the command line


class CommandLineArgument(StrEnum):
    """
    The arguments of the demo's command line.
    """

    DEVICE = "device"
    CHECKOUT = "--checkout"
    HEADLESS = "--headless"


def command_line_parser() -> argparse.ArgumentParser:
    """
    :return: The parser of the demo's command line.
    """
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        CommandLineArgument.DEVICE,
        nargs="?",
        choices=[device.command_line_name for device in LaboratoryDevice],
        help="the device to show in MuJoCo's viewer",
    )
    parser.add_argument(
        CommandLineArgument.CHECKOUT,
        type=Path,
        help=(
            "a checkout of private_meshes to read the models from, in place of the "
            "files published at the pinned commit"
        ),
    )
    parser.add_argument(
        CommandLineArgument.HEADLESS,
        action="store_true",
        help=(
            "simulate the device for a moment without a viewer, or every device if "
            "none is named, as CI does"
        ),
    )
    return parser


# %% the demo


def main(*, headless: bool = False) -> None:
    """
    Show the device named on the command line in MuJoCo's viewer until the viewer is
    closed, or, without a viewer, simulate it, or every device if none is named, for a
    moment.

    :param headless: Whether the devices are simulated without a viewer, whatever the
        command line says.
    """
    logging.basicConfig(level=logging.INFO)
    parser = command_line_parser()
    arguments = parser.parse_args()
    headless = headless or arguments.headless
    if not headless and arguments.device is None:
        parser.error("name the device to show, or simulate them all with --headless")
    models: LaboratoryModels = (
        PublishedModels()
        if arguments.checkout is None
        else CheckedOutModels(checkout=arguments.checkout)
    )
    devices = (
        list(LaboratoryDevice)
        if arguments.device is None
        else [LaboratoryDevice.from_command_line_name(name=arguments.device)]
    )
    for device in devices:
        DeviceInspection(
            scene=DeviceScene(device=device, models=models), headless=headless
        ).run()


if __name__ == "__main__":
    main()
