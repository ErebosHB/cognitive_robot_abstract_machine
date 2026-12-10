"""
Identification of faces by the names the persons introduced themselves with.

A query naming a person in :attr:`ObjectDesignator.uid` stores the face in view under that
name; every query is answered with the faces in view, each with the name it was
identified as and its position in the world frame.
"""

# %% imports

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, StrEnum
from pathlib import Path

import numpy as np
from PIL import Image
from py_trees.common import Status
from robokudo_msgs.action import Query
from robokudo_msgs.msg import ObjectDesignator
from typing_extensions import TYPE_CHECKING

from robokudo.annotators.core import BaseAnnotator
from robokudo.annotators.gpsr.face_detector import FaceDetector
from robokudo.cas import CAS, CASViews
from robokudo.annotators.exceptions import InvalidPersonName, KnownFacesMissing
from robokudo.types.annotation import Classification, Encoding, PositionAnnotation
from robokudo.types.human import FaceAnnotation
from robokudo.types.scene import HumanHypothesis
from robokudo.utils.annotation_conversion import Position2ODConverter
from robokudo.utils.query import QueryHandler
from robokudo.vis.box_marking import BoxMarking

if TYPE_CHECKING:
    import numpy.typing as npt

# %% vocabulary


class FaceQueryTerm(StrEnum):
    """
    The words a face query and its answer are written in.
    """

    FACE = "face"
    """
    What a face query asks for, the type of every answered face and the classification
    type of an identified face.
    """


class FaceFileSuffix(StrEnum):
    """
    The files a remembered face is stored in.
    """

    ENCODING = ".npy"
    """
    The encoding of the face, compared with the faces in view.
    """

    IMAGE = ".png"
    """
    The image of the face, kept to encode it again with another face model.
    """


class FaceMarking(Enum):
    """
    How a face is marked in the visualization image.
    """

    KNOWN = BoxMarking(label="", color=(0, 200, 0))
    """
    The face was identified as a person, whose name labels it.
    """

    UNKNOWN = BoxMarking(label="unknown", color=(0, 0, 255))
    """
    The face belongs to no remembered person.
    """


# %% remembered faces


@dataclass(kw_only=True)
class RememberedFace:
    """
    A face stored under the name of the person it belongs to.
    """

    name: str
    """
    The name the person introduced themselves with.
    """

    encoding: npt.NDArray[np.float64]
    """
    The encoding of the face.
    """


@dataclass(kw_only=True)
class KnownFaces:
    """
    The faces of the persons who introduced themselves, stored in a directory with one
    subdirectory per person.

    A person may be remembered with several faces, such as from different angles; a face
    in view is the person whose closest face is within :attr:`maximum_face_distance`.
    """

    directory: Path
    """
    The directory the faces are stored in, created if missing.
    """

    maximum_face_distance: float = 0.6
    """
    Euclidean distance between two face encodings up to which they are the same person.
    """

    faces: list[RememberedFace] = field(default_factory=list)
    """
    Every remembered face, loaded from :attr:`directory` and extended by :meth:`remember`.
    """

    def __post_init__(self) -> None:
        """
        Load every face remembered in :attr:`directory` before.
        """
        self.directory.mkdir(parents=True, exist_ok=True)
        self.faces = [
            RememberedFace(
                name=encoding_file.parent.name, encoding=np.load(encoding_file)
            )
            for encoding_file in sorted(
                self.directory.glob(f"*/*{FaceFileSuffix.ENCODING}")
            )
        ]

    def remember(
        self,
        *,
        name: str,
        encoding: npt.NDArray[np.float64],
        image: npt.NDArray[np.uint8],
    ) -> None:
        """
        Store a face under the name of its person, next to the faces stored before.

        :param name: The name the person introduced themselves with.
        :param encoding: The encoding of the face.
        :param image: The color image of the face.
        :raises InvalidPersonName: If the name is empty or not a single directory name.
        """
        if not name or Path(name).name != name or name in (".", ".."):
            raise InvalidPersonName(person_name=name)
        person_directory = self.directory / name
        person_directory.mkdir(exist_ok=True)
        index = len(list(person_directory.glob(f"*{FaceFileSuffix.ENCODING}")))
        np.save(person_directory / f"{index}{FaceFileSuffix.ENCODING}", encoding)
        Image.fromarray(image).save(person_directory / f"{index}{FaceFileSuffix.IMAGE}")
        self.faces.append(RememberedFace(name=name, encoding=encoding))

    def identify(self, *, encoding: npt.NDArray[np.float64]) -> str | None:
        """
        :param encoding: The encoding of a face in view.
        :return: The name of the person with the closest remembered face, None if no
            remembered face is within :attr:`maximum_face_distance`.
        """
        if not self.faces:
            return None
        distances = np.linalg.norm(
            np.stack([face.encoding for face in self.faces]) - encoding, axis=1
        )
        closest = int(np.argmin(distances))
        if distances[closest] > self.maximum_face_distance:
            return None
        return self.faces[closest].name


