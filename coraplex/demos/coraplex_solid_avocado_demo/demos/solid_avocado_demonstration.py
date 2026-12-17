"""
What every demonstration with the solid avocado shares: the scene, a knife led by hand,
the viewer, halving the avocado round its pit and laying pieces aside.
"""

from __future__ import annotations

import argparse
import time
from abc import ABC, abstractmethod
from contextlib import ExitStack, contextmanager
from dataclasses import dataclass, field

import manifold3d
import numpy as np
from fruit.appearance import AvocadoAppearance
from fruit.cutting import (
    BodyPose,
    CuttableFruit,
    CuttingPlane,
    FruitPiece,
    KnifeBlade,
)
from fruit.fruit_material import FruitMaterial
from fruit.knife_strokes import BladePose, KnifeStroke, StrokeAroundPit
from fruit.random_pit import RandomPit
from fruit.resistance import CuttingResistance, MaterialResistance
from fruit.simulation import FruitSimulation, SimulationViewer
from fruit.texture import AvocadoTexture, FruitTexture
from integrations.fruit_world import FruitWorld
from scipy.spatial.transform import Rotation
from typing_extensions import Iterator, Self

from demos.exceptions import FruitNotCut
from demos.mujoco_studio import MuJoCoStudio
from demos.studio import (
    LedTool,
    SceneName,
    Studio,
    StudioBox,
    StudioMaterial,
    StudioScene,
    StudioShape,
)

# %% what a stroke cuts off


@dataclass(kw_only=True)
class CutOff:
    """
    A piece a stroke has cut off, with the way its cut face looks.
    """

    piece: FruitPiece
    """
    The piece.
    """

    face_normal: np.ndarray
    """
    The direction its cut face looks in, in the frame of its body.
    """

    on_normal_side: bool
    """
    Whether it lies on the side of the blade's plane its normal points to.
    """


# %% the demonstration


