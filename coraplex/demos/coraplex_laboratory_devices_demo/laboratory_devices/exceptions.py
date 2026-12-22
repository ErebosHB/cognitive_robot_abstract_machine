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


# %% the scene


@dataclass(kw_only=True)
class TooManyAssemblies(DataclassException):
    """
    Raised when a device has more assemblies of several bodies than MuJoCo has contact
    categories to keep each of them from touching itself.
    """

    device_name: str
    """
    The device's name on the command line.
    """

    assembly_count: int
    """
    How many assemblies of several bodies the device has, its mechanism included.
    """

    category_count: int
    """
    How many of them the contact categories can tell apart.
    """

    def error_message(self) -> str:
        return (
            f"{self.device_name} has {self.assembly_count} assemblies of several "
            f"bodies, but only {self.category_count} contact categories are left for them."
        )

    def suggest_correction(self) -> str:
        return (
            "Fix some of the device's loose parts in place instead of welding them, or "
            "let assemblies that never meet share a category."
        )
