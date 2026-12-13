"""
Tracy halves the solid avocado with both hands, opens it, and takes the pit out of the
lower half with the knife: it strikes the blade into the pit, twists it free and sets it
down at the edge of the board.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from fruit.cutting import FruitPart, FruitPiece
from fruit.fruit_material import FruitMaterial
from fruit.knife_strokes import BladePose

from demos.robot_in_scene import HeldBody
from demos.studio import SceneName
from demos.tracy_demonstration import BoardArea
from demos.tracy_opening_demo import TracyOpeningDemonstration

# %% the demonstration


@dataclass(kw_only=True)
class TracyPitRemovalDemonstration(TracyOpeningDemonstration):
    """
    Tracy halves and opens the avocado, then strikes the knife's edge into the pit in
    the lower half, twists the knife to break the pit free, lifts it out on the blade
    and sets it down at :attr:`pit_place`.
    """

    pit_place: np.ndarray = field(
        default_factory=lambda: np.array([-0.055, -0.09, 0.0])
    )
    """
    Where on the board the pit is laid, in metres; only the horizontal part counts.

    Tracy lays it on its right, where the knife hand reaches, and the upper half on its
    left; see :attr:`SolidAvocadoDemonstration.pit_place`.
    """

    strike_clearance: float = 0.03
    """
    How high above the pit the knife's edge stops before it strikes, in metres.
    """

    pit_bite: float = 0.003
    """
    How deep the knife's edge goes into the pit, in metres.
    """

    strike_speed: float = 0.05
    """
    How fast the knife strikes, in metres per second.
    """

    def run(self) -> None:
        """
        Plan Tracy's motions, halve the avocado with both hands, open it and take the
        pit out; see :meth:`TracyOpeningDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.halve_with_both_hands()
            self.open_avocado()
            self.take_pit_out()
            self.simulate(duration=self.rest_duration)

    def areas_kept_free(self) -> list[BoardArea]:
        """
        Also the area round :attr:`pit_place` as wide as the pit, where it is laid; see
        :meth:`TracyDemonstration.areas_kept_free`.
        """
        pit = self.fruit.piece_with(material=FruitMaterial.PIT).part_of(
            material=FruitMaterial.PIT
        )
        low, high = FruitPart.triangle_mesh_of(solid=pit.solid).bounds
        radius = float(np.max(high - low)) / 2
        return [
            *super().areas_kept_free(),
            BoardArea(
                low=self.pit_place[:2] - radius, high=self.pit_place[:2] + radius
            ),
        ]

    def take_pit_out(self) -> FruitPiece:
        """
        Hold the lower half in place, bring the knife above the pit, the motion ending
        gliding straight to where it was meant to, strike its edge into the pit, twist
        it until the pit comes free, glide it back up, carry the pit over
        :attr:`pit_place`, lower it, let it go and bring the knife back.

        :return: The lower half, without its pit.
        """
        fruit = self.fruit
        lower = self.lower_half()
        pit_corners = fruit.pose_of(piece=lower).to_world(
            points=FruitPart.triangle_mesh_of(
                solid=lower.part_of(material=FruitMaterial.PIT).solid
            ).vertices
        )
        top = pit_corners[:, 2].max()
        middle = (pit_corners.min(axis=0) + pit_corners.max(axis=0)) / 2
        above = BladePose(
            edge=np.array([*middle[:2], top + self.strike_clearance]),
            along_edge=np.array([-1.0, 0.0, 0.0]),
            into_blade=np.array([0.0, 0.0, 1.0]),
        ).tilted(handle_rise=self.handle_rise)
        fruit.hold(pieces=[lower])
        self.show_changes()
        self.move_knife_to(blade_pose=above)
        self.glide(
            body_name=SceneName.KNIFE,
            position=above.edge,
            quaternion=above.quaternion(),
            speed=self.strike_speed,
        )
        self.pieces_cut = frozenset({lower.body_name})
        self.glide(
            body_name=SceneName.KNIFE,
            position=np.array([*middle[:2], top - self.pit_bite]),
            quaternion=above.quaternion(),
            speed=self.strike_speed,
        )
        before = set(fruit.pieces)
        pit = fruit.separate(piece=lower, material=FruitMaterial.PIT)
        self.pieces_cut = frozenset()
        emptied = next(
            piece for piece in fruit.pieces if piece not in before and piece is not pit
        )
        fruit.grip(pieces=[pit])
        self.show_changes()
        self.knife_arm.carried = [
            HeldBody(
                body_name=pit.body_name,
                tip_in_body=np.linalg.inv(
                    self.simulation.led_body_pose(
                        body_name=pit.body_name
                    ).transformation()
                )
                @ self.robot.tip_pose(arm=self.knife_arm),
            )
        ]
        self.twist_pit_loose(pit=pit, along_edge=above.along_edge)
        self.glide(
            body_name=SceneName.KNIFE,
            position=above.edge,
            quaternion=above.quaternion(),
            speed=self.strike_speed,
        )
        lowest = (
            fruit.pose_of(piece=pit).to_world(points=pit.outline.vertices)[:, 2].min()
        )
        across = self.pit_place - self.simulation.centre_of_mass(
            body_name=pit.body_name
        )
        across[2] = 0.0
        down = np.array([0.0, 0.0, self.board_size[2] + self.drop_height - lowest])
        for position in (above.edge + across, above.edge + across + down):
            self.glide(
                body_name=SceneName.KNIFE,
                position=position,
                quaternion=above.quaternion(),
                speed=self.strike_speed,
            )
        fruit.release(
            pieces=[piece for piece in fruit.pieces if fruit.is_held(piece=piece)]
        )
        self.show_changes()
        self.knife_arm.carried = []
        self.bring_knife_back()
        return emptied

    def twist_pit_loose(self, *, pit: FruitPiece, along_edge: np.ndarray) -> None:
        """
        Turn the knife by :attr:`twist_angle` and back over :attr:`twist_duration`,
        about the line along its edge through the pit's centre of mass, the way that
        lifts the knife arm's wrist, so the pit on its blade turns in its hollow in the
        flesh while the arm keeps clear of the table.

        :param pit: The pit, on the knife's blade.
        :param along_edge: The direction of the knife's edge, in the scene.
        """
        arm = self.knife_arm
        axis = along_edge / np.linalg.norm(along_edge)
        centre = self.simulation.centre_of_mass(body_name=pit.body_name)
        (wrist,) = self.robot.link_poses(
            arm=arm, bodies=[arm.kinematics.arm.active_connections[-1].child]
        )
        lifting = np.sign(np.cross(axis, wrist.position - centre)[2]) or 1.0
        steps = max(1, round(self.twist_duration / self.simulation.time_step))
        self.turn_tip(
            arm=arm,
            centre=centre,
            axis=axis,
            angles=lifting
            * self.twist_angle
            * np.sin(np.pi * np.arange(1, steps + 1) / steps),
        )


# %% entry point


if __name__ == "__main__":
    TracyPitRemovalDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado, open it and take the pit out."
    )
