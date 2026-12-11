"""
The door to sofa demo carried out by the real HSR, which Pumas drives to the sofa.

Start AMCL and Pumas on the map ``apartment_master1``, Giskard and RoboKudo, put the
robot at the door, then run it from this folder::

    source ~/ros_clean_env.sh
    python find_free_seats_on_hsr.py
"""

from __future__ import annotations

from coraplex.pumas_navigation import PumasPlanExecutor
from free_seats_demonstration import OneLookDoorToSofaDemonstration, main

# %% running it

if __name__ == "__main__":
    main(
        OneLookDoorToSofaDemonstration(
            executor_type=PumasPlanExecutor,
            map_T_scene=OneLookDoorToSofaDemonstration.laser_map_T_scene,
        )
    )
