"""
The real HSR drives from the door of the kitchen lab to the sofa with Pumas, keeping its
RGB-D head camera, which RoboKudo sees with, on the sofa. Start AMCL, Pumas and Giskard
as the README of the guest guiding demo describes, put the robot at the door, then run
it from this folder::

    source ~/ros_clean_env.sh
    python look_at_sofa_while_driving_on_hsr.py
"""

from __future__ import annotations

from coraplex.pumas_navigation import PumasPlanExecutor
from look_at_sofa_while_driving_in_mujoco import LookAtSofaWhileDrivingDemonstration
from semantic_digital_twin.robots.hsrb import HSRBHeadRGBDCamera

# %% running it

if __name__ == "__main__":
    LookAtSofaWhileDrivingDemonstration(
        executor_type=PumasPlanExecutor,
        map_T_scene=LookAtSofaWhileDrivingDemonstration.laser_map_T_scene,
        looking_camera_type=HSRBHeadRGBDCamera,
    ).run()
