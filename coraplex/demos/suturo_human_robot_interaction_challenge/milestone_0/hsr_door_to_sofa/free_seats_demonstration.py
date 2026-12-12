"""
The HSR starts at the door of the kitchen lab, drives to the sofa, looks at each of its
seat places and reports which are free; see the README for how to run it.

.. warning:: The real robot needs a perception pipeline answering
    :data:`~coraplex.perception.ROBOKUDO_QUERY_ACTION_NAME`::

        python3 -m robokudo.scripts.main _ae seat_place_occupancy
"""

from __future__ import annotations

from dataclasses import dataclass

from coraplex.sofa_demonstrations import DoorToSofaDemonstration, FreeSeatSentence
from krrood_spatial_math.spatial_types import Pose
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat
from semantic_digital_twin.world import World

# %% seeing the sofa in one look


@dataclass(kw_only=True)
class OneLookDoorToSofaDemonstration(DoorToSofaDemonstration):
    """
    The HSR drives from the door of the kitchen lab to the sofa and sees all of its seat
    places in one look, as the recordings of the sofa do.
    """

    scanning_distance: float = DoorToSofaDemonstration.recorded_scanning_distance
    """
    How far in front of the front edge of the sofa the robot's base stands to look at
    it, in meters: as far as in the recordings of the sofa.
    """

    scanning_torso_state: TorsoState = TorsoState.LOW
    """
    The torso height the robot looks at the sofa from.
    """

    def look_targets(self, *, world: World) -> list[Pose]:
        """
        Differs from :meth:`DoorToSofaDemonstration.look_targets` in looking once, at
        the middle of the seat places.
        """
        return [self.seat_middle_look_target(world=world)]


# %% running it


def main(demonstration: DoorToSofaDemonstration) -> World:
    """
    Run the demonstration and print which seat places of the sofa are free.

    :param demonstration: The demonstration to run.
    :return: The world after the run, holding a person on every seat place one was seen
        on.
    """
    world = demonstration.run()
    print(FreeSeatSentence.describe(free_seats=SofaSeat.free_in(world)), flush=True)
    return world
