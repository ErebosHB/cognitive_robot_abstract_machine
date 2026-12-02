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
