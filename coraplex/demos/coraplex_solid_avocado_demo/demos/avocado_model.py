"""
The solid avocado's MuJoCo model: its MJCF in this repository, and the meshes of its
skin, flesh and pit, which come from the produce models of ``private_meshes`` at a
pinned commit and are kept in the user's cache.
"""

from __future__ import annotations

import hashlib
import io
import os
import tempfile
import urllib.request
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path

import mujoco
import numpy as np
import trimesh
from krrood.patterns.path_enumeration import PathEnumeration
from semantic_digital_twin.utils import create_cache_dir

from demos.exceptions import AvocadoMeshCorrupted

# %% files


class AvocadoModelFile(PathEnumeration):
    """
    The files of the avocado's model in this repository.
    """

    MJCF = (
        Path(__file__).resolve().parents[3]
        / "resources"
        / "objects"
        / "solid_avocado"
        / "model.xml"
    )
    """
    The avocado of three solid parts in one body, whose meshes it names by file.
    """

    LICENSE = MJCF.parent / "LICENSE.txt"
    """
    The licence of the avocado's model.
    """

    NOTICE = MJCF.parent / "NOTICE.md"
    """
    Who made the avocado's model.
    """


class AvocadoMesh(StrEnum):
    """
    The meshes of the avocado's parts, by the names of their files in the MJCF, without
    the extension.
    """

    SKIN = "skin"
    FLESH = "flesh"
    PIT = "pit"

    @property
    def published_file_name(self) -> str:
        """
        :return: The name of the part's glTF file among the produce models.
        """
        return f"avocado_{self}.glb"

    @property
    def file_name(self) -> str:
        """
        :return: The name of the mesh file the MJCF reads.
        """
        return f"{self}.obj"


# %% the meshes


@dataclass(kw_only=True)
class AvocadoMeshes:
    """
    The meshes of the avocado's parts as its MJCF reads them: closed surfaces in metres,
    z along the long axis to the stem, origin at the base, made from the produce model's
    glTF parts, which are y up and split at the seams of their paintings.
    """

    repository_address: str = (
        "https://raw.githubusercontent.com/ErebosHB/private_meshes"
    )
    """
    Where the files of the ``private_meshes`` repository are served, by commit and path.
    """

    commit: str = "a9cb8c96ca052db9a97048455310a6bf5467f48b"
    """
    The commit of ``private_meshes`` the meshes are taken from.
    """

    folder: str = "objects/produce/avocado/assets"
    """
    The folder of the avocado's glTF parts in ``private_meshes``.
    """

    published_digests: dict[AvocadoMesh, str] = field(
        default_factory=lambda: {
            AvocadoMesh.SKIN: (
                "835978120eeb2611b7d4d84e7e7a1cc54036b98d23460787344fc545bb484a05"
            ),
            AvocadoMesh.FLESH: (
                "a8516e3cd0d5d72324f2ef3e87297b283482e26fcdb9602e374dee2d140e7b23"
            ),
            AvocadoMesh.PIT: (
                "a0c6f19deb15cd90a397ea10bfbac89fb975c88b185bc5cb847ed83329cda7b6"
            ),
        }
    )
    """
    The SHA-256 digest of each part's glTF file at :attr:`commit`.
    """

    cache: Path = field(default_factory=lambda: create_cache_dir("solid_avocado"))
    """
    The folder the meshes are kept in once fetched, one folder for each commit.
    """

    timeout: float = 60.0
    """
    How long a download may wait for the server, in seconds.
    """

    @property
    def mesh_folder(self) -> Path:
        """
        :return: The folder the meshes of :attr:`commit` are kept in.
        """
        return self.cache / self.commit

    def fetched_mesh_folder(self) -> Path:
        """
        :return: :attr:`mesh_folder`, holding every part's mesh, each fetched the first
            time it is asked for.
        :raises AvocadoMeshCorrupted: If a downloaded file is not the one published at
            :attr:`commit`.
        """
        self.mesh_folder.mkdir(parents=True, exist_ok=True)
        for mesh in AvocadoMesh:
            target = self.mesh_folder / mesh.file_name
            if not target.is_file():
                self.write_atomically(
                    target=target,
                    content=self.joined_surface(mesh=mesh).export(
                        file_type="obj",
                        digits=10,
                        include_normals=False,
                        include_texture=False,
                    ),
                )
        return self.mesh_folder

    def spec(self) -> mujoco.MjSpec:
        """
        :return: The avocado's model, reading its meshes from :meth:`fetched_mesh_folder`.
        """
        spec = mujoco.MjSpec.from_file(str(AvocadoModelFile.MJCF))
        spec.meshdir = str(self.fetched_mesh_folder())
        return spec

    def joined_surface(self, *, mesh: AvocadoMesh) -> trimesh.Trimesh:
        """
        :param mesh: A part of the avocado.
        :return: The part's closed surface, turned z up and joined at its seams.
        :raises AvocadoMeshCorrupted: If the downloaded file is not the one published at
            :attr:`commit`.
        """
        content = self.published_content(mesh=mesh)
        digest = hashlib.sha256(content).hexdigest()
        if digest != self.published_digests[mesh]:
            raise AvocadoMeshCorrupted(
                file_name=mesh.published_file_name,
                expected_digest=self.published_digests[mesh],
                actual_digest=digest,
            )
        painted = trimesh.load(
            io.BytesIO(content), file_type="glb", process=False
        ).to_geometry()
        y_up_to_z_up = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, -1.0], [0.0, 1.0, 0.0]])
        surface = trimesh.Trimesh(
            vertices=painted.vertices @ y_up_to_z_up.T,
            faces=painted.faces,
            process=False,
        )
        surface.merge_vertices()
        return surface

    def published_content(self, *, mesh: AvocadoMesh) -> bytes:
        """
        :param mesh: A part of the avocado.
        :return: The bytes of the part's glTF file at :attr:`commit`.
        """
        address = (
            f"{self.repository_address}/{self.commit}/{self.folder}/"
            f"{mesh.published_file_name}"
        )
        with urllib.request.urlopen(address, timeout=self.timeout) as response:
            return response.read()

    @staticmethod
    def write_atomically(*, target: Path, content: str) -> None:
        """
        :param target: The file to write.
        :param content: What the file is to hold; a reader never sees it half written.
        """
        with tempfile.NamedTemporaryFile(
            mode="w", dir=target.parent, suffix=".partial", delete=False
        ) as partial:
            partial.write(content)
        os.replace(partial.name, target)
