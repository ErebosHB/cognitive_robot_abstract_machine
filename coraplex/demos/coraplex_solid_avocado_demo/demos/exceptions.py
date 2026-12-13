"""
The errors the avocado demonstrations raise when a run fails to cut or its scene cannot
be built.
"""

from __future__ import annotations

from dataclasses import dataclass

from krrood.exceptions import DataclassException

# %% cutting


@dataclass(kw_only=True)
class FruitNotCut(DataclassException):
    """
    Raised when a stroke of the knife leaves the fruit in another number of pieces than
    expected.
    """

    expected_pieces: int
    """
    How many pieces the fruit should be in after the stroke.
    """

    actual_pieces: int
    """
    How many pieces it is in.
    """

    def error_message(self) -> str:
        return (
            f"The fruit is in {self.actual_pieces} pieces after the stroke, not in "
            f"{self.expected_pieces}."
        )

    def suggest_correction(self) -> str:
        return (
            "Lead the blade's cutting edge all the way through the fruit, with an edge "
            "longer than the fruit is wide where it is cut."
        )


@dataclass(kw_only=True)
class AvocadoKeepsMoving(DataclassException):
    """
    Raised when the avocado has moved away from where a robot's motions were planned for
    more often than the robot replans them.
    """

    replanning_limit: int
    """
    How often the robot replanned its motions.
    """

    def error_message(self) -> str:
        return (
            f"The avocado moved away from where the motions were planned for after "
            f"{self.replanning_limit} replannings."
        )

    def suggest_correction(self) -> str:
        return (
            "Let the avocado come to rest before the robot reaches for it, or allow "
            "more replannings."
        )


# %% building the scene


@dataclass(kw_only=True)
class StudioShapeNotBuilt(DataclassException):
    """
    Raised when a studio cannot build a kind of shape of the scene.
    """

    shape_kind: str
    """
    The name of the shape's class.
    """

    studio_kind: str
    """
    The name of the studio's class.
    """

    def error_message(self) -> str:
        return f"{self.studio_kind} cannot build a {self.shape_kind}."

    def suggest_correction(self) -> str:
        return f"Teach {self.studio_kind} to build a {self.shape_kind}, or use another shape."


# %% robots


@dataclass(kw_only=True)
class PoseOutOfReach(DataclassException):
    """
    Raised when no turn of an arm's joints within their limits brings the arm's tip to a
    pose.
    """

    frame_name: str
    """
    The name of the frame the arm's tip was to bring there.
    """

    position_error: float
    """
    How far the frame stayed from the pose's position, in metres.
    """

    orientation_error: float
    """
    How far it stayed turned from the pose's orientation, in radians.
    """

    def error_message(self) -> str:
        return (
            f"The arm brings {self.frame_name} no closer to the pose than "
            f"{self.position_error * 1000:.1f} mm and {self.orientation_error:.3f} rad."
        )

    def suggest_correction(self) -> str:
        return (
            "Move the work within the arm's reach, or start the arm in joint positions "
            "nearer to the pose, so it stays clear of its joint limits on the way."
        )


@dataclass(kw_only=True)
class ArmReachesIntoObstacle(DataclassException):
    """
    Raised when a link of a robot's arm, or what its hand holds, is led into something
    it must keep out of.
    """

    link_names: list[str]
    """
    The names of the arm links, or of what the hand holds, reaching in.
    """

    obstacle_names: list[str]
    """
    The names of what they reach into.
    """

    depth: float
    """
    How far the deepest of them reaches in, in metres.
    """

    def error_message(self) -> str:
        return (
            f"{', '.join(self.link_names)} reach {self.depth * 1000:.1f} mm into "
            f"{', '.join(self.obstacle_names)}."
        )

    def suggest_correction(self) -> str:
        return (
            "Lead the arm another way: plan the motion instead of following its tool, "
            "or move the work or the arm's posture so the arm passes clear."
        )


@dataclass(kw_only=True)
class NoRoomOnBoard(DataclassException):
    """
    Raised when no place on the board is left for a robot's hand to set a piece of the
    avocado down at, clear of everything else on the board.
    """

    piece_name: str
    """
    The name of the body of the piece.
    """

    def error_message(self) -> str:
        return (
            f"The board has no place left within the hand's reach to set "
            f"{self.piece_name} down, clear of what lies on it."
        )

    def suggest_correction(self) -> str:
        return "Use a larger board, or take something off it first."


# %% the avocado's model


@dataclass(kw_only=True)
class AvocadoMeshCorrupted(DataclassException):
    """
    Raised when a mesh of the avocado's parts downloaded from ``private_meshes`` is not
    the file published at the pinned commit.
    """

    file_name: str
    """
    The name of the downloaded file.
    """

    expected_digest: str
    """
    The SHA-256 digest of the published file.
    """

    actual_digest: str
    """
    The SHA-256 digest of what was downloaded.
    """

    def error_message(self) -> str:
        return (
            f"The downloaded {self.file_name} has the SHA-256 digest "
            f"{self.actual_digest} instead of {self.expected_digest}."
        )

    def suggest_correction(self) -> str:
        return (
            "Check the network connection and that the commit of private_meshes still "
            "holds the avocado's meshes; pin the meshes' new digests if they changed."
        )
