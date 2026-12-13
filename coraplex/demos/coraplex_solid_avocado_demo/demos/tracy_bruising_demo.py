"""
Tracy grips an overripe solid avocado too hard with its left hand, halves it and opens
it, and the bruises its grip left show brown on the cut faces.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from demos.tracy_demonstration import LeftHandTouchDemonstration
from demos.tracy_opening_demo import TracyOpeningDemonstration

# %% the demonstration


@dataclass(kw_only=True)
class TracyBruisingDemonstration(LeftHandTouchDemonstration, TracyOpeningDemonstration):
    """
    Tracy grips an overripe avocado from both sides with its left gripper as hard as the
    gripper grips, where the knife will cut, lets go, halves the avocado with both hands
    and opens it.
    """

    firmness: float | None = 7.0
    """
    How firm the avocado is, in newtons: overripe; see
    :attr:`SolidAvocadoDemonstration.firmness`.
    """

    grip_force: float = 235.0
    """
    The force in newtons each pad of Tracy's left gripper presses the avocado with when
    the grip ends: the most a Robotiq 2F-85 grips with.
    """

    knuckle_speed: float = 0.4
    """
    How fast the knuckles of the left gripper turn while it grips, in radians per
    second.
    """

    grip_forces: dict[str, float] = field(init=False)
    """
    The force each link of the left gripper pressed the avocado with when the grip
    ended, in newtons, by the link's name.
    """

    def run(self) -> None:
        """
        Plan Tracy's motions, grip the avocado too hard, halve it and open it; see
        :meth:`TracyOpeningDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.grip_too_hard()
            self.park_holding_arm()
            self.halve_with_both_hands()
            self.open_avocado()
            self.simulate(duration=self.rest_duration)

    def grip_too_hard(self) -> None:
        """
        Bring the open left gripper over the avocado and slide it straight down round
        it, its fingers closing level along y in the plane the knife will cut, close it,
        its links but the pads passing through the avocado, until both pads press with
        :attr:`grip_force` or it is closed, open it again and lift it.
        """
        circuit = self.halving.circuit(demonstration=self, fruit_pose=self.whole_fruit)
        above = circuit.centre + np.array([0.0, 0.0, self.lift_height])
        self.turn_gripper(closure=0.0)
        self.move_tip_to(
            arm=self.holding_arm,
            tip_pose=self.downward_hand_pose(
                point=above, closing_direction=np.array([0.0, 1.0, 0.0])
            ),
        )
        self.slide_hand_to(point=circuit.centre)
        self.pieces_closed_on = frozenset(
            piece.body_name for piece in self.fruit.pieces
        )
        self.grip_forces = self.close_gripper_until(force=self.grip_force)
        self.turn_gripper(closure=0.0)
        self.pieces_closed_on = frozenset()
        self.move_hand_to(point=above)

    def close_gripper_until(self, *, force: float) -> dict[str, float]:
        """
        Turn the knuckles of the left gripper closed at :attr:`knuckle_speed` until each
        of its pads presses the avocado with a force, or it is closed.

        :param force: The force, in newtons.
        :return: The force each link of the gripper presses the avocado with then, in
            newtons, by the link's name.
        """
        arm = self.holding_arm
        end_effector = arm.kinematics.arm.end_effector
        knuckle = end_effector.knuckle_joint
        pads = [end_effector.thumb.tip.name.name, end_effector.finger.tip.name.name]
        closed = knuckle.dof.limits.upper.position
        closure = knuckle.position
        forces: dict[str, float] = {}
        while min(forces.get(pad, 0.0) for pad in pads) < force and closure < closed:
            closure = min(
                closed, closure + self.knuckle_speed * self.simulation.time_step
            )
            self.robot.close_gripper(
                arm=arm, closure=closure, simulation=self.simulation
            )
            self.step()
            forces = self.touching_link_forces()
        return forces


# %% entry point


if __name__ == "__main__":
    TracyBruisingDemonstration.run_from_command_line(
        description="Let Tracy grip an overripe solid avocado too hard, halve it and "
        "open it, showing the bruises on the cut faces."
    )
