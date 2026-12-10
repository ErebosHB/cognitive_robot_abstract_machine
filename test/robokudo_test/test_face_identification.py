"""
Tests for remembering faces under the names persons introduce themselves with, for
identifying the faces in view and for answering face queries.
"""

from __future__ import annotations

# %% imports

import numpy as np
import pytest
from py_trees.blackboard import Blackboard
from robokudo_msgs.action import Query
from robokudo_msgs.msg import ObjectDesignator

from robokudo.annotators.exceptions import InvalidPersonName, KnownFacesMissing
from robokudo.annotators.face_identification import (
    FaceAnnotator,
    FaceIdentificationAnnotator,
    FaceInView,
    FaceLearningAnnotator,
    FaceQueryAnswerAnnotator,
    FaceQueryTerm,
    KnownFaces,
)
from robokudo.annotators.gpsr.face_detector import FaceDetector
from robokudo.behaviours.action_server_checks import ActionServerCheck
from robokudo.descriptors.analysis_engines.face_tracking import (
    AnalysisEngine as FaceTrackingEngine,
)
from robokudo.identifier import BBIdentifier
from robokudo.types.annotation import Encoding
from robokudo.types.cv import Point2D, Rect
from robokudo.types.scene import HumanHypothesis
from typing_extensions import TYPE_CHECKING

from .test_gpsr._gpsr_scene import GpsrScene

if TYPE_CHECKING:
    from pathlib import Path

    from rclpy.node import Node
    from robokudo.annotators.outputs import AnnotatorOutputPerPipelineMap

# %% fixtures


@pytest.fixture(autouse=True)
def visualization_output(
    annotator_output_buffer: AnnotatorOutputPerPipelineMap,
) -> AnnotatorOutputPerPipelineMap:
    """
    Give every annotator under test a buffer to write its visualization output to.
    """
    return annotator_output_buffer


@pytest.fixture
def scene() -> GpsrScene:
    """
    A camera at the world origin, asked an empty query.
    """
    return GpsrScene()


@pytest.fixture
def known_faces(tmp_path: Path) -> KnownFaces:
    """
    No remembered faces, stored in a temporary directory.
    """
    return KnownFaces(directory=tmp_path / "faces")


def encoding(direction: int) -> np.ndarray:
    """
    :param direction: Index of the axis the encoding points along.
    :return: A unit face encoding; two of different directions are different persons.
    """
    result = np.zeros(128)
    result[direction] = 1.0
    return result


def face_image() -> np.ndarray:
    """
    :return: A small gray image standing in for the image of a face.
    """
    return np.full((10, 8, 3), 127, dtype=np.uint8)


def add_face(
    scene: GpsrScene,
    face_encoding: np.ndarray,
    width: int = 50,
    position: list[float] | None = None,
) -> HumanHypothesis:
    """
    Add a person to the CAS of the scene with a face the face detector found.

    :param scene: The scene placed in a pipeline.
    :param face_encoding: The encoding the face detector computed.
    :param width: Width and height of the face in the color image, in pixels.
    :param position: Position of the face in the camera frame, if located.
    :return: The added person.
    """
    scene.hypothesis_region = Rect(pos=Point2D(x=10, y=10), width=width, height=width)
    return scene.add_human(
        Encoding(source=FaceDetector.__name__, encoding=[face_encoding]),
        position=position,
    )


def annotator_with(
    annotator_type: type[FaceAnnotator], known_faces: KnownFaces
) -> FaceAnnotator:
    """
    :param annotator_type: The annotator of faces to create.
    :param known_faces: The remembered faces it reads.
    :return: The annotator, reading the given remembered faces.
    """
    descriptor = FaceAnnotator.Descriptor()
    descriptor.parameters.known_faces = known_faces
    return annotator_type(descriptor=descriptor)


def query_naming(person_name: str) -> Query.Goal:
    """
    :param person_name: The name the query gives.
    :return: A face query naming the person to remember.
    """
    return Query.Goal(obj=ObjectDesignator(type=FaceQueryTerm.FACE, uid=person_name))


# %% remembered faces


def test_remembered_face_is_identified_as_its_person(known_faces: KnownFaces) -> None:
    """
    A remembered face is identified as its person.
    """
    known_faces.remember(name="alice", encoding=encoding(0), image=face_image())

    assert known_faces.identify(encoding=encoding(0)) == "alice"


def test_every_remembered_person_is_identified(known_faces: KnownFaces) -> None:
    """
    The second of two remembered persons is identified as themselves, not as the first.
    """
    known_faces.remember(name="alice", encoding=encoding(0), image=face_image())
    known_faces.remember(name="bob", encoding=encoding(1), image=face_image())

    assert [
        known_faces.identify(encoding=encoding(0)),
        known_faces.identify(encoding=encoding(1)),
    ] == [
        "alice",
        "bob",
    ]


def test_face_beyond_the_maximum_distance_is_unknown(known_faces: KnownFaces) -> None:
    """
    A face beyond the maximum distance is identified as no one.
    """
    known_faces.remember(name="alice", encoding=encoding(0), image=face_image())

    assert known_faces.identify(encoding=encoding(1)) is None


def test_no_remembered_face_identifies_no_one(known_faces: KnownFaces) -> None:
    """
    Without remembered faces no face is identified.
    """
    assert known_faces.identify(encoding=encoding(0)) is None


