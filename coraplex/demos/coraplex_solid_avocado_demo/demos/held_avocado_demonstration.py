"""
The solid avocado held lying above the cutting board by two poles stuck into its
underside, so that it stays where it is while it is cut, peeled or scooped out.
"""

from __future__ import annotations

from abc import ABC
from dataclasses import dataclass

import manifold3d
import mujoco
import numpy as np

from demos.solid_avocado_demonstration import (
    SolidAvocadoDemonstration,
    StudioMaterial,
)

# %% the held avocado


@dataclass(kw_only=True)
class HeldAvocadoDemonstration(SolidAvocadoDemonstration, ABC):
    """
    The avocado lies on its side, its long axis along the world's x axis and its stem
    pointing that way, on two upright poles whose tips are stuck into its underside.

    Its frame's x axis points down.
    """

    axis_height: float = 0.09
    """
    Height of the avocado's long axis above the board, in metres.
    """

    pole_positions: tuple[float, float] = (0.017, 0.085)
    """
    Positions of the poles along the long axis from the base, in metres.
    """

    pole_radius: float = 0.003
    """
    Radius of the poles, in metres.
    """

    pole_tip_depth: float = 0.015
    """
    Depth of the poles' tips below the long axis, in metres.
    """

    fruit_length: float = 0.111
    """
    Length of the avocado from base to stem, in metres.
    """

    camera_target: tuple[float, float, float] = (0.0, 0.0, 0.09)
    """
    The point the viewer's camera looks at, in metres: the held avocado.
    """

    def place_avocado(self, *, avocado: mujoco.MjsBody) -> None:
        avocado.pos = [-self.fruit_length / 2, 0, self.board_size[2] + self.axis_height]
        avocado.quat = [np.sqrt(0.5), 0, np.sqrt(0.5), 0]

    def add_equipment(self, *, spec: mujoco.MjSpec) -> None:
        """
        Add the poles, standing on the board.
        """
        for start, end in self.pole_ends():
            spec.worldbody.add_geom(
                type=mujoco.mjtGeom.mjGEOM_CAPSULE,
                fromto=[*start, *end],
                size=[self.pole_radius, 0, 0],
                material=StudioMaterial.STEEL,
                friction=[0.6, 0.01, 0.001],
            )

    def holders(self) -> list[manifold3d.Manifold]:
        """
        The poles; see :meth:`SolidAvocadoDemonstration.holders`.
        """
        poles = []
        for start, end in self.pole_ends():
            shaft = manifold3d.Manifold.cylinder(
                float(end[2] - start[2]), self.pole_radius, self.pole_radius, 24
            ).translate(start.tolist())
            tip = manifold3d.Manifold.sphere(self.pole_radius, 24).translate(
                end.tolist()
            )
            poles.append(shaft + tip)
        return poles

    def pole_ends(self) -> list[tuple[np.ndarray, np.ndarray]]:
        """
        :return: The foot and the tip of each pole's axis, in the world, in metres.
        """
        board_top = self.board_size[2]
        tip_height = board_top + self.axis_height - self.pole_tip_depth
        return [
            (
                np.array([position - self.fruit_length / 2, 0.0, board_top]),
                np.array([position - self.fruit_length / 2, 0.0, tip_height]),
            )
            for position in self.pole_positions
        ]
