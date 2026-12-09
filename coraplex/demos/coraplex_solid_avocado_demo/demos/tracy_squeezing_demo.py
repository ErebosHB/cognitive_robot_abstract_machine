"""
Tracy squeezes the whole solid avocado gently between the fingertips of its left hand
and the board, reads its firmness off how far the fingertips sink in, and tells how ripe
it is.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from demos.tracy_cutting_demo import TracyCuttingDemonstration
from demos.tracy_demonstration import LeftHandTouchDemonstration

# %% what a fingertip feels


@dataclass(kw_only=True)
class FingertipReading:
    """
    What one fingertip of Tracy's left hand felt when a squeeze ended.
    """

    force: float
    """
    The force the fingertip pressed the avocado with, in newtons.
    """

    travel: float
    """
    How far the hand had gone down since the fingertip first touched the avocado, in
    metres.
    """

    def firmness(self, *, press_depth: float) -> float:
        """
        :param press_depth: How far in metres the standard press goes into the fruit.
        :return: The firmness the reading gives, in newtons: the force the fingertip
            would reach pressed that far in, the fruit giving evenly.
        """
        return self.force * press_depth / self.travel


# %% the demonstration


@dataclass(kw_only=True)
class TracySqueezingDemonstration(
    LeftHandTouchDemonstration, TracyCuttingDemonstration
):
    """
    Tracy brings its left hand down onto the avocado, squeezes it gently against the
    board with its fingertips, reads its firmness off the squeeze and lifts its hand
    away.
    """

    squeeze_force: float = 5.0
    """
    The force in newtons Tracy's left fingertips together press the avocado with when
    the squeeze ends: a gentle squeeze.
    """

    squeeze_speed: float = 0.001
    """
    How fast the left hand goes down while it squeezes, in metres per second.
    """

    squeeze_limit: float = 0.02
    """
    The farthest the left hand goes down while it squeezes, in metres.
    """

    squeeze_readings: list[FingertipReading] = field(init=False)
    """
    What each fingertip that touched the avocado felt at the end of the squeeze.
    """

    def run(self) -> None:
        """
        Plan Tracy's motions, squeeze the avocado with the left hand and read its
        firmness; see :meth:`TracyCuttingDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.bring_hand_onto_avocado()
            self.squeeze_readings = self.squeeze(force=self.squeeze_force)
            self.move_hand_to(
                point=self.pressing_point + np.array([0.0, 0.0, self.lift_height])
            )
            self.park_holding_arm()
            self.simulate(duration=self.rest_duration)

    def estimated_firmness(self) -> float:
        """
        :return: The firmness Tracy read off its squeeze, in newtons: the mean of what
            the fingertips that touched the avocado read.
        """
        press_depth = self.texture.press_depth
        return float(
            np.mean(
                [
                    reading.firmness(press_depth=press_depth)
                    for reading in self.squeeze_readings
                ]
            )
        )

    def squeeze(self, *, force: float) -> list[FingertipReading]:
        """
        Bring the left hand straight down at :attr:`squeeze_speed` until its fingertips
        together press the avocado with a force, or it has gone :attr:`squeeze_limit`.

        :param force: The force, in newtons.
        :return: What each fingertip that touched the avocado felt at the end.
        """
        arm = self.holding_arm
        start = self.robot.tip_pose(arm=arm)
        step_length = self.squeeze_speed * self.simulation.time_step
        touched_at: dict[str, float] = {}
        travel = 0.0
        forces: dict[str, float] = {}
        while sum(forces.values()) < force and travel < self.squeeze_limit:
            travel += step_length
            tip_pose = start.copy()
            tip_pose[2, 3] -= travel
            self.robot.reach(arm=arm, simulation=self.simulation, tip_pose=tip_pose)
            self.step()
            forces = self.touching_link_forces()
            for name in forces:
                touched_at.setdefault(name, travel)
        return [
            FingertipReading(force=pressing, travel=travel - touched_at[name])
            for name, pressing in forces.items()
            if travel > touched_at[name]
        ]

    def texture_report(self) -> str:
        """
        Add what Tracy read off its squeeze; see
        :meth:`SolidAvocadoDemonstration.texture_report`.
        """
        firmness = self.estimated_firmness()
        ripeness = self.texture.ripeness(firmness=firmness)
        return (
            f"{super().texture_report()} Tracy read a firmness of {firmness:.0f} N off "
            f"its squeeze: {ripeness.stage.name}."
        )


# %% entry point


if __name__ == "__main__":
    TracySqueezingDemonstration.run_from_command_line(
        description="Let Tracy squeeze a solid avocado and tell how ripe it is."
    )