def test_remembered_faces_are_loaded_again_from_their_directory(
    known_faces: KnownFaces,
) -> None:
    """
    A pipeline started again identifies the persons remembered before.
    """
    known_faces.remember(name="alice", encoding=encoding(0), image=face_image())
    known_faces.remember(name="alice", encoding=encoding(2), image=face_image())

    reloaded = KnownFaces(directory=known_faces.directory)

    assert [face.name for face in reloaded.faces] == ["alice", "alice"]
    assert reloaded.identify(encoding=encoding(2)) == "alice"


@pytest.mark.parametrize("person_name", ["", "..", "a/b"])
def test_name_that_is_no_directory_name_is_refused(
    known_faces: KnownFaces, person_name: str
) -> None:
    """
    A name that cannot name a directory is refused.
    """
    with pytest.raises(InvalidPersonName):
        known_faces.remember(name=person_name, encoding=encoding(0), image=face_image())


# %% learning faces


def test_largest_face_is_remembered_under_the_queried_name(
    known_faces: KnownFaces,
) -> None:
    """
    Of several faces in view, the person introducing themselves is the closest one.
    """
    scene = GpsrScene(query=query_naming("alice"))
    learning = annotator_with(FaceLearningAnnotator, known_faces)
    scene.place_in_pipeline(learning)
    add_face(scene, encoding(0), width=20)
    largest = add_face(scene, encoding(1), width=60)

    learning.update()

    assert known_faces.identify(encoding=encoding(1)) == "alice"
    assert known_faces.identify(encoding=encoding(0)) is None
    assert FaceInView.all_in(cas=scene.cas)[1].name == "alice"
    assert FaceInView.all_in(cas=scene.cas)[1].person is largest


def test_query_without_name_remembers_nothing(
    scene: GpsrScene, known_faces: KnownFaces
) -> None:
    """
    A query without a name remembers no face.
    """
    learning = annotator_with(FaceLearningAnnotator, known_faces)
    scene.place_in_pipeline(learning)
    add_face(scene, encoding(0))

    learning.update()

    assert known_faces.faces == []


def test_annotator_without_remembered_faces_refuses_to_run(scene: GpsrScene) -> None:
    """
    An annotator without known faces raises instead of running.
    """
    learning = FaceLearningAnnotator(descriptor=FaceAnnotator.Descriptor())
    scene.query = query_naming("alice")
    scene.place_in_pipeline(learning)
    add_face(scene, encoding(0))

    with pytest.raises(KnownFacesMissing):
        learning.update()


# %% identifying faces


def test_faces_in_view_are_identified_as_remembered_persons(
    scene: GpsrScene, known_faces: KnownFaces
) -> None:
    """
    Faces in view are identified as the persons remembered for them.
    """
    known_faces.remember(name="alice", encoding=encoding(0), image=face_image())
    identification = annotator_with(FaceIdentificationAnnotator, known_faces)
    scene.place_in_pipeline(identification)
    add_face(scene, encoding(0))
    add_face(scene, encoding(1))

    identification.update()

    assert [face.name for face in FaceInView.all_in(cas=scene.cas)] == ["alice", None]


# %% answering


def test_located_faces_are_answered_with_name_and_world_position(
    scene: GpsrScene,
) -> None:
    """
    Every located face is answered, a known one with its name and an unknown one
    without; a face that could not be located is left out.
    """
    answering = FaceQueryAnswerAnnotator()
    scene.place_in_pipeline(answering)
    add_face(scene, encoding(0), position=[0.1, 0.2, 1.5])
    FaceInView.all_in(cas=scene.cas)[0].identify_as(name="alice", source="test")
    add_face(scene, encoding(1), position=[-0.3, 0.0, 2.0])
    add_face(scene, encoding(2))

    answering.update()

    result = Blackboard().get(BBIdentifier.QUERY_ANSWER)
    assert [(face.uid, face.type) for face in result.res] == [
        ("alice", FaceQueryTerm.FACE),
        ("", FaceQueryTerm.FACE),
    ]
    position = result.res[0].pose[0].pose.position
    assert [position.x, position.y, position.z] == pytest.approx([0.1, 0.2, 1.5])
    assert result.res[0].pose[0].header.frame_id == scene.world_body.name.name


# %% pipeline


def test_pipeline_learns_before_identifying_and_answers_last(
    node: Node, tmp_path: Path
) -> None:
    """
    A face remembered for the current query is identified by its name in the same
    answer, so learning runs before identification, and both read the same faces.
    """
    pipeline = FaceTrackingEngine(face_directory=tmp_path).implementation()

    behaviours = list(pipeline.children)
    behaviour_types = [type(behaviour) for behaviour in behaviours]
    learning = behaviours[behaviour_types.index(FaceLearningAnnotator)]
    identification = behaviours[behaviour_types.index(FaceIdentificationAnnotator)]
    assert behaviour_types.index(FaceDetector) < behaviour_types.index(
        FaceLearningAnnotator
    )
    assert behaviour_types.index(FaceLearningAnnotator) < behaviour_types.index(
        FaceIdentificationAnnotator
    )
    assert behaviour_types[-2:] == [FaceQueryAnswerAnnotator, ActionServerCheck]
    assert learning.known_faces is identification.known_faces
    assert learning.known_faces.directory == tmp_path
