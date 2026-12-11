"""
The real HSR looks at the guest waiting outside the door, remembers their face and
follows it, as the guest guiding demo does while talking to the guest. Start AMCL,
Giskard and RoboKudo's ``guest_guiding`` pipeline as the README describes, put the robot
at the door with a person outside, then run it from this folder::

    source ~/ros_clean_env.sh
    python follow_guest_face_on_hsr.py
"""

from __future__ import annotations

from datetime import timedelta

from coraplex.guest_guiding_steps import FaceFollowingStep
from coraplex.plans.executors import RealRobotPlanExecutor

# %% running it

if __name__ == "__main__":
    FaceFollowingStep(
        executor_type=RealRobotPlanExecutor,
        map_T_scene=FaceFollowingStep.laser_map_T_scene,
        following_duration=timedelta(minutes=5),
        guest_following_duration=timedelta(minutes=5),
    ).run()
