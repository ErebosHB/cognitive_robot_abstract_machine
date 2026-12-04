"""
The HSR guides the guests arriving at the door of the kitchen lab to the free seats of
the sofa until it is full, in MuJoCo, speaking through the computer's speakers.

Run it from this folder, naming the seat places a person sits on from the start::

    python guide_guests_in_mujoco.py RIGHT
"""

from __future__ import annotations

from coraplex.guest_guiding import GuestGuidingDemonstration
from coraplex.sofa_demonstrations import DoorToSofaDemonstration
from coraplex.voice import SpeechDispatcherVoice

# %% running it

if __name__ == "__main__":
    demonstration = GuestGuidingDemonstration(
        voice=SpeechDispatcherVoice(),
        occupied_seats=DoorToSofaDemonstration.occupied_seats_from_command_line(),
    )
    demonstration.run()
    print(demonstration.report.to_text(), flush=True)
