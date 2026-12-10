"""
Tests for the pipeline answering the faces and seat queries of the HSR guiding guests.
"""

# %% imports

from __future__ import annotations

from pathlib import Path

import pytest
from py_trees.composites import Sequence
from robokudo_msgs.action import Query
from typing_extensions import TYPE_CHECKING

from robokudo.annotators.collection_reader import CollectionReaderAnnotator
from robokudo.annotators.face_identification import FaceQueryAnswerAnnotator
from robokudo.annotators.query import QueryAnnotator
from robokudo.annotators.seat_occupancy import SeatQueryAnswerAnnotator
from robokudo.annotators.yolo_annotator import YoloAnnotator
from robokudo.behaviours.action_server_checks import ActionServerCheck
from robokudo.descriptors.analysis_engines.guest_guiding import (
    AnalysisEngine,
    GuestGuidingRoute,
)
from robokudo.tree_components.query_based_task_scheduler import QueryBasedScheduler

if TYPE_CHECKING:
    from rclpy.node import Node

# %% helpers


def query_for(*, query_type: str) -> Query.Goal:
    """
    :param query_type: The type of the object the query asks for.
    :return: A query asking for objects of that type.
    """
    query = Query.Goal()
    query.obj.type = query_type
    return query


def scheduler_of(*, face_directory: Path) -> QueryBasedScheduler:
    """
    :param face_directory: Directory the remembered faces are stored in.
    :return: The scheduler of the pipeline, choosing what answers a query.
    """
    pipeline = AnalysisEngine(face_directory=face_directory).implementation()
    [scheduler] = [
        behaviour
        for behaviour in pipeline.iterate()
        if isinstance(behaviour, QueryBasedScheduler)
    ]
    return scheduler


# %% routing


@pytest.mark.parametrize(
    ("query_type", "route"),
    [("face", GuestGuidingRoute.FACE), ("seat", GuestGuidingRoute.SEAT)],
)
def test_the_query_type_chooses_what_answers_it(
    query_type: str, route: GuestGuidingRoute
) -> None:
    """
    A query for faces is answered by the face route, one for seats by the seat route.
    """
    assert AnalysisEngine.select_route(query_for(query_type=query_type)) is route


def test_a_query_for_anything_else_is_not_answered() -> None:
    """
    A query of a type the pipeline does not answer gets no route.
    """
    assert AnalysisEngine.select_route(query_for(query_type="cup")) is None


# %% the pipeline


def test_one_camera_image_is_read_per_query_before_either_route(
    node: Node, tmp_path: Path
) -> None:
    """
    The pipeline waits for a query and reads a camera image before it chooses the route,
    and answers only after it.
    """
    pipeline = AnalysisEngine(face_directory=tmp_path).implementation()

    behaviour_types = [type(behaviour) for behaviour in pipeline.children]
    assert behaviour_types[1:3] == [QueryAnnotator, CollectionReaderAnnotator]
    assert behaviour_types[-2:] == [Sequence, ActionServerCheck]
    assert isinstance(pipeline.children[-2].children[0], QueryBasedScheduler)


def test_the_face_route_answers_with_the_faces(node: Node, tmp_path: Path) -> None:
    """
    The face route ends by answering the query with the faces.
    """
    face_route = scheduler_of(face_directory=tmp_path).tasks[GuestGuidingRoute.FACE]

    assert isinstance(face_route.children[-1], FaceQueryAnswerAnnotator)


def test_the_seat_route_answers_with_the_seat_places_alone(
    node: Node, tmp_path: Path
) -> None:
    """
    The seat route ends by answering the query with the seats, and detects no chairs.
    """
    seat_route = scheduler_of(face_directory=tmp_path).tasks[GuestGuidingRoute.SEAT]

    assert isinstance(seat_route.children[-1], SeatQueryAnswerAnnotator)
    assert not any(
        isinstance(behaviour, YoloAnnotator) for behaviour in seat_route.children
    )
