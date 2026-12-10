"""
Tests for waiting on the query action server before a pipeline iteration starts.
"""

from __future__ import annotations

# %% imports

import pytest
from py_trees.blackboard import Blackboard
from py_trees.common import Status
from robokudo_msgs.action import Query
from robokudo_msgs.msg import ObjectDesignator
from typing_extensions import TYPE_CHECKING

from robokudo.annotators.query import QueryActionServer
from robokudo.behaviours.action_server_checks import (
    ActionServerCheck,
    ActionServerPresentAndDone,
)
from robokudo.identifier import BBIdentifier

if TYPE_CHECKING:
    from collections.abc import Iterator

    from rclpy.node import Node

# %% fixtures


@pytest.fixture
def query_server(node: Node) -> Iterator[QueryActionServer]:
    """
    A query action server a pipeline answers through, registered on the blackboard.
    """
    server = QueryActionServer(name="action_server_checks_test")
    blackboard = Blackboard()
    blackboard.set(BBIdentifier.QUERY_SERVER, server)
    blackboard.set(BBIdentifier.QUERY_SERVER_IN_PIPELINE, True)
    yield server
    blackboard.unset(BBIdentifier.QUERY_SERVER)
    blackboard.unset(BBIdentifier.QUERY_SERVER_IN_PIPELINE)
    server.destroy()


@pytest.fixture
def goal() -> Query.Goal:
    """
    A query a client sent.
    """
    return Query.Goal(obj=ObjectDesignator(type="face"))


# %% waiting for the query server


def test_next_iteration_starts_when_no_query_is_open(
    query_server: QueryActionServer,
) -> None:
    """
    Without an open query the next iteration may start.
    """
    assert ActionServerPresentAndDone().update() == Status.SUCCESS


def test_next_iteration_waits_for_the_answer_of_the_query_in_progress(
    query_server: QueryActionServer, goal: Query.Goal
) -> None:
    """
    The next iteration waits for the query the pipeline processes.
    """
    query_server.query = goal
    query_server.new_query = goal
    query_server.start_processing()

    assert ActionServerPresentAndDone().update() == Status.RUNNING


def test_query_arriving_before_the_next_iteration_starts_it(
    query_server: QueryActionServer, goal: Query.Goal
) -> None:
    """
    A query sent right after the previous answer is picked up by the next iteration
    instead of being waited for, which would never end.
    """
    query_server.query = goal
    query_server.new_query = goal

    assert ActionServerPresentAndDone().update() == Status.SUCCESS


# %% waiting for the answer to be sent


def test_iteration_ends_once_its_query_is_answered(
    query_server: QueryActionServer,
) -> None:
    """
    An iteration ends once its query is answered.
    """
    assert ActionServerCheck().update() == Status.SUCCESS


def test_iteration_waits_until_its_query_is_answered(
    query_server: QueryActionServer, goal: Query.Goal
) -> None:
    """
    An iteration waits while its query is processed.
    """
    query_server.query = goal
    query_server.new_query = goal
    query_server.start_processing()

    assert ActionServerCheck().update() == Status.RUNNING


def test_query_arriving_right_after_the_answer_ends_the_iteration(
    query_server: QueryActionServer, goal: Query.Goal
) -> None:
    """
    A query sent right after the previous answer is left to the next iteration instead
    of being waited for, which would never end.
    """
    query_server.query = goal
    query_server.new_query = goal

    assert ActionServerCheck().update() == Status.SUCCESS