# %% faces in the CAS


@dataclass(kw_only=True)
class FaceInView:
    """
    A face the face detector found, with the person it is annotated on.
    """

    person: HumanHypothesis
    """
    The person hypothesis the face detector created for the face.
    """

    encoding: npt.NDArray[np.float64]
    """
    The encoding the face detector computed for the face.
    """

    @classmethod
    def all_in(cls, *, cas: CAS) -> list[FaceInView]:
        """
        :param cas: The CAS the face detector ran on.
        :return: Every person in the CAS with a face encoding of the face detector.
        """
        faces = []
        for person in cas.filter_annotations_by_type(HumanHypothesis):
            encodings = [
                encoding
                for encoding in CAS.filter_by_type(Encoding, person.annotations)
                if encoding.source == FaceDetector.__name__ and len(encoding.encoding)
            ]
            if encodings:
                faces.append(
                    cls(
                        person=person,
                        encoding=np.asarray(encodings[0].encoding[0], dtype=np.float64),
                    )
                )
        return faces

    @property
    def area(self) -> int:
        """
        :return: The area of the face in the color image, in pixels.
        """
        region = self.person.roi.roi
        return region.width * region.height

    @property
    def name(self) -> str | None:
        """
        :return: The name the face was identified as, None if it was not identified.
        """
        identifications = [
            classification.classname
            for classification in CAS.filter_by_type(
                Classification, self.person.annotations
            )
            if classification.classification_type == FaceQueryTerm.FACE
        ]
        return identifications[0] if identifications else None

    def identify_as(self, *, name: str, source: str) -> None:
        """
        Annotate the person of the face as the person of the given name.

        :param name: The name of the person.
        :param source: The annotator that identified the face.
        """
        self.person.annotations.append(
            Classification(
                source=source,
                classification_type=FaceQueryTerm.FACE,
                classname=name,
            )
        )

    def image(self, *, color_image: npt.NDArray[np.uint8]) -> npt.NDArray[np.uint8]:
        """
        :param color_image: The color image the face was found in, in BGR order.
        :return: The part of the color image showing the face, in RGB order.
        """
        region = self.person.roi.roi
        face = color_image[
            max(region.pos.y, 0) : region.pos.y + region.height,
            max(region.pos.x, 0) : region.pos.x + region.width,
        ]
        return np.ascontiguousarray(face[:, :, ::-1])


# %% annotators


class FaceAnnotator(BaseAnnotator):
    """
    Base of the annotators that read the faces the face detector found and the
    remembered faces.
    """

    class Descriptor(BaseAnnotator.Descriptor):
        """
        Descriptor of an annotator of faces.
        """

        class Parameters:
            """
            Parameters of an annotator of faces.
            """

            def __init__(self) -> None:
                """
                Start without remembered faces, which the analysis engine sets.
                """
                self.known_faces: KnownFaces | None = None
                """
                The remembered faces, shared by the annotators of one pipeline.
                """

    @property
    def known_faces(self) -> KnownFaces:
        """
        :return: The remembered faces this annotator reads.
        :raises KnownFacesMissing: If the descriptor sets none.
        """
        known_faces = self.descriptor.parameters.known_faces
        if known_faces is None:
            raise KnownFacesMissing(annotator_name=self.name)
        return known_faces


