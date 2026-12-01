"""
A spoon takes one scoop of flesh out of a half of the solid avocado held by two poles,
after a knife has halved it round the pit and taken the pit out; the scoop rises with
the spoon and the rest of the flesh stays in the skin.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

import mujoco
import numpy as np
from fruit.cutting import BodyPose, FruitPiece, SpoonBowl
from fruit.fruit_material import FruitMaterial
from fruit.resistance import MaterialResistance, ScoopingResistance
from scipy.spatial.transform import Rotation

from demos.exceptions import FruitNotCut
from demos.held_avocado_demonstration import HeldAvocadoDemonstration
from demos.solid_avocado_demonstration import StudioMaterial

# %% names


class SpoonName(StrEnum):
    """
    The named things of the spoon.
    """

    SPOON = "spoon"
    """
    The mocap body of the spoon, its frame in the middle of the bowl: the bowl's x axis
    points to its tip and its z axis out of its back.
    """


# %% the spoon's way


@dataclass(kw_only=True)
class PieceOnTool:
    """
    Where a piece carried on a tool lies, relative to the tool.
    """

    rotation: np.ndarray
    """
    The orientation of the piece's body in the tool's axes.
    """

    offset: np.ndarray
    """
    The position of the piece's body in the tool's frame, in metres.
    """


@dataclass(kw_only=True)
class SpoonPass:
    """
    What has happened so far as the spoon is led along its way through the flesh.
    """

    scooped: FruitPiece | None = None
    """
    The flesh that has come away on the spoon's bowl, if any.
    """

    on_bowl: PieceOnTool | None = None
    """
    Where the scooped flesh lies relative to the spoon, once it has come away.
    """

    stopped: bool = False
    """
    Whether skin or pit has stopped the spoon.
    """


# %% the demonstration


@dataclass(kw_only=True)
class AvocadoScoopingDemonstration(HeldAvocadoDemonstration):
    """
    The knife halves the held avocado and a spoon takes one scoop of flesh out of the
    half the poles hold.
    """

    bowl_size: tuple[float, float, float] = (0.016, 0.011, 0.003)
    """
    Half the length, width and thickness of the spoon's bowl, in metres.
    """

    spoon_speed: float = 0.03
    """
    Speed of the spoon through the flesh, in metres per second.
    """

    scoop_position: float = 0.07
    """
    Position along the long axis from the base at which the spoon goes round, in metres.
    """

    scoop_radius: float = 0.016
    """
    Radius of the circle the middle of the bowl goes round, in metres.
    """

    bowl_reach: float = 0.02
    """
    Distance beyond its back up to which the bowl holds what it scoops, in metres.
    """

    scoop_rise: float = 0.004
    """
    Height of the circle's middle above the half's cut face, in metres.
    """

    spoon_tilt: float = 0.5
    """
    Share of its way round the circle by which the spoon turns.
    """

    slide_step: float = 0.0005
    """
    Step in which the bowl slides off skin and pit in its way, in metres.
    """

    slide_limit: float = 0.015
    """
    Farthest the bowl slides off its way before skin or pit stop it, in metres.
    """

    entry_overrun: float = 0.2
    """
    Angle above the cut face at which the spoon starts and ends its circle, in radians.
    """

    spoon_dip: float = 0.05
    """
    Height from which the spoon comes down and to which it rises, in metres.
    """

    spoon_pass: SpoonPass = field(init=False, default_factory=SpoonPass)
    """
    What happened on the spoon's way.
    """

    def add_equipment(self, *, spec: mujoco.MjSpec) -> None:
        """
        Add the poles and the spoon, a mocap body that touches nothing, far above the
        board; see :meth:`HeldAvocadoDemonstration.add_equipment`.
        """
        super().add_equipment(spec=spec)
        length, width, thickness = self.bowl_size
        spoon = spec.worldbody.add_body(
            name=SpoonName.SPOON, mocap=True, pos=[0.15, -0.3, 0.4]
        )
        spoon.add_geom(
            type=mujoco.mjtGeom.mjGEOM_ELLIPSOID,
            size=[length, width, thickness],
            material=StudioMaterial.STEEL,
            contype=0,
            conaffinity=0,
        )
        spoon.add_geom(
            type=mujoco.mjtGeom.mjGEOM_CAPSULE,
            fromto=[-length, 0, -thickness, -length - 0.09, 0, -0.07],
            size=[0.004, 0, 0],
            material=StudioMaterial.STEEL,
            contype=0,
            conaffinity=0,
        )

    def spoon_bowl(self) -> SpoonBowl:
        """
        :return: The bowl of the spoon.
        """
        return SpoonBowl(
            body_name=SpoonName.SPOON, half_size=self.bowl_size, reach=self.bowl_reach
        )

    def material_resistances(self) -> list[MaterialResistance]:
        """
        :return: The forces of
            :meth:`SolidAvocadoDemonstration.material_resistances`, and the force the
            flesh puts up against the spoon's bowl.
        """
        return [
            *super().material_resistances(),
            ScoopingResistance(
                fruit=self.fruit,
                tool_body=SpoonName.SPOON,
                bowl=self.spoon_bowl(),
                pushes_pieces=self.tools_push_pieces,
            ),
        ]

    def run(self) -> None:
        with self.shown():
            self.scoop(half=self.halve())

    def scoop(self, *, half: FruitPiece) -> None:
        """
        Lead the spoon round a circle upright through the long axis, from above the held
        half's cut face on the stem's side down into the flesh and up again, then lift
        it with whatever flesh has come away on its bowl. Where skin or pit stop the
        spoon, it is drawn back out the way it came.

        :param half: The held half, cut face up.
        :raises FruitNotCut: If the spoon's way scoops no flesh out.
        """
        face = self.halving.plane_in(fruit_pose=self.whole_fruit)
        up = face.normal
        towards_stem = self.whole_fruit.rotation() @ np.array([0.0, 0.0, 1.0])
        middle = self.whole_fruit.to_world(
            points=np.array([[0.0, 0.0, self.scoop_position]])
        )[0]
        centre = middle - ((middle - face.point) @ up - self.scoop_rise) * up
        entry = (
            np.arccos(np.clip(self.scoop_rise / self.scoop_radius, -1.0, 1.0))
            + self.entry_overrun
        )
        step_angle = (
            self.spoon_speed * self.fruit.model.opt.timestep / self.scoop_radius
        )
        way = []
        for angle in np.arange(entry, -entry, -step_angle):
            turned = self.spoon_tilt * angle
            back = np.sin(turned) * towards_stem - np.cos(turned) * up
            tip = -(np.cos(turned) * towards_stem + np.sin(turned) * up)
            way.append(
                (
                    centre
                    + self.scoop_radius
                    * (np.sin(angle) * towards_stem - np.cos(angle) * up),
                    Rotation.from_matrix(
                        np.column_stack([tip, np.cross(back, tip), back])
                    ).as_quat(scalar_first=True),
                )
            )
        position, quaternion = way[0]
        self.glide(
            body_name=SpoonName.SPOON,
            position=position + self.spoon_dip * up,
            quaternion=quaternion,
            speed=self.tool_speed,
        )
        self.glide(
            body_name=SpoonName.SPOON,
            position=position,
            quaternion=quaternion,
            speed=self.spoon_speed,
        )
        bowl = self.spoon_bowl()
        reached = self.lead_spoon(way=way[1:], bowl=bowl, half=half)
        if self.spoon_pass.stopped:
            self.lead_spoon(way=reached[::-1], bowl=bowl, half=half)
        if self.spoon_pass.scooped is None:
            raise FruitNotCut(
                expected_pieces=len(self.fruit.pieces) + 1,
                actual_pieces=len(self.fruit.pieces),
            )
        mocap_id = self.mocap_id(body_name=SpoonName.SPOON)
        start = self.fruit.data.mocap_pos[mocap_id].copy()
        quaternion = self.fruit.data.mocap_quat[mocap_id].copy()
        steps = max(
            1, round(self.spoon_dip / self.tool_speed / self.fruit.model.opt.timestep)
        )
        self.lead_spoon(
            way=[
                (
                    start + step / steps * self.spoon_dip * np.array([0.0, 0.0, 1.0]),
                    quaternion,
                )
                for step in range(1, steps + 1)
            ],
            bowl=bowl,
            half=half,
        )

    def lead_spoon(
        self,
        *,
        way: list[tuple[np.ndarray, np.ndarray]],
        bowl: SpoonBowl,
        half: FruitPiece,
    ) -> list[tuple[np.ndarray, np.ndarray]]:
        """
        Move the spoon through poses, one per step, sliding its bowl towards its hollow
        side along skin and pit in its way until they would stop it, which
        :attr:`spoon_pass` records; scoop out of a half, then carry what comes away.

        :param way: The positions and orientations, scalar first, of the spoon.
        :param bowl: The spoon's bowl.
        :param half: The half it scoops.
        :return: The poses the spoon reached, slid along skin and pit.
        """
        flesh = frozenset({FruitMaterial.FLESH})
        reached, last_offset = [], 0.0
        for position, quaternion in way:
            rotation = Rotation.from_quat(quaternion, scalar_first=True).as_matrix()
            hollow_side = -rotation[:, 2]
            offset = next(
                (
                    float(candidate)
                    for candidate in np.arange(
                        max(0.0, last_offset - self.slide_step),
                        self.slide_limit,
                        self.slide_step,
                    )
                    if not self.fruit.bowl_blocked(
                        bowl=bowl,
                        pose=BodyPose(
                            position=position + candidate * hollow_side,
                            quaternion=quaternion,
                            velocity=np.zeros(6),
                        ),
                        materials=flesh,
                    )
                ),
                None,
            )
            if offset is None:
                self.spoon_pass.stopped = True
                return reached
            last_offset = offset
            slid = position + offset * hollow_side
            reached.append((slid, quaternion))
            self.move_mocap(
                body_name=SpoonName.SPOON, position=slid, quaternion=quaternion
            )
            on_bowl = self.spoon_pass.on_bowl
            if on_bowl is not None:
                self.move_mocap(
                    body_name=self.spoon_pass.scooped.body_name,
                    position=slid + rotation @ on_bowl.offset,
                    quaternion=Rotation.from_matrix(
                        rotation @ on_bowl.rotation
                    ).as_quat(scalar_first=True),
                )
            self.step()
            if self.spoon_pass.scooped is not None:
                continue
            made = self.fruit.scoop_with(bowl=bowl, pieces=[half], materials=flesh)
            if not made:
                continue
            self.fruit.grip(pieces=made[:1])
            self.show_model()
            piece = self.fruit.pose_of(piece=made[0])
            self.spoon_pass.scooped = made[0]
            self.spoon_pass.on_bowl = PieceOnTool(
                rotation=rotation.T @ piece.rotation(),
                offset=rotation.T @ (piece.position - slid),
            )
        return reached


# %% entry point


if __name__ == "__main__":
    AvocadoScoopingDemonstration.run_from_command_line(
        description="Halve a solid avocado held by two poles in MuJoCo and scoop out "
        "one spoonful."
    )
