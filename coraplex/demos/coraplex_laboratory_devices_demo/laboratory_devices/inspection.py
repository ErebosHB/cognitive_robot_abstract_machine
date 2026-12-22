"""
A laboratory device's scene simulated in MuJoCo: in real time while MuJoCo's viewer is
open, or for a set time without a viewer.
"""

from __future__ import annotations

import logging
import time
from dataclasses import dataclass, field
from datetime import timedelta

import mujoco
from semantic_digital_twin.adapters.multi_sim import MujocoEquality, MujocoSim
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.world_entity import PositionServo

from laboratory_devices.scene import DeviceScene

logger = logging.getLogger(__name__)

# %% the inspection


@dataclass(kw_only=True)
class DeviceInspection:
    """
    Simulates a device's scene: in real time until MuJoCo's viewer is closed, or,
    without a viewer, for :attr:`headless_duration`.
    """

    scene: DeviceScene
    """
    The scene of the device to inspect.
    """

    headless: bool = False
    """
    Whether the scene is simulated without a viewer.
    """

    headless_duration: timedelta = field(default_factory=lambda: timedelta(seconds=1))
    """
    How long the scene is simulated without a viewer.
    """

    frame_duration: timedelta = field(default_factory=lambda: timedelta(seconds=1 / 60))
    """
    How much time the viewer shows the scene advance between two of its pictures.
    """

    step_size: float = 0.0005
    """
    The time of one step of the physics, in seconds.
    """

    integrator: mujoco.mjtIntegrator = mujoco.mjtIntegrator.mjINT_IMPLICITFAST
    """
    The integrator of the physics, one that takes the servos' damping into its step so
    that the smallest parts of a device stay still under them.
    """

    def run(self) -> World:
        """
        :return: The world of the scene, in the state the simulation left it in.
        """
        world = self.scene.build_world()
        simulation = self.simulation_of(world=world)
        self._report_controls(world=world)
        simulation.start_stepped_simulation()
        if self.headless:
            simulation.step_simulation(duration=self.headless_duration)
        else:
            self._simulate_while_the_viewer_is_open(simulation=simulation)
        simulation.stop_simulation()
        return world

    def simulation_of(self, *, world: World) -> MujocoSim:
        """
        :param world: The world of the scene.
        :return: The physics of the world, with a viewer unless :attr:`headless`, not
            yet started.
        """
        return MujocoSim(
            world=world,
            headless=self.headless,
            step_size=self.step_size,
            integrator=self.integrator,
        )

    def _simulate_while_the_viewer_is_open(self, *, simulation: MujocoSim) -> None:
        """
        Advance the simulation one frame at a time, as fast as the clock goes, until the
        viewer is closed.
        """
        next_frame = time.monotonic()
        while simulation.simulator.renderer.is_running():
            simulation.step_simulation(duration=self.frame_duration)
            next_frame += self.frame_duration.total_seconds()
            time.sleep(max(0.0, next_frame - time.monotonic()))

    def _report_controls(self, *, world: World) -> None:
        """
        Log which control slider moves which joint, and which weld holds which loose
        part.
        """
        logger.info(
            "%s: control sliders %s; welds of the loose parts %s",
            self.scene.device.command_line_name,
            [
                actuator.name.name
                for actuator in world.actuators
                if isinstance(actuator, PositionServo)
            ],
            [
                equality.name
                for equality in world.simulator_additional_properties
                if isinstance(equality, MujocoEquality)
            ],
        )