class FaceLearningAnnotator(FaceAnnotator):
    """
    Remembers the largest face in view under the name the query gives as
    :attr:`ObjectDesignator.uid`, and identifies it as that person.

    A query without a name remembers nothing.
    """

    def __init__(
        self,
        name: str = "FaceLearningAnnotator",
        descriptor: FaceAnnotator.Descriptor | None = None,
    ) -> None:
        """
        :param name: Name of the annotator in the pipeline.
        :param descriptor: Configuration of the annotator.
        """
        super().__init__(name, descriptor)

    def update(self) -> Status:
        """
        Remember the largest face under the queried name.

        :return: SUCCESS after processing.
        """
        query = self.get_cas().get(CASViews.QUERY)
        person_name = query.obj.uid.strip() if query is not None else ""
        faces = FaceInView.all_in(cas=self.get_cas())
        if not person_name or not faces:
            self.feedback_message = "no face remembered"
            return Status.SUCCESS
        largest = max(faces, key=lambda face: face.area)
        self.known_faces.remember(
            name=person_name,
            encoding=largest.encoding,
            image=largest.image(color_image=self.get_cas().get(CASViews.COLOR_IMAGE)),
        )
        largest.identify_as(name=person_name, source=self.name)
        self.feedback_message = f"remembered the face of {person_name}"
        return Status.SUCCESS


class FaceIdentificationAnnotator(FaceAnnotator):
    """
    Identifies every face in view not identified yet as the remembered person it belongs
    to, see :meth:`KnownFaces.identify`.
    """

    def __init__(
        self,
        name: str = "FaceIdentificationAnnotator",
        descriptor: FaceAnnotator.Descriptor | None = None,
    ) -> None:
        """
        :param name: Name of the annotator in the pipeline.
        :param descriptor: Configuration of the annotator.
        """
        super().__init__(name, descriptor)

    def update(self) -> Status:
        """
        Identify the faces in view.

        :return: SUCCESS after processing.
        """
        faces = FaceInView.all_in(cas=self.get_cas())
        for face in faces:
            if face.name is not None:
                continue
            person_name = self.known_faces.identify(encoding=face.encoding)
            if person_name is not None:
                face.identify_as(name=person_name, source=self.name)

        if self.descriptor.parameters.global_with_visualization:
            image = self.get_cas().get_copy(CASViews.COLOR_IMAGE)
            for face in faces:
                marking = FaceMarking.UNKNOWN.value
                if face.name is not None:
                    marking = BoxMarking(
                        label=face.name, color=FaceMarking.KNOWN.value.color
                    )
                marking.draw(image, face.person.roi.roi)
            self.get_annotator_output_struct().set_image(image)
        self.feedback_message = f"{len(faces)} faces in view"
        return Status.SUCCESS


class FaceQueryAnswerAnnotator(BaseAnnotator):
    """
    Answers the current query with one object designator of type
    :attr:`FaceQueryTerm.FACE` for every located face in view, holding as
    :attr:`ObjectDesignator.uid` the name it was identified as, empty for an unknown face,
    and the world frame position of the face.
    """

    def __init__(self, name: str = "FaceQueryAnswerAnnotator") -> None:
        """
        :param name: Name of the annotator in the pipeline.
        """
        super().__init__(name)
        self.position_converter: Position2ODConverter = Position2ODConverter()
        """
        Converts the camera frame position of a face into a world frame pose of its
        object designator.
        """

    def update(self) -> Status:
        """
        Send the faces as the answer to the current query.

        :return: SUCCESS after sending the answer.
        """
        object_designators = []
        for face in FaceInView.all_in(cas=self.get_cas()):
            positions = CAS.filter_by_type(PositionAnnotation, face.person.annotations)
            if not positions:
                continue
            object_designator = ObjectDesignator(
                uid=face.name or "", type=FaceQueryTerm.FACE
            )
            self.position_converter.convert(
                positions[0], self.get_cas(), object_designator
            )
            object_designators.append(object_designator)
        result = Query.Result(
            text_result=f"{len(object_designators)} faces", res=object_designators
        )
        QueryHandler.send_answer(result)
        self.feedback_message = result.text_result
        return Status.SUCCESS
