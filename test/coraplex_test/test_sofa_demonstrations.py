"""
Tests for the demonstrations that drive the HSR to the sofa.
"""

from __future__ import annotations

from dataclasses import dataclass

import pytest

from coraplex import sofa_demonstrations
from coraplex.robot_plans.actions.core.navigation import (
    PathPlanningNavigateAction,
)
from coraplex.robot_plans.actions.core.robot_body import MoveTorsoAction, ParkArmsAction
from coraplex.sofa_demonstrations import SofaDemonstration, SofaScanningDemonstration
from cramph.context import StatechartContext
from cramph.node import StatechartNode
from krrood_spatial_math.spatial_types import Pose
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.robots.hsrb import HSRB
from semantic_digital_twin.semantic_annotations.semantic_annotations import Sofa

from .sofa_run_recording import DrivenBy, RunRecording

pytestmark = pytest.mark.skipif(
    not HSRB.is_description_installed(),
    reason="The description of the HSR is not installed",
)

# %% a demonstration that records what it would run


@dataclass(kw_only=True)
class RecordingScanningDemonstration(RunRecording, SofaScanningDemonstration):
    """
    Records the kinds of nodes of every run instead of running them.
    """

    def scanning_nodes(self, *, context: StatechartContext) -> list[StatechartNode]:
        return [MoveTorsoAction(torso_state=TorsoState.LOW)]


# %% who drives


def test_plan_drives_to_the_sofa():
    """
    Without Pumas, the plan is one run whose path planning drives to the sofa.
    """
    demonstration = RecordingScanningDemonstration()

    demonstration.perform_plan(world=demonstration.build_simulated_world())

    assert demonstration.performed == [
        [ParkArmsAction, PathPlanningNavigateAction, MoveTorsoAction]
    ]


def test_pumas_drives_between_two_runs(monkeypatch):
    """
    With Pumas, the plan is two runs with Pumas driving to the sofa between them.
    """
    demonstration = RecordingScanningDemonstration(drives_with_pumas=True)

    @dataclass(kw_only=True)
    class RecordingNavigation:
        """
        Records that it drives.
        """

        node: object
        """
        The node the navigation would publish through.
        """

        robot: HSRB
        """
        The robot that would be driven.
        """

        def drive_to(self, *, goal: Pose) -> None:
            """
            Record the drive.

            :param goal: Where it would drive to.
            """
            demonstration.performed.append(DrivenBy.PUMAS)

    monkeypatch.setattr(sofa_demonstrations, "PumasNavigation", RecordingNavigation)

    demonstration.perform_plan(world=demonstration.build_simulated_world())

    assert demonstration.performed == [
        [ParkArmsAction],
        DrivenBy.PUMAS,
        [MoveTorsoAction],
    ]


# %% where the robot looks


def test_the_sofa_is_looked_at_in_world_coordinates():
    """
    The look target on the sofa is its origin, given in the frame of the world's root,
    so a plan shows where it is.
    """
    world = RecordingScanningDemonstration().build_simulated_world()
    [sofa] = world.get_semantic_annotations_by_type(Sofa)

    look_target = SofaDemonstration.sofa_look_target(world=world)

    assert look_target.reference_frame == world.root
    assert look_target.position.to_np() == pytest.approx(
        sofa.root.global_transform.position.to_np()
    )
