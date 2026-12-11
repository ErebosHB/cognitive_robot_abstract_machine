"""
Tests for the joints the HSR's neck moves its head with.
"""

from __future__ import annotations

from semantic_digital_twin.robots.hsrb import HSRB, HSRBJoint

# %% the joints of the neck


def test_the_neck_holds_the_pan_and_the_tilt_joint_of_the_head(hsr_world_copy):
    """
    The neck turns the head with both of its joints, as the necks of the other robots
    do, so moving every joint of the neck moves the whole head.
    """
    [robot] = hsr_world_copy.get_semantic_annotations_by_type(HSRB)

    assert [
        connection.name.name for connection in robot.get_torso().neck.active_connections
    ] == [
        HSRBJoint.HEAD_PAN,
        HSRBJoint.HEAD_TILT,
    ]
