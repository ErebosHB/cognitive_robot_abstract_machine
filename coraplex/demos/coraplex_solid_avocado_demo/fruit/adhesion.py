"""
Pieces of a fruit that stick together, as a pit sticks in the flesh round it or skin
sticks to flesh, until they are twisted, pulled or moved apart.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from typing_extensions import TYPE_CHECKING

from fruit.fruit_material import FruitMaterial

if TYPE_CHECKING:
    from fruit.simulation import FruitSimulation

# %% one adhesion


@dataclass(kw_only=True)
class Adhesion:
    """
    Two pieces stuck together by a weld that breaks once it carries more than a force or
    a torque, or is stretched apart.

    Both pieces' bodies have the frame of the fruit they were cut from, so the weld
    holds those frames together.
    """

    held: str
    """
    The name of the body of the piece that sticks, such as the pit.
    """

    holder: str
    """
    The name of the body of the piece it sticks to, such as the flesh round it.
    """

    through: frozenset[FruitMaterial]
    """
    The materials whose parts hold the two pieces together where they touch the other
    piece, such as the pit, which holds both halves of a fruit cut round it.
    """

    anchor: np.ndarray
    """
    The point in the frame of both bodies the weld holds them at, in metres.
    """

    break_force: float
    """
    The force in newtons above which the weld breaks.
    """

    break_torque: float
    """
    The torque in newton metres above which the weld breaks.
    """

    break_distance: float = 0.002
    """
    Distance the two bodies' frames may drift apart before the weld tears, in metres.
    """

    break_angle: float = 0.05
    """
    Angle the two bodies' frames may turn apart before the weld tears, in radians.
    """

    time_constant: float = 0.004
    """
    How fast in seconds the weld pulls the two bodies back together.
    """

    name: str = field(init=False)
    """
    The name of the weld in the simulation.
    """

    def __post_init__(self) -> None:
        """
        Name the weld after the two bodies.
        """
        self.name = f"adhesion_{self.held}_{self.holder}"

    def joining(self, *, held: str, holder: str) -> Adhesion:
        """
        :param held: The name of the body that is to stick instead of :attr:`held`.
        :param holder: The name of the body it is to stick to instead of
            :attr:`holder`.
        :return: An adhesion as strong as this one between the two bodies.
        """
        return Adhesion(
            held=held,
            holder=holder,
            through=self.through,
            anchor=self.anchor,
            break_force=self.break_force,
            break_torque=self.break_torque,
            break_distance=self.break_distance,
            break_angle=self.break_angle,
            time_constant=self.time_constant,
        )

    def is_breaking(self, *, simulation: FruitSimulation) -> bool:
        """
        :param simulation: The simulation holding the weld, after a step.
        :return: Whether the weld carries more than it can, or the two bodies' frames
            have drifted or turned apart too far.
        """
        load = simulation.adhesion_load(adhesion=self)
        held = simulation.body_pose(body_name=self.held)
        holder = simulation.body_pose(body_name=self.holder)
        distance = float(np.linalg.norm(held.position - holder.position))
        alignment = abs(float(held.quaternion @ holder.quaternion))
        angle = 2.0 * float(np.arccos(min(1.0, alignment)))
        return bool(
            np.linalg.norm(load.force) > self.break_force
            or np.linalg.norm(load.torque) > self.break_torque
            or distance > self.break_distance
            or angle > self.break_angle
        )
