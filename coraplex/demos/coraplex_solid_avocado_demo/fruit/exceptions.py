"""
The errors the solid fruit model raises when a part, mesh, hinge or pit is invalid.
"""

from __future__ import annotations

from dataclasses import dataclass

from krrood.exceptions import DataclassException

# %% the fruit model


@dataclass(kw_only=True)
class FruitPartNotFound(DataclassException):
    """
    Raised when a part of the fruit is missing from the MuJoCo model.
    """

    part_name: str
    """
    The full MuJoCo name of the missing part, prefix included.
    """

    def error_message(self) -> str:
        return f"The MuJoCo model has no part named {self.part_name}."

    def suggest_correction(self) -> str:
        return "Name the fruit's body and its parts as the fruit's model does, with the prefix it was attached with."


# %% cutting


@dataclass(kw_only=True)
class FruitPartNotSolid(DataclassException):
    """
    Raised when the mesh of a part of a cuttable fruit does not enclose a volume.
    """

    vertex_count: int
    """
    How many vertices the mesh has.
    """

    face_count: int
    """
    How many faces the mesh has.
    """

    def error_message(self) -> str:
        return (
            f"A mesh of {self.vertex_count} vertices and {self.face_count} faces does "
            f"not enclose a volume, so it cannot be cut."
        )

    def suggest_correction(self) -> str:
        return "Give every part of the fruit a closed mesh without holes or self-intersections."


@dataclass(kw_only=True)
class PiecesNotHinged(DataclassException):
    """
    Raised when two pieces of a fruit taken to be joined by a hinge are not.
    """

    first_piece: str
    """
    The name of the body of one piece.
    """

    second_piece: str
    """
    The name of the body of the other.
    """

    def error_message(self) -> str:
        return (
            f"No hinge joins {self.first_piece} to {self.second_piece}; the first "
            f"piece holds the hinge to the one after it."
        )

    def suggest_correction(self) -> str:
        return "Pass neighbouring segments made by one hinge cut, in their order."


@dataclass(kw_only=True)
class PitDoesNotFit(DataclassException):
    """
    Raised when no random pit tried fits into the avocado's flesh.
    """

    seed: int
    """
    The seed of the random choice.
    """

    attempts: int
    """
    How many random pits were tried.
    """

    def error_message(self) -> str:
        return (
            f"None of {self.attempts} random pits from seed {self.seed} fits into the "
            f"flesh with the margin it needs."
        )

    def suggest_correction(self) -> str:
        return "Narrow the pit's size range and shifts, or lower the flesh margin."
