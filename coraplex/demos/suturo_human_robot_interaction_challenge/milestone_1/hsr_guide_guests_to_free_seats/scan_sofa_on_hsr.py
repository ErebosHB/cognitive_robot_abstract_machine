"""
The real HSR scans the sofa from where it stands, as the guest guiding demo does in
front of the sofa, and says which seat places are free. Start AMCL, Giskard and
RoboKudo's ``guest_guiding`` pipeline as the README describes, put the robot about
1.5 m in front of the sofa, facing it, then run it from this folder::

    source ~/ros_clean_env.sh
    python scan_sofa_on_hsr.py
"""

from __future__ import annotations

from coraplex.guest_guiding.steps import SofaScanningStep
from coraplex.plans.executors import RealRobotPlanExecutor
from coraplex.voices.spoken import SpokenVoice

# %% running it

if __name__ == "__main__":
    step = SofaScanningStep(
        executor_type=RealRobotPlanExecutor,
        map_T_scene=SofaScanningStep.laser_map_T_scene,
        voice=SpokenVoice(),
    )
    step.run()
    print(step.report.to_text(), flush=True)
