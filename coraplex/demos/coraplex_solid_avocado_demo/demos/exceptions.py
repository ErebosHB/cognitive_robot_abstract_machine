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
