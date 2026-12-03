"""
The door to sofa demo carried out against MuJoCo physics, in a MuJoCo viewer.

Run it from this folder, naming the seat places a person sits on::

    python find_free_seats_in_mujoco.py RIGHT
"""

from __future__ import annotations

from coraplex.plans.executors import ForwardDrivingPlanExecutor
from coraplex.sofa_demonstrations import DoorToSofaDemonstration
from free_seats_demonstration import main

# %% running it

if __name__ == "__main__":
    main(
        DoorToSofaDemonstration(
            executor_type=ForwardDrivingPlanExecutor,
            occupied_seats=DoorToSofaDemonstration.occupied_seats_from_command_line(),
        )
    )
