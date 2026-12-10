"""
Analysis engine answering both queries of the HSR guiding guests to the sofa: for the
faces in view, as :mod:`~robokudo.descriptors.analysis_engines.face_tracking` does, and
for the seat places of the shared world and whether a sitting human occupies them, as
:mod:`~robokudo.descriptors.analysis_engines.seat_place_occupancy` does.

On every query, the pipeline reads one camera image and answers what the query's type
asks for, so the two need no pipelines of their own on the one query action.
"""

# %% imports

from __future__ import annotations

from enum import StrEnum
from pathlib import Path

from krrood.patterns.called_positionally import called_positionally
from py_trees.composites import Sequence
from typing_extensions import TYPE_CHECKING

from robokudo.analysis_engine import AnalysisEngineInterface
from robokudo.annotators.collection_reader import CollectionReaderAnnotator
from robokudo.annotators.image_preprocessor import ImagePreprocessorAnnotator
from robokudo.annotators.query import QueryAnnotator
from robokudo.behaviours.action_server_checks import ActionServerCheck
from robokudo.descriptors.analysis_engines import face_tracking, seat_place_occupancy
from robokudo.descriptors.camera_configs.config_hsr_ros2 import HsrRos2CameraConfig
from robokudo.descriptors.factories.cr_descriptor_factory import (
    CollectionReaderDescriptorFactory,
)
from robokudo.idioms import pipeline_init
from robokudo.pipeline import Pipeline
from robokudo.tree_components.query_based_task_scheduler import QueryBasedScheduler

if TYPE_CHECKING:
    from robokudo_msgs.action import Query

# %% routes


class GuestGuidingRoute(StrEnum):
    """
    The query types the pipeline answers, each naming the part of it that answers them.
    """

    FACE = "face"
    """
    A query for the faces in view.
    """

    SEAT = "seat"
    """
    A query for the seats in view and whether they are occupied.
    """


# %% analysis engine


class AnalysisEngine(AnalysisEngineInterface):
    """
    Analysis engine answering queries for the faces in view of the HSR head camera, and
    for the seat places of the world in view and whether a human sits on them.
    """

    def __init__(self, face_directory: Path | None = None) -> None:
        """
        :param face_directory: Directory the remembered faces are stored in, as for
            :class:`~robokudo.descriptors.analysis_engines.face_tracking.AnalysisEngine`.
        """
        self.face_tracking: face_tracking.AnalysisEngine = face_tracking.AnalysisEngine(
            face_directory=face_directory
        )
        """
        The engine whose behaviours answer the queries for faces.
        """
        self.seat_place_occupancy: seat_place_occupancy.AnalysisEngine = (
            seat_place_occupancy.AnalysisEngine()
        )
        """
        The engine whose behaviours answer the queries for seats.
        """

    def name(self) -> str:
        """
        :return: The name identifier of this analysis engine
        """
        return "guest_guiding"

    def implementation(self) -> Pipeline:
        """
        Create a pipeline that waits for a query, reads one camera image and answers
        with the faces or the seats in it, as the type of the query asks.

        :return: The configured pipeline
        """
        hsr_config = CollectionReaderDescriptorFactory.create_descriptor(
            HsrRos2CameraConfig.registry_name
        )
        faces = Sequence("Faces", memory=True)
        faces.add_children(self.face_tracking.face_behaviours())
        seats = Sequence("Seats", memory=True)
        seats.add_children(self.seat_place_occupancy.seat_behaviours())
        task_scheduling = Sequence("Task Scheduling", memory=True)
        task_scheduling.add_child(
            QueryBasedScheduler(
                tasks={GuestGuidingRoute.FACE: faces, GuestGuidingRoute.SEAT: seats},
                filter_fn=self.select_route,
            )
        )

        seq = Pipeline("GuestGuidingPipeline")
        seq.add_children(
            [
                pipeline_init(),
                QueryAnnotator(),
                CollectionReaderAnnotator(descriptor=hsr_config),
                ImagePreprocessorAnnotator("ImagePreprocessor"),
                task_scheduling,
                ActionServerCheck(),
            ]
        )
        return seq

    @staticmethod
    @called_positionally
    def select_route(query: Query.Goal) -> str | None:
        """
        :param query: The query to answer.
        :return: The route answering the query's type, or None for a type the pipeline
            does not answer.
        """
        routes = {route.value: route for route in GuestGuidingRoute}
        return routes.get(query.obj.type)
