"""
The errors of the laboratory devices demo.
"""

from __future__ import annotations

from dataclasses import dataclass

from krrood.exceptions import DataclassException

# %% the models


@dataclass(kw_only=True)
class PublishedModelFileCorrupted(DataclassException):
    """
    Raised when a model file downloaded from ``private_meshes`` is not the file
    published at the pinned commit.
    """

    path: str
    """
    The path of the file in ``private_meshes``.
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
            f"The downloaded {self.path} has the SHA-256 digest "
            f"{self.actual_digest} instead of {self.expected_digest}."
        )

    def suggest_correction(self) -> str:
        return (
            "Check the network connection and that the pinned commit of private_meshes "
            "is still published; pin the new digests if the models changed."
        )
