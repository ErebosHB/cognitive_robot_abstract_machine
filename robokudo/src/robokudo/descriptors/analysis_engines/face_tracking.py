"""
Analysis engine answering queries for the faces in view of the HSR head camera.

On every query, the pipeline reads one camera image, detects and locates the faces,
remembers the largest one under the name the query gives, if any, identifies the others
as the persons remembered before and answers with every located face.
"""

# %% imports

from __future__ import annotations

from pathlib import Path

from robokudo.analysis_engine import AnalysisEngineInterface
from robokudo.annotators.cluster_position import ClusterPositionAnnotator
from robokudo.annotators.collection_reader import CollectionReaderAnnotator
from robokudo.annotators.face_identification import (
    FaceAnnotator,
    FaceIdentificationAnnotator,
    FaceLearningAnnotator,
    FaceQueryAnswerAnnotator,
    KnownFaces,
)
from robokudo.annotators.gpsr.face_detector import FaceDetector
from robokudo.annotators.image_preprocessor import ImagePreprocessorAnnotator
from robokudo.annotators.query import QueryAnnotator
from robokudo.behaviours.action_server_checks import ActionServerCheck
from robokudo.descriptors.camera_configs.config_hsr_ros2 import HsrRos2CameraConfig
from robokudo.descriptors.factories.cr_descriptor_factory import (
    CollectionReaderDescriptorFactory,
)
from robokudo.idioms import pipeline_init
from robokudo.pipeline import Pipeline

# %% analysis engine


class AnalysisEngine(AnalysisEngineInterface):
    """
    Analysis engine answering queries for the faces in view of the HSR head camera and
    the names of the persons they belong to.
    """

    def __init__(self, face_directory: Path | None = None) -> None:
        """
        :param face_directory: Directory the remembered faces are stored in,
            ``~/.local/share/robokudo/known_faces`` if None.
        """
        self.face_directory: Path = face_directory or (
            Path.home() / ".local" / "share" / "robokudo" / "known_faces"
        )
        """
        Directory the remembered faces are stored in, one subdirectory per person.
        """

    def name(self) -> str:
        """
        :return: The name identifier of this analysis engine
        """
        return "face_tracking"

    def implementation(self) -> Pipeline:
        """
        Create a pipeline that waits for a query, reads one camera image, detects and
        locates the faces, remembers and identifies them and answers with the faces.

        :return: The configured pipeline
        """
        hsr_config = CollectionReaderDescriptorFactory.create_descriptor(
            HsrRos2CameraConfig.registry_name
        )
        face_descriptor = FaceAnnotator.Descriptor()
        face_descriptor.parameters.known_faces = KnownFaces(
            directory=self.face_directory
        )

        seq = Pipeline("FaceTrackingPipeline")
        seq.add_children(
            [
                pipeline_init(),
                QueryAnnotator(),
                CollectionReaderAnnotator(descriptor=hsr_config),
                ImagePreprocessorAnnotator("ImagePreprocessor"),
                FaceDetector(),
                ClusterPositionAnnotator(),
                FaceLearningAnnotator(descriptor=face_descriptor),
                FaceIdentificationAnnotator(descriptor=face_descriptor),
                FaceQueryAnswerAnnotator(),
                ActionServerCheck(),
            ]
        )
        return seq
