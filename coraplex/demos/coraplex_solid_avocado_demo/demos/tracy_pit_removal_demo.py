"""
Tracy halves the solid avocado with both hands, opens it, and takes the pit out of the
lower half with the knife: it strikes the blade into the pit, twists it free and sets it
down at the edge of the board.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from fruit.cutting import FruitPart
from fruit.fruit_material import FruitMaterial
from fruit.knife_strokes import BladePose

from demos.robot_in_scene import HeldBody
from demos.studio import SceneName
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

    def take_pit_out(self) -> None:
        """
        Hold the lower half in place, strike the knife's edge into its pit, twist the
        knife until the pit comes free, lift it out on the blade, lower it to
        :attr:`drop_height` above :attr:`pit_place`, let it go and bring the knife back.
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
        )
        fruit.hold(pieces=[lower])
        self.show_changes()
        self.move_knife_to(blade_pose=above)
        self.glide(
            body_name=SceneName.KNIFE,
            position=np.array([*middle[:2], top - self.pit_bite]),
            quaternion=above.quaternion(),
            speed=self.strike_speed,
        )
        pit = fruit.separate(piece=lower, material=FruitMaterial.PIT)
        fruit.grip(pieces=[pit])
        self.show_changes()
        self.knife_arm.carried = HeldBody(
            body_name=pit.body_name,
            tip_in_body=np.linalg.inv(
                self.simulation.led_body_pose(body_name=pit.body_name).transformation()
            )
            @ self.robot.tip_pose(arm=self.knife_arm),
        )
        self.twist_hand(arm=self.knife_arm)
        self.move_knife_to(blade_pose=above)
        lowest = (
            fruit.pose_of(piece=pit).to_world(points=pit.outline.vertices)[:, 2].min()
        )
        offset = self.pit_place - self.simulation.centre_of_mass(
            body_name=pit.body_name
        )
        offset[2] = self.board_size[2] + self.drop_height - lowest
        self.move_knife_to(
            blade_pose=BladePose(
                edge=above.edge + offset,
                along_edge=above.along_edge,
                into_blade=above.into_blade,
            )
        )
        fruit.release(
            pieces=[piece for piece in fruit.pieces if fruit.is_held(piece=piece)]
        )
        self.show_changes()
        self.knife_arm.carried = None
        self.bring_knife_back()


# %% entry point


if __name__ == "__main__":
    TracyPitRemovalDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado, open it and take the pit out."
    )
