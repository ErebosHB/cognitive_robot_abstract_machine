"""
The HSR drives from the door of the kitchen lab to the sofa and keeps looking at the
sofa on the way, in a MuJoCo viewer.

Run it from this folder::

    python look_at_sofa_while_driving_in_mujoco.py
"""

from __future__ import annotations

from dataclasses import dataclass

from coraplex.plans.executors import ForwardDrivingPlanExecutor, PlanExecutor
from coraplex.sofa_demonstrations import SofaDemonstration
from cramph.context import StatechartContext
from cramph.statechart import Statechart

# %% the demonstration


@dataclass(kw_only=True)
class LookAtSofaWhileDrivingDemonstration(SofaDemonstration):
    """
    The HSR drives from the door of the kitchen lab to the sofa while its head camera
    keeps looking at the sofa.
    """

    executor_type: type[PlanExecutor] = ForwardDrivingPlanExecutor
    """
    The executor running the plan, by default in MuJoCo.
    """

    ros_node_name: str = "hsr_look_at_sofa_while_driving_demo"
    """
    The name of the ROS node the demonstration runs as.
    """

    def build_statechart(self, *, context: StatechartContext) -> Statechart:
        """
        Do :meth:`departure_nodes`, look at the sofa, and drive to :meth:`scanning_pose`
        while looking at it.
        """
        return self.build_sequence(
            context=context,
            nodes=[
                *self.departure_nodes(context=context),
                *self.drive_while_looking_at(
                    goal=self.scanning_pose(world=context.world),
                    look_target=self.sofa_look_target(world=context.world),
                ),
            ],
        )


# %% running it

if __name__ == "__main__":
    LookAtSofaWhileDrivingDemonstration().run()
