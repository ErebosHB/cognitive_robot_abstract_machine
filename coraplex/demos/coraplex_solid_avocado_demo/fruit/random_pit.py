"""
A pit of random size, place and orientation for the solid avocado, with the cavity in
its flesh shaped to fit it, so that every run cuts round another pit.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import manifold3d
import mujoco
import numpy as np
import trimesh

from fruit.cutting import FruitPart
from fruit.exceptions import PitDoesNotFit
from fruit.fruit_material import FruitMaterial

# %% the random pit


@dataclass(kw_only=True)
class RandomPit:
    """
    How far a random pit may differ from the solid avocado's own.

    The fruit's frame has its origin at the base and its z axis along the long axis to
    the stem.
    """

    size_range: tuple[float, float] = (0.85, 1.1)
    """
    The smallest and the largest scale of the pit against the avocado's own.
    """

    axial_shift: float = 0.004
    """
    How far in metres the pit may move along the long axis either way.
    """

    radial_shift: float = 0.002
    """
    Farthest the pit moves along each axis across the long axis, in metres.
    """

    tilt: float = 0.35
    """
    How far in radians the pit may turn, about an axis of random direction.
    """

    clearance: float = 0.0006
    """
    Room the flesh leaves round the pit, in metres.
    """

    flesh_margin: float = 0.001
    """
    Least thickness of flesh between the pit's cavity and the skin, in metres.
    """

    negligible_volume: float = 1e-10
    """
    Volume of the pit outside the flesh below which it fits, in cubic metres.
    """

    attempts: int = 20
    """
    How many random pits are tried before giving up on finding one that fits.
    """

    def apply_to(self, *, spec: mujoco.MjSpec, body_name: str, seed: int) -> None:
        """
        Replace the meshes of the pit and the flesh of the fruit's body in a scene by a
        random pit and flesh with a cavity that fits it.

        :param spec: The scene, not yet compiled, its meshes read from their files.
        :param body_name: The name of the fruit's body, whose geoms are named after it
            and a :class:`FruitMaterial`.
        :param seed: The seed of the random choice; the same seed gives the same pit.
        :raises PitDoesNotFit: If no pit tried fits into the flesh with its margin.
        """
        pit_mesh = self.part_mesh(
            spec=spec, body_name=body_name, material=FruitMaterial.PIT
        )
        flesh_mesh = self.part_mesh(
            spec=spec, body_name=body_name, material=FruitMaterial.FLESH
        )
        own_pit = self.triangle_mesh_from_file(spec=spec, mesh=pit_mesh)
        pit = FruitPart.solid_of(mesh=own_pit)
        radius = float(np.min(own_pit.extents)) / 2
        centre = np.array(own_pit.center_mass)
        whole_flesh = FruitPart.solid_of(
            mesh=self.triangle_mesh_from_file(spec=spec, mesh=flesh_mesh)
        ) + self.grown(
            solid=pit, centre=centre, radius=radius, distance=2 * self.clearance
        )
        generator = np.random.default_rng(seed)
        for _ in range(self.attempts):
            scale = generator.uniform(*self.size_range)
            axis = generator.normal(size=3)
            angle = generator.uniform(0.0, self.tilt)
            linear = (
                scale * trimesh.transformations.rotation_matrix(angle, axis)[:3, :3]
            )
            placed_centre = centre + np.array(
                [
                    generator.uniform(-self.radial_shift, self.radial_shift),
                    generator.uniform(-self.radial_shift, self.radial_shift),
                    generator.uniform(-self.axial_shift, self.axial_shift),
                ]
            )
            pit_placed = pit.transform(
                np.column_stack([linear, placed_centre - linear @ centre])
            )
            room = self.grown(
                solid=pit_placed,
                centre=placed_centre,
                radius=radius * scale,
                distance=self.clearance + self.flesh_margin,
            )
            if (room - whole_flesh).volume() > self.negligible_volume:
                continue
            cavity = self.grown(
                solid=pit_placed,
                centre=placed_centre,
                radius=radius * scale,
                distance=self.clearance,
            )
            self.replace_mesh(spec=spec, mesh=pit_mesh, solid=pit_placed)
            self.replace_mesh(spec=spec, mesh=flesh_mesh, solid=whole_flesh - cavity)
            return
        raise PitDoesNotFit(seed=seed, attempts=self.attempts)

    @staticmethod
    def grown(
        *,
        solid: manifold3d.Manifold,
        centre: np.ndarray,
        radius: float,
        distance: float,
    ) -> manifold3d.Manifold:
        """
        :param solid: A solid, about as round as a pit.
        :param centre: Its middle, in metres.
        :param radius: Its smallest radius, in metres.
        :param distance: How far its narrowest part is to grow, in metres.
        :return: The solid scaled up about its middle by that much.
        """
        return (
            solid.translate((-centre).tolist())
            .scale([1 + distance / radius] * 3)
            .translate(centre.tolist())
        )

    @staticmethod
    def part_mesh(
        *, spec: mujoco.MjSpec, body_name: str, material: FruitMaterial
    ) -> mujoco.MjsMesh:
        """
        :param spec: The scene.
        :param body_name: The name of the fruit's body.
        :param material: A material of the fruit.
        :return: The mesh of the fruit's part of that material.
        """
        return spec.mesh(spec.geom(f"{body_name}_{material}").meshname)

    @staticmethod
    def triangle_mesh_from_file(
        *, spec: mujoco.MjSpec, mesh: mujoco.MjsMesh
    ) -> trimesh.Trimesh:
        """
        :param spec: The scene, read from a file.
        :param mesh: A mesh of the scene read from a file, whose geoms place it as it
            is.
        :return: The mesh as the file holds it.
        """
        path = Path(spec.modelfiledir) / spec.meshdir / mesh.file
        return trimesh.load(path, process=False, force="mesh")

    @staticmethod
    def replace_mesh(
        *, spec: mujoco.MjSpec, mesh: mujoco.MjsMesh, solid: manifold3d.Manifold
    ) -> None:
        """
        :param spec: The scene.
        :param mesh: A mesh of the scene.
        :param solid: The solid whose surface the mesh is to have instead.
        """
        surface = FruitPart.triangle_mesh_of(solid=solid)
        mesh.file = ""
        mesh.uservert = np.asarray(surface.vertices, dtype=float).ravel()
        mesh.userface = np.asarray(surface.faces, dtype=int).ravel()