@dataclass(kw_only=True)
class SolidAvocadoDemonstration(ABC):
    """
    A knife led by hand works on the solid avocado above a cutting board.
    """

    studio: Studio = field(default_factory=MuJoCoStudio)
    """
    Builds the scene in the simulator the demonstration runs in.
    """

    headless: bool = False
    """
    Whether to run without a viewer.
    """

    playback_speed: float = 1.0
    """
    Simulated seconds the viewer shows per second.
    """

    paced: bool = False
    """
    Whether a run without a viewer keeps to :attr:`playback_speed` as well, for a viewer
    following it from elsewhere, such as cramera.
    """

    drawing_interval: float = 1.0 / 60.0
    """
    Playback time between two drawings of the viewer, in seconds, as often as a screen
    shows a new picture.
    """

    prepares_cuts: bool = False
    """
    Whether what a begun cut will make is worked out in another process while the blade
    goes on, so a cut pauses the run only for adding the pieces' bodies.
    """

    board_size: tuple[float, float, float] = (0.40, 0.28, 0.02)
    """
    Length, width and thickness of the cutting board, in metres.
    """

    blade_size: tuple[float, float, float] = (0.20, 0.04, 0.0015)
    """
    Length of the cutting edge, height and thickness of the blade, in metres.
    """

    stroke_speed: float = 0.05
    """
    Fastest speed of the knife through the fruit, in metres per second.
    """

    cutting_power: float = 2.0
    """
    The most power the knife puts into cutting, in watts: it goes through the fruit no
    faster than this over the force the fruit's material puts up against it.
    """

    slowest_stroke_speed: float = 0.005
    """
    Slowest speed of the knife through the fruit, however hard it is, in metres per
    second.
    """

    stroke_acceleration: float = 0.5
    """
    How fast the knife's speed through the fruit changes, in metres per second squared.
    """

    stroke_clearance: float = 0.03
    """
    Distance from the fruit at which a stroke starts, in metres.
    """

    stroke_overshoot: float = 0.002
    """
    Distance a downward stroke goes past what it cuts, in metres.
    """

    pit_clearance: float = 0.0003
    """
    Distance the cutting edge keeps from the pit, in metres.
    """

    overturn: float = 0.3
    """
    Angle past a full turn the knife goes round an outline, in radians.
    """

    lift_height: float = 0.03
    """
    Height above its way at which a piece laid aside is carried, in metres.
    """

    drop_height: float = 0.001
    """
    Height above the board at which a piece laid aside is let go, in metres.
    """

    lay_aside_duration: float = 1.5
    """
    Time laying a piece aside takes, in seconds.
    """

    rest_duration: float = 0.6
    """
    Time the pieces are left to come to rest, in seconds.
    """

    linger_duration: float = 3.0
    """
    Time the viewer stays open after the last step, in seconds.
    """

    viewer_poll_interval: float = 0.01
    """
    Time between draws of the viewer while it stays open after the last step, in
    seconds.
    """

    tool_speed: float = 0.1
    """
    Speed of a tool moving through the air, in metres per second.
    """

    knife_lift: float = 0.3
    """
    Height the knife is lifted out of the way, in metres.
    """

    halving: StrokeAroundPit = field(
        default_factory=lambda: StrokeAroundPit(
            through=np.array([0.003, 0.002, 0.0485]),
            across_blade=np.array([-1.0, 0.0, 0.0]),
            approach=np.array([0.0, -1.0, 0.0]),
        )
    )
    """
    The stroke that halves the avocado, in a level plane through the pit's middle.
    """

    upper_half_set_aside: np.ndarray = field(
        default_factory=lambda: np.array([0.0, 0.09, 0.0])
    )
    """
    How far the upper half is laid aside, in metres.
    """

    pit_place: np.ndarray = field(default_factory=lambda: np.array([0.165, 0.0, 0.0]))
    """
    Where on the board the pit is laid, in metres; only the horizontal part counts.
    """

    random_pit: RandomPit | None = field(default_factory=RandomPit)
    """
    How the pit is varied at random; None keeps the model's own pit.
    """

    pit_seed: int | None = None
    """
    The seed of the avocado's pit, ripeness and look; None draws one, kept here.
    """

    texture: AvocadoTexture | None = field(default_factory=AvocadoTexture)
    """
    How the avocado's texture follows its ripeness; None for an avocado that resists no
    tool, sticks nowhere and bruises nowhere.
    """

    firmness: float | None = None
    """
    Firmness of the avocado, in newtons; None draws one from :attr:`pit_seed`.
    """

    appearance: AvocadoAppearance | None = field(default_factory=AvocadoAppearance)
    """
    How the avocado looks; None gives each part one plain colour.
    """

    tools_push_pieces: bool = True
    """
    Whether the tools push the free pieces back with the force those put up.
    """

    fruit_world: FruitWorld | None = field(default_factory=FruitWorld)
    """
    The pieces as a semantic digital twin world kept in step with the simulation; None
    keeps none.
    """

    world_update_interval: float = 0.05
    """
    Simulated time between updates of :attr:`fruit_world`, in seconds.
    """

    camera_target: tuple[float, float, float] = (0.0, 0.0, 0.05)
    """
    The point the viewer's camera looks at, in metres.
    """

    scene: StudioScene = field(init=False)
    """
    The scene, as the studio built it.
    """

    simulation: FruitSimulation = field(init=False)
    """
    The simulation of the scene.
    """

    fruit: CuttableFruit = field(init=False)
    """
    The avocado.
    """

    blade: KnifeBlade = field(init=False)
    """
    The knife's blade.
    """

    resistances: list[MaterialResistance] = field(init=False, default_factory=list)
    """
    The forces the avocado's material puts up against the tools.
    """

    largest_tool_forces: list[float] = field(init=False, default_factory=list)
    """
    The largest force each of :attr:`resistances` has put up so far, in newtons.
    """

    cutting_speed: float = field(init=False, default=0.0)
    """
    How fast the knife goes through the fruit now, in metres per second, as
    :meth:`adjust_cutting_speed` leaves it.
    """

    viewer: SimulationViewer | None = field(init=False, default=None)
    """
    The viewer, if one is open.
    """

    simulated_time: float = field(init=False, default=0.0)
    """
    Time simulated so far, in seconds.
    """

    playback_start: float = field(init=False, default=0.0)
    """
    Wall-clock time at which the playback started, in seconds, moved on by the time the
    run fell more than :attr:`drawing_interval` behind it.
    """

    world_updated_at: float = field(init=False, default=-np.inf)
    """
    Simulated time of the last update of :attr:`fruit_world`, in seconds.
    """

    drawn_at: float = field(init=False, default=-np.inf)
    """
    Playback time of the last drawing of the viewer, simulated time over
    :attr:`playback_speed`, in seconds.
    """

    whole_fruit: BodyPose = field(init=False)
    """
    The pose of the whole avocado at rest, the frame the strokes are given in.
    """

    pieces_cut: frozenset[str] = field(init=False, default_factory=frozenset)
    """
    The names of the bodies of the pieces the knife is cutting or striking into now,
    which it passes through.
    """

    passing: dict[str, frozenset[str]] = field(init=False, default_factory=dict)
    """
    The names of the pieces' bodies each led body touching the fruit passes through, by
    its name: those :meth:`pieces_let_through` lets it pass through, and those it has
    reached into since without coming clear of them.
    """

    known_pieces: frozenset[str] = field(init=False, default_factory=frozenset)
    """
    The names of the pieces' bodies when :attr:`passing` was last brought up to date.
    """

    def __post_init__(self) -> None:
        """
        Draw the seed if none is given, and build the scene: the avocado in the studio
        on or above the board, what else the demonstration needs, and the knife above it
        all.
        """
        if self.pit_seed is None:
            self.pit_seed = int(np.random.default_rng().integers(2**31))
        self.scene = StudioScene(
            avocado_pose=self.avocado_placement(),
            shapes=self.fixed_shapes(),
            tools=self.led_tools(),
            pit_seed=self.pit_seed,
            random_pit=self.random_pit,
            floor_height=self.floor_height(),
        )
        self.simulation = self.studio.build(scene=self.scene)
        self.fruit = CuttableFruit(
            simulation=self.simulation,
            body_name=SceneName.AVOCADO,
            holders=self.holders(),
            texture=self.fruit_texture(),
            appearance=self.appearance,
            prepares_cuts=self.prepares_cuts,
        )
        self.blade = KnifeBlade(
            site_name=SceneName.BLADE_EDGE, edge_length=self.blade_size[0]
        )
        self.resistances = self.material_resistances()
        self.largest_tool_forces = [0.0 for _ in self.resistances]
        self.cutting_speed = self.stroke_speed

    @classmethod
    def from_command_line(
        cls, *, description: str, arguments: list[str] | None
    ) -> Self:
        """
        :param description: What the demonstration does, for the command line's help.
        :param arguments: The command line's options; None for those Python was started
            with.
        :return: The demonstration with those options, built and not run yet.
        """
        parser = argparse.ArgumentParser(description=description)
        parser.add_argument(
            "--headless", action="store_true", help="run without a viewer"
        )
        parser.add_argument(
            "--speed",
            type=float,
            default=1.0,
            help="simulated seconds shown per second; 1 is real time, 0.5 half speed",
        )
        parser.add_argument(
            "--seed",
            type=int,
            default=None,
            help="the seed of the avocado's pit, ripeness and look",
        )
        parser.add_argument(
            "--firmness",
            type=float,
            default=None,
            help="how firm the avocado is in newtons, from 200 (hard) to 7 (overripe)",
        )
        parser.add_argument(
            "--prepare-cuts",
            action=argparse.BooleanOptionalAction,
            default=True,
            help="work out each begun cut in another process while the knife goes "
            "through, so a cut pauses the run only for adding the pieces' bodies",
        )
        options = parser.parse_args(arguments)
        return cls(
            headless=options.headless,
            playback_speed=options.speed,
            pit_seed=options.seed,
            firmness=options.firmness,
            prepares_cuts=options.prepare_cuts,
        )

    @classmethod
    def run_from_command_line(cls, *, description: str) -> None:
        """
        Build the demonstration with the options Python was started with, run it, and
        print the seed and what the avocado's material put up against the tools.

        :param description: What the demonstration does, for the command line's help.
        """
        demonstration = cls.from_command_line(description=description, arguments=None)
        demonstration.run()
        print(f"The avocado came from seed {demonstration.pit_seed}.")
        print(demonstration.texture_report())

    @abstractmethod
    def run(self) -> None:
        """
        Make the demonstration's steps, shown in the viewer unless :attr:`headless`.
        """

    @contextmanager
    def shown(self) -> Iterator[None]:
        """
        Show the scene and let the avocado come to rest, then keep the viewer open for
        :attr:`linger_duration` after the steps made inside, closing it in the end.
        """
        with ExitStack() as closing:
            closing.callback(self.close_viewer)
            closing.callback(self.fruit.close)
            if not self.headless:
                self.viewer = self.simulation.open_viewer(
                    camera_target=np.array(self.camera_target)
                )
            self.playback_start = time.time()
            self.simulate(duration=self.rest_duration)
            self.whole_fruit = self.fruit.pose_of(piece=self.fruit.pieces[0])
            yield
            self.update_fruit_world()
            closing_time = time.time() + self.linger_duration
            while (
                self.viewer is not None
                and self.viewer.is_open()
                and time.time() < closing_time
            ):
                self.viewer.draw()
                time.sleep(self.viewer_poll_interval)

    # %% the scene

    def fruit_texture(self) -> FruitTexture | None:
        """
        :return: The avocado's texture, as firm as :attr:`firmness`, varied by
            :attr:`pit_seed`; None without a :attr:`texture`.
        """
        if self.texture is None:
            return None
        if self.firmness is None:
            return FruitTexture.random(texture=self.texture, seed=self.pit_seed)
        return FruitTexture(
            texture=self.texture, firmness=self.firmness, seed=self.pit_seed
        )

    def texture_report(self) -> str:
        """
        :return: How firm and ripe the avocado was, the largest force its material put
            up against each tool, and how many places it was bruised in.
        """
        texture = self.fruit.texture
        if texture is None:
            return "The avocado had no particular ripeness."
        forces = ", ".join(
            f"{force:.1f} N against the {resistance.tool_body}"
            for resistance, force in zip(self.resistances, self.largest_tool_forces)
        )
        return (
            f"The avocado was {texture.firmness:.0f} N firm "
            f"({texture.ripeness.stage.name.lower()}); its material put up at most "
            f"{forces}, and was bruised in {len(self.fruit.bruises)} places."
        )

    def material_resistances(self) -> list[MaterialResistance]:
        """
        :return: The forces the avocado's material puts up against the tools of the
            scene: against the knife's blade.
        """
        return [
            CuttingResistance(
                fruit=self.fruit,
                tool_body=SceneName.KNIFE,
                blade=self.blade,
                pushes_pieces=self.tools_push_pieces,
            )
        ]

    @abstractmethod
    def avocado_placement(self) -> BodyPose:
        """
        :return: Where the whole avocado's body starts, its frame's origin at the base
            and its z axis along the long axis to the stem; at rest.
        """

    def fixed_shapes(self) -> list[StudioShape]:
        """
        :return: The shapes fixed in the world: the cutting board.
        """
        length, width, thickness = self.board_size
        return [
            StudioBox(
                name=SceneName.BOARD,
                half_size=(length / 2, width / 2, thickness / 2),
                centre=(0.0, 0.0, thickness / 2),
                material=StudioMaterial.WOOD,
                friction=(0.9, 0.01, 0.001),
            )
        ]

    def led_tools(self) -> list[LedTool]:
        """
        :return: The tools led by hand: the knife, far above the board.
        """
        edge_length, height, blade_thickness = self.blade_size
        return [
            LedTool(
                name=SceneName.KNIFE,
                position=(0.0, 0.0, 1.0),
                site_names=[SceneName.BLADE_EDGE],
                shapes=[
                    StudioBox(
                        name=SceneName.BLADE,
                        half_size=(edge_length / 2, height / 2, blade_thickness / 2),
                        centre=(0.0, height / 2, 0.0),
                        material=StudioMaterial.STEEL,
                        collides=False,
                    ),
                    StudioBox(
                        name=SceneName.HANDLE,
                        half_size=(0.055, 0.012, 0.009),
                        centre=(-edge_length / 2 - 0.055, height - 0.012, 0.0),
                        material=StudioMaterial.HANDLE,
                        collides=False,
                    ),
                ],
            )
        ]

    def floor_height(self) -> float:
        """
        :return: The height the floor lies at, in metres: the board's underside, as
            the board lies on the floor by default.
        """
        return 0.0

    def holders(self) -> list[manifold3d.Manifold]:
        """
        :return: The solids in the world that hold the pieces reaching into them in
            place; none by default.
        """
        return []

    # %% moving tools

    def glide(
        self,
        *,
        body_name: str,
        position: np.ndarray,
        quaternion: np.ndarray,
        speed: float,
    ) -> None:
        """
        Move a body led by hand in a straight line into a pose, turning it on the way.

        :param body_name: The name of the body.
        :param position: Where its frame goes, in the world, in metres.
        :param quaternion: Its orientation there, scalar first.
        :param speed: How fast it moves, in metres per second.
        """
        start_pose = self.simulation.led_body_pose(body_name=body_name)
        start = start_pose.position
        start_rotation = Rotation.from_quat(start_pose.quaternion, scalar_first=True)
        turn = (
            Rotation.from_quat(quaternion, scalar_first=True) * start_rotation.inv()
        ).as_rotvec()
        distance = float(np.linalg.norm(position - start))
        steps = max(1, round(distance / speed / self.simulation.time_step))
        for step in range(1, steps + 1):
            progress = step / steps
            self.simulation.move_led_body(
                body_name=body_name,
                position=start + progress * (position - start),
                quaternion=(
                    Rotation.from_rotvec(progress * turn) * start_rotation
                ).as_quat(scalar_first=True),
            )
            self.step()

    def put_knife_away(self) -> None:
        """
        Lift the knife straight up out of the way.
        """
        knife = self.simulation.led_body_pose(body_name=SceneName.KNIFE)
        self.glide(
            body_name=SceneName.KNIFE,
            position=knife.position + np.array([0.0, 0.0, self.knife_lift]),
            quaternion=knife.quaternion,
            speed=self.tool_speed,
        )

    # %% the viewer

    def show_changes(self) -> None:
        """
        Show the viewer, if one is open, the scene as it is after a change.
        """
        if self.viewer is not None:
            self.viewer.show_changes()

    def close_viewer(self) -> None:
        """
        Close the viewer, if one is open.
        """
        if self.viewer is not None:
            self.viewer.close()

    # %% simulating

    def step(self) -> None:
        """
        Advance the simulation by one step, the tools passing through the pieces of
        :meth:`update_passing` against the avocado's forces, which the knife's speed
        follows, let go of pulled-apart pieces, record bruises, update
        :attr:`fruit_world` and draw the viewer at their intervals, and keep to the
        playback, going on at its speed after falling behind.

        :raises UnstableSimulation: If the simulation reports diverging accelerations.
        """
        self.update_passing()
        for number, resistance in enumerate(self.resistances):
            force = float(np.linalg.norm(resistance.apply()))
            self.largest_tool_forces[number] = max(
                self.largest_tool_forces[number], force
            )
        self.adjust_cutting_speed()
        self.simulation.step()
        if self.fruit.break_adhesions():
            self.show_changes()
        self.fruit.record_bruises()
        self.simulated_time += self.simulation.time_step
        if self.simulated_time - self.world_updated_at >= self.world_update_interval:
            self.update_fruit_world()
        if self.viewer is None and not self.paced:
            return
        played = self.simulated_time / self.playback_speed
        if self.viewer is not None and played - self.drawn_at >= self.drawing_interval:
            self.viewer.draw()
            self.drawn_at = played
        ahead = self.playback_start + played - time.time()
        if ahead < -self.drawing_interval:
            self.playback_start -= ahead
            return
        time.sleep(max(0.0, ahead))

    def pieces_let_through(self) -> dict[str, frozenset[str]]:
        """
        :return: The names of the pieces' bodies each led body touching the fruit may
            pass through now, by its name: the knife those of :attr:`pieces_cut`.
        """
        return {SceneName.KNIFE: self.pieces_cut}

    def update_passing(self) -> None:
        """
        Let each led body touching the fruit pass through the pieces
        :meth:`pieces_let_through` lets it, those it passed through before and those
        made since, as far as it still reaches into them, and touch every other piece.
        """
        simulation = self.simulation
        pieces = frozenset(piece.body_name for piece in self.fruit.pieces)
        made = pieces - self.known_pieces
        let_through = self.pieces_let_through()
        passing = {}
        for body_name in simulation.fruit_touching_bodies:
            allowed = let_through.get(body_name, frozenset()) & pieces
            unsure = (
                (self.passing.get(body_name, frozenset()) | made) & pieces
            ) - allowed
            passed = allowed | (
                simulation.bodies_reached_into(body_name=body_name, body_names=unsure)
                if unsure
                else frozenset()
            )
            if passed:
                passing[body_name] = passed
        self.known_pieces = pieces
        if passing == self.passing:
            return
        self.passing = passing
        simulation.let_bodies_pass(passing=passing)

    def update_fruit_world(self) -> None:
        """
        Bring :attr:`fruit_world`, if there is one, up to date with the simulation.
        """
        self.world_updated_at = self.simulated_time
        if self.fruit_world is None:
            return
        self.fruit_world.update(fruit=self.fruit)

    def simulate(self, *, duration: float) -> None:
        """
        :param duration: How long to simulate, in seconds.
        """
        for _ in range(round(duration / self.simulation.time_step)):
            self.step()

    # %% cutting

    def adjust_cutting_speed(self) -> None:
        """
        Bring :attr:`cutting_speed` by up to :attr:`stroke_acceleration` closer to the
        speed :attr:`cutting_power` allows against the force the knife met in the last
        step, between :attr:`slowest_stroke_speed` and :attr:`stroke_speed`.
        """
        force = sum(
            float(np.linalg.norm(resistance.force))
            for resistance in self.resistances
            if resistance.tool_body == SceneName.KNIFE
        )
        allowed = self.stroke_speed
        if force > 0.0:
            allowed = float(
                np.clip(
                    self.cutting_power / force,
                    self.slowest_stroke_speed,
                    self.stroke_speed,
                )
            )
        change = self.stroke_acceleration * self.simulation.time_step
        self.cutting_speed = float(
            np.clip(allowed, self.cutting_speed - change, self.cutting_speed + change)
        )

    def step_length(self) -> float:
        """
        :return: How far in metres the knife moves in the next simulation step, at
            :attr:`cutting_speed`.
        """
        return self.cutting_speed * self.simulation.time_step

    def cut_along(
        self, *, stroke: KnifeStroke, holds_cut_pieces: bool = False
    ) -> list[CutOff]:
        """
        Make a stroke with the knife, which passes through the pieces it is to cut.

        It cuts each piece once: what it has cut off may shift against the blade without being cut again.

        :param stroke: The stroke, given in the frame of :attr:`whole_fruit`.
        :param holds_cut_pieces: Whether each piece the stroke cuts off is held where it
            lies from the step it is cut, so the blade never pushes it.
        :return: The pieces the stroke made that are still whole.
        """
        fruit = self.fruit
        plane = stroke.plane_in(fruit_pose=self.whole_fruit)
        uncut = stroke.pieces_to_cut(fruit=fruit)
        materials = stroke.materials_cut(fruit=fruit)
        self.pieces_cut = frozenset(piece.body_name for piece in uncut)
        cut_off = []
        for blade_pose in stroke.blade_path(
            demonstration=self, fruit_pose=self.whole_fruit
        ):
            made = self.advance_knife(
                blade_pose=blade_pose,
                plane=plane,
                pieces=uncut,
                materials=materials,
            )
            if holds_cut_pieces and made:
                fruit.hold(pieces=[entry.piece for entry in made])
                self.show_changes()
            cut_off.extend(made)
            uncut = [piece for piece in uncut if piece in fruit.pieces]
        self.pieces_cut = frozenset()
        return [entry for entry in cut_off if entry.piece in fruit.pieces]

    def advance_knife(
        self,
        *,
        blade_pose: BladePose,
        plane: CuttingPlane,
        pieces: list[FruitPiece],
        materials: frozenset[FruitMaterial],
    ) -> list[CutOff]:
        """
        Lead the knife's blade into a pose, take a step and carry on its cut.

        :param blade_pose: The pose.
        :param plane: The plane the blade cuts along, in the world.
        :param pieces: The pieces it may cut.
        :param materials: The materials it cuts.
        :return: The pieces the step cut off.
        """
        self.simulation.move_led_body(
            body_name=SceneName.KNIFE,
            position=blade_pose.edge,
            quaternion=blade_pose.quaternion(),
        )
        self.step()
        fruit = self.fruit
        made = fruit.cut_with(blade=self.blade, pieces=pieces, materials=materials)
        if not made:
            return []
        cut_off = []
        for piece in made:
            pose = fruit.pose_of(piece=piece)
            centre = pose.to_world(points=piece.mass_distribution().centre[None])[0]
            on_normal_side = bool((centre - plane.point) @ plane.normal > 0)
            face_normal = pose.rotation().T @ plane.normal
            cut_off.append(
                CutOff(
                    piece=piece,
                    face_normal=-face_normal if on_normal_side else face_normal,
                    on_normal_side=on_normal_side,
                )
            )
        self.show_changes()
        return cut_off

    def cut_in_half(self) -> list[CutOff]:
        """
        Halve the avocado round the pit and put the knife away.

        :return: The two halves.
        :raises FruitNotCut: If the stroke leaves the avocado in another number of
            pieces than two.
        """
        cut_off = self.cut_along(stroke=self.halving)
        if len(self.fruit.pieces) != 2:
            raise FruitNotCut(expected_pieces=2, actual_pieces=len(self.fruit.pieces))
        self.put_knife_away()
        return cut_off

    def halve(self) -> FruitPiece:
        """
        Halve the avocado round the pit, put the knife away, lay the upper half aside
        cut face up and take the pit out.

        :return: The lower half, which the pit has left.
        :raises FruitNotCut: If the stroke leaves the avocado whole.
        """
        fruit = self.fruit
        cut_off = self.cut_in_half()
        upper = next(entry for entry in cut_off if entry.on_normal_side)
        lower = next(entry.piece for entry in cut_off if not entry.on_normal_side)
        self.simulate(duration=self.rest_duration)
        self.lay_aside(
            piece=upper.piece,
            offset=self.upper_half_set_aside,
            face_normal=upper.face_normal,
        )
        self.simulate(duration=self.rest_duration)
        pit = fruit.separate(
            piece=fruit.piece_with(material=FruitMaterial.PIT),
            material=FruitMaterial.PIT,
        )
        self.show_changes()
        self.lay_aside(
            piece=pit,
            offset=self.pit_place
            - self.simulation.centre_of_mass(body_name=pit.body_name),
            face_normal=None,
        )
        self.simulate(duration=self.rest_duration)
        if lower in fruit.pieces:
            return lower
        return next(
            piece
            for piece in fruit.pieces
            if piece is not pit and piece is not upper.piece
        )

    # %% laying pieces aside

    def lay_aside(
        self, *, piece: FruitPiece, offset: np.ndarray, face_normal: np.ndarray | None
    ) -> None:
        """
        Turn a piece's cut face up and lay it down elsewhere on the board, as a hand
        would.

        :param piece: The piece.
        :param offset: How far to move it, in the world, in metres; only the horizontal
            part counts.
        :param face_normal: The direction its cut face looks in, in the frame of its
            body; None to lay it down the way it lies.
        """
        pose = self.fruit.pose_of(piece=piece)
        up = np.array([0.0, 0.0, 1.0])
        facing = up if face_normal is None else pose.rotation() @ face_normal
        axis = np.cross(facing, up)
        angle = float(np.arctan2(np.linalg.norm(axis), facing[2]))
        if np.linalg.norm(axis) < 1e-9:
            axis = np.cross(up, offset)
        turn = Rotation.from_rotvec(angle * axis / np.linalg.norm(axis))
        relative = (piece.outline.vertices - piece.mass_distribution().centre) @ (
            turn.as_matrix() @ pose.rotation()
        ).T
        end = self.simulation.centre_of_mass(body_name=piece.body_name) + np.array(
            [offset[0], offset[1], 0.0]
        )
        end[2] = self.board_size[2] + self.drop_height - relative[:, 2].min()
        self.carry(
            piece=piece,
            centre=end,
            quaternion=(
                turn * Rotation.from_quat(pose.quaternion, scalar_first=True)
            ).as_quat(scalar_first=True),
        )

    def carry(
        self, *, piece: FruitPiece, centre: np.ndarray, quaternion: np.ndarray
    ) -> None:
        """
        Release a piece, lift it, carry it over while turning it and lower it into a
        pose.

        :param piece: The piece.
        :param centre: Where its centre of mass goes, in the world, in metres.
        :param quaternion: The orientation its body ends in, scalar first.
        """
        fruit = self.fruit
        if fruit.is_held(piece=piece):
            fruit.release(pieces=[piece])
            self.show_changes()
        start_rotation = Rotation.from_quat(
            fruit.pose_of(piece=piece).quaternion, scalar_first=True
        )
        start = self.simulation.centre_of_mass(body_name=piece.body_name)
        turn = (
            Rotation.from_quat(quaternion, scalar_first=True) * start_rotation.inv()
        ).as_rotvec()
        body_centre = piece.mass_distribution().centre
        reach = np.linalg.norm(piece.outline.vertices - body_centre, axis=1).max()
        carried = max(start[2], centre[2]) + max(self.lift_height, reach)
        steps = round(self.lay_aside_duration / self.simulation.time_step)
        for step in range(1, steps + 1):
            position, across = self.carried_position(
                start=start, end=centre, carried=carried, progress=step / steps
            )
            turned = Rotation.from_rotvec(across * turn) * start_rotation
            self.simulation.put_free_body(
                body_name=piece.body_name,
                pose=BodyPose(
                    position=position - turned.as_matrix() @ body_centre,
                    quaternion=turned.as_quat(scalar_first=True),
                    velocity=np.zeros(6),
                ),
            )
            self.step()

    @staticmethod
    def carried_position(
        *, start: np.ndarray, end: np.ndarray, carried: float, progress: float
    ) -> tuple[np.ndarray, float]:
        """
        :param start: Where something carried starts, in the world, in metres.
        :param end: Where it ends.
        :param carried: How high it is carried across, in metres.
        :param progress: How far through the carrying it is, from 0 to 1.
        :return: Where it is then, and how far across, from 0 to 1: up for the first
            quarter, across for the middle half and down for the last quarter.
        """
        across = float(np.clip(2 * progress - 0.5, 0.0, 1.0))
        position = start + across * (end - start)
        position[2] = carried + (start[2] - carried) * max(0.0, 1 - 4 * progress)
        position[2] += (end[2] - carried) * max(0.0, 4 * progress - 3)
        return position, across
