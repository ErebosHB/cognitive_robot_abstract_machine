"""
Where the demo reads the laboratory models from: a checkout of ``private_meshes``, or the
files published at a pinned commit of it, downloaded once into the user's cache.
"""

from __future__ import annotations

import hashlib
import os
import urllib.request
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

from krrood.patterns.path_enumeration import PathEnumeration
from semantic_digital_twin.utils import create_cache_dir
from typing_extensions import Self

from laboratory_devices.devices import LaboratoryDevice
from laboratory_devices.exceptions import PublishedModelFileCorrupted

# %% files


class DemoFile(PathEnumeration):
    """
    The files of the demo in this repository.
    """

    PUBLISHED_DIGESTS = Path(__file__).resolve().parents[1] / "resources" / "SHA256SUMS"
    """
    The SHA-256 digest of every model file the demo reads, at the pinned commit of
    ``private_meshes``, as ``sha256sum`` writes them from the repository's top folder.
    """


# %% the models


@dataclass(kw_only=True)
class LaboratoryModels(ABC):
    """
    The laboratory models of ``private_meshes``, in a folder laid out as the repository
    is.
    """

    laboratory_folder: PurePosixPath = PurePosixPath("objects", "laboratory")
    """
    The folder of the laboratory models, relative to the top folder of the repository.
    """

    @abstractmethod
    def device_folder(self, *, device: LaboratoryDevice) -> Path:
        """
        :param device: A laboratory device.
        :return: The folder holding the files of the device's model.
        """


@dataclass(kw_only=True)
class CheckedOutModels(LaboratoryModels):
    """
    The models as they are in the working tree of a checkout of ``private_meshes``.
    """

    checkout: Path
    """
    The top folder of the checkout.
    """

    def device_folder(self, *, device: LaboratoryDevice) -> Path:
        return self.checkout / self.laboratory_folder / device.model_folder


@dataclass(kw_only=True)
class PublishedFile:
    """
    A file of ``private_meshes`` at the pinned commit, and the digest it is published
    with.
    """

    path: PurePosixPath
    """
    The file's path, relative to the top folder of the repository.
    """

    digest: str
    """
    The SHA-256 digest of the file's content, in hexadecimal.
    """

    @classmethod
    def from_checksum_line(cls, *, line: str) -> Self:
        """
        :param line: A line as ``sha256sum`` writes it: the digest, a space, a mark of
            the mode the file was read in and the path.
        :return: The file the line names.
        """
        digest, marked_path = line.split(maxsplit=1)
        return cls(path=PurePosixPath(marked_path.removeprefix("*")), digest=digest)


@dataclass(kw_only=True)
class PublishedModels(LaboratoryModels):
    """
    The models published at a pinned commit of ``private_meshes``: the files of a device
    are downloaded the first time the device is asked for and kept in the user's cache.
    """

    repository_address: str = (
        "https://raw.githubusercontent.com/ErebosHB/private_meshes"
    )
    """
    Where the files of ``private_meshes`` are served, by commit and path.
    """

    commit: str = "723e435674fd3c71af58263d59722985a464271c"
    """
    The commit of ``private_meshes`` the models are taken from.
    """

    digest_file: Path = DemoFile.PUBLISHED_DIGESTS
    """
    The digest of every file the demo reads at :attr:`commit`, by the file's path.
    """

    cache: Path = field(default_factory=lambda: create_cache_dir("laboratory_devices"))
    """
    The folder the files are kept in once downloaded, one folder for each commit.
    """

    timeout: float = 60.0
    """
    How long a download may wait for the server, in seconds.
    """

    def device_folder(self, *, device: LaboratoryDevice) -> Path:
        folder = self.laboratory_folder / device.model_folder
        for published_file in self.published_files():
            if published_file.path.is_relative_to(folder):
                self.fetch(published_file=published_file)
        return self.cache / self.commit / folder

    def published_files(self) -> list[PublishedFile]:
        """
        :return: Every file :attr:`digest_file` lists.
        """
        return [
            PublishedFile.from_checksum_line(line=line)
            for line in self.digest_file.read_text().splitlines()
            if line.strip()
        ]

    def fetch(self, *, published_file: PublishedFile) -> None:
        """
        Download a file into the cache, unless it is there already. A file is written
        under a temporary name and moved into place, so that no reader sees it half
        written.

        :param published_file: The file to download.
        :raises PublishedModelFileCorrupted: If the downloaded file is not the one
            published at :attr:`commit`.
        """
        target = self.cache / self.commit / published_file.path
        if target.is_file():
            return
        address = f"{self.repository_address}/{self.commit}/{published_file.path}"
        with urllib.request.urlopen(address, timeout=self.timeout) as response:
            content = response.read()
        digest = hashlib.sha256(content).hexdigest()
        if digest != published_file.digest:
            raise PublishedModelFileCorrupted(
                path=str(published_file.path),
                expected_digest=published_file.digest,
                actual_digest=digest,
            )
        target.parent.mkdir(parents=True, exist_ok=True)
        partial = target.with_name(f"{target.name}.{os.getpid()}.partial")
        partial.write_bytes(content)
        os.replace(partial, target)
