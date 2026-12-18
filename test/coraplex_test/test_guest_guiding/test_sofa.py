"""
Tests for the demonstrations that drive the HSR to the sofa.
"""

from __future__ import annotations

from dataclasses import dataclass

import pytest

from coraplex.guest_guiding import sofa as sofa_demonstrations
from coraplex.robot_plans.actions.core.navigation import (
    PathPlanningNavigateAction,
)
from coraplex.robot_plans.actions.core.robot_body import (
    CenterHeadAction,
    MoveTorsoAction,
    ParkArmsAction,
)
from coraplex.guest_guiding.sofa import SofaDemonstration, SofaScanningDemonstration
from cramph.composites import Sequence
from cramph.context import StatechartContext
from cramph.node import StatechartNode
from krrood_spatial_math.spatial_types import Pose
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.robots.hsrb import HSRB, HSRBJoint
from semantic_digital_twin.semantic_annotations.semantic_annotations import Sofa

from ...plan_running import robot_extensions, simulated_executor, statechart_of
from .sofa_run_recording import RunRecording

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
        [
            ParkArmsAction,
            MoveTorsoAction,
            CenterHeadAction,
            PathPlanningNavigateAction,
            MoveTorsoAction,
        ]
    ]


def test_the_departure_puts_the_head_straight_ahead_with_the_torso_low():
    """
    However the head and the torso were left, such as looking up at a guest, the robot
    leaves with its arm parked, its torso low and its head looking straight ahead.
    """
    demonstration = RecordingScanningDemonstration()
    world = demonstration.build_simulated_world()
    [robot] = world.get_semantic_annotations_by_type(HSRB)
    world.get_connection_by_name(HSRBJoint.HEAD_PAN).position = 0.8
    world.get_connection_by_name(HSRBJoint.HEAD_TILT).position = 0.4
    world.get_connection_by_name(HSRBJoint.ARM_LIFT).position = 0.5
    executor = simulated_executor(robot_extensions(robot))
    departure = Sequence(nodes=demonstration.departure_nodes(context=executor.context))

    executor.compile(statechart=statechart_of(executor, departure))
    executor.execute()

    lowest_torso = robot.get_torso().get_joint_state_by_type(TorsoState.LOW)
    assert [
        world.get_connection_by_name(HSRBJoint.HEAD_PAN).position,
        world.get_connection_by_name(HSRBJoint.HEAD_TILT).position,
    ] == pytest.approx([0.0, 0.0], abs=0.05)
    assert [connection.position for connection in lowest_torso.connections] == (
        pytest.approx(lowest_torso.target_values, abs=0.02)
    )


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
