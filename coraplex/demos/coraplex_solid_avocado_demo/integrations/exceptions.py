"""
The errors raised when the avocado demonstrations' scenes are handed to other systems.
"""

from __future__ import annotations

from dataclasses import dataclass

from krrood.exceptions import DataclassException

# %% the semantic digital twin's world


@dataclass(kw_only=True)
class ShapeNotMirrored(DataclassException):
    """
    Raised when a kind of shape of the scene has no body in the world it is mirrored in.
    """

    shape_kind: str
    """
    The name of the shape's class.
    """

    def error_message(self) -> str:
        return f"A {self.shape_kind} of the scene cannot be mirrored in the world."

    def suggest_correction(self) -> str:
        return (
            f"Teach MirroredEquipment.surface_of to draw a {self.shape_kind}, or use "
            f"another shape."
        )


# %% the stage


@dataclass(kw_only=True)
class CoreCentresNotFound(DataclassException):
    """
    Raised when the deepest points of a piece's convex shapes shrunk to their cores are
    not found.
    """

    solver_message: str
    """
    Why the linear program that looks for them stopped, as its solver words it.
    """

    def error_message(self) -> str:
        return f"The deepest points of the cores were not found: {self.solver_message}"

    def suggest_correction(self) -> str:
        return (
            "Check that each convex shape of the piece is closed and holds some volume."
        )


# %% the package for reinforcement learning


@dataclass(kw_only=True)
class SegmentNameTaken(DataclassException):
    """
    Raised when two pieces of the pre-split avocado would get the same name, because a
    cut left a half in more than one piece.
    """

    name: str
    """
    The name both pieces would get.
    """

    def error_message(self) -> str:
        return f"Two pieces of the pre-split avocado would both be named {self.name}."

    def suggest_correction(self) -> str:
        return (
            "Place the cuts across the long axis so that each leaves every half in "
            "one piece on either side."
        )
