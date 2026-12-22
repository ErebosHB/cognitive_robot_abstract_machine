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
from semantic_digital_twin.adapters.multi_sim import (
    GeomVisibilityAndCollisionType,
    MujocoEquality,
    MujocoSim,
)
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.world_entity import PositionServo

from laboratory_devices.scene import DeviceScene, SeatedPiece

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

    world_sync_rate_hz: float = 10.0
    """
    How often per second of wall-clock time the viewer's simulation copies MuJoCo's
    poses back into the world.

    A copy of the 96 free tips of a rack takes 17 ms, more than a frame, so copying
    after every step would slow the viewer twenty-fold.
    """

    camera_elevation_degrees: float = -10.0
    """
    How steeply the viewer looks down on the device when it opens.

    The mouse pulls a part in the plane of the picture, so a nearly level view pulls a
    probe straight up out of its holder; from MuJoCo's -45 the pull slants by 45
    degrees, and the probe jams as a real one would.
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
            self._simulate_while_the_viewer_is_open(
                simulation=simulation,
                seated_pieces=self.scene.seated_pieces(world=world),
            )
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
            solver=self.scene.device.constraint_solver,
        )

    def _simulate_while_the_viewer_is_open(
        self, *, simulation: MujocoSim, seated_pieces: list[SeatedPiece]
    ) -> None:
        """
        Advance the simulation one frame at a time, as fast as the clock goes, until the
        viewer is closed, and give each seated piece its contacts once the viewer
        releases its weld.

        :param seated_pieces: The pieces that touch nothing while their welds hold them.
        """
        simulation.synchronizer.sync_rate_hz = self.world_sync_rate_hz
        viewer = simulation.simulator.renderer
        with viewer.lock():
            viewer.cam.elevation = self.camera_elevation_degrees
            watch = (
                SeatedPieceWatch(model=viewer.m, seated_pieces=seated_pieces)
                if seated_pieces
                else None
            )
        next_frame = time.monotonic()
        while viewer.is_running():
            simulation.step_simulation(duration=self.frame_duration)
            if watch is not None:
                with viewer.lock():
                    watch.give_released_pieces_their_contacts(data=viewer.d)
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


# %% the seated pieces


@dataclass(kw_only=True)
class SeatedPieceWatch:
    """
    Watches the welds of seated pieces that touch nothing, and gives each its contacts
    once its weld is released.
    """

    model: mujoco.MjModel
    """
    The physics' model, whose contact categories are changed.
    """

    seated_pieces: list[SeatedPiece]
    """
    The pieces whose welds are watched.
    """

    _waiting: dict[int, tuple[list[int], list[int], SeatedPiece]] = field(init=False)
    """
    For each weld not yet released, by its index: the piece's bodies, their collision
    geoms and the piece.
    """

    def __post_init__(self) -> None:
        """
        Look up each piece's weld, bodies and collision geoms in :attr:`model`.
        """
        self._waiting = {}
        for piece in self.seated_pieces:
            weld = mujoco.mj_name2id(
                self.model, mujoco.mjtObj.mjOBJ_EQUALITY, piece.weld_name
            )
            bodies = [self.model.body(name) for name in piece.body_names]
            geoms = [
                geom
                for body in bodies
                for geom in range(body.geomadr[0], body.geomadr[0] + body.geomnum[0])
                if self.model.geom_group[geom]
                != GeomVisibilityAndCollisionType.ONLY_VISIBLE
            ]
            self._waiting[weld] = ([body.id for body in bodies], geoms, piece)

    def give_released_pieces_their_contacts(self, *, data: mujoco.MjData) -> None:
        """
        Give each piece whose weld is no longer active the contacts it takes up once
        released, on its bodies, which MuJoCo checks first, and on their collision
        geoms. The piece keeps them if the weld holds it again.

        :param data: The physics' state, whose welds are read.
        """
        released = [weld for weld in self._waiting if not data.eq_active[weld]]
        for weld in released:
            bodies, geoms, piece = self._waiting.pop(weld)
            for body in bodies:
                self.model.body_contype[body] = int(piece.category)
                self.model.body_conaffinity[body] = int(piece.affinity)
            for geom in geoms:
                self.model.geom_contype[geom] = int(piece.category)
                self.model.geom_conaffinity[geom] = int(piece.affinity)
