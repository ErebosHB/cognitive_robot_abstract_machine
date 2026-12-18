"""
The HSR guides the guests from the door to the free seats of the sofa in MuJoCo, while
RoboKudo perceives their faces and the sofa in recordings of the real head camera.
Start RoboKudo's ``guest_guiding`` pipeline, then run this from its folder with a door
and a sofa recording per guest::

    python guide_guests_in_recordings.py --guest <door> <sofa> --guest <door> <sofa>
"""

from __future__ import annotations

import argparse
from pathlib import Path

from coraplex.guest_guiding.recordings import (
    GuestRecordings,
    RecordedGuestGuidingDemonstration,
)
from coraplex.guest_guiding.introductions import ScriptedHost
from coraplex.voices.spoken import SpokenVoice

# %% running it

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Guide guests to the free seats of the sofa in MuJoCo, perceiving their faces and the sofa in recordings of the HSR's head camera."
    )
    parser.add_argument(
        "--guest",
        nargs=2,
        type=Path,
        action="append",
        required=True,
        metavar=("DOOR", "SOFA"),
        help="ros2 bag folders of one guest: at the door, and the sofa as the robot finds it with them",
    )
    demonstration = RecordedGuestGuidingDemonstration(
        guest_recordings=[
            GuestRecordings(door=door.expanduser(), sofa=sofa.expanduser())
            for door, sofa in parser.parse_args().guest
        ],
        voice=SpokenVoice(),
        host=ScriptedHost(),
    )
    demonstration.run()
    print(demonstration.report.to_text(), flush=True)
