"""
The HSR receives the guests at the door of the kitchen lab, learns their names and
favourite drinks from a script, guides them to the free seats of the sofa and introduces
them to each other, in MuJoCo, speaking with Piper and showing its camera view.

Run it from this folder, naming the seat places a person sits on from the start::

    python guide_guests_in_mujoco.py RIGHT
"""

from __future__ import annotations

from coraplex.cameras.view import SimulatedCameraView
from coraplex.guest_guiding.demonstration import GuestGuidingDemonstration
from coraplex.guest_guiding.introductions import ScriptedHost
from coraplex.guest_guiding.sofa import DoorToSofaDemonstration
from coraplex.voices.spoken import SpokenVoice

# %% running it

if __name__ == "__main__":
    demonstration = GuestGuidingDemonstration(
        voice=SpokenVoice(),
        host=ScriptedHost(),
        simulated_perception=SimulatedCameraView(),
        occupied_seats=DoorToSofaDemonstration.occupied_seats_from_command_line(),
    )
    demonstration.run()
    print(demonstration.report.to_text(), flush=True)
