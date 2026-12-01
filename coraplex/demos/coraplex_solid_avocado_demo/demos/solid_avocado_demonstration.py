"""
What every demonstration with the solid avocado shares: the scene, a knife on a mocap
body, the viewer, halving the avocado round its pit and laying pieces aside.
"""

from __future__ import annotations

import argparse
import time
from abc import ABC, abstractmethod
from contextlib import ExitStack, contextmanager
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path

import manifold3d
import mujoco
import mujoco.viewer
import numpy as np
from fruit.appearance import AvocadoAppearance
from fruit.cutting import BodyPose, CuttableFruit, FruitPiece, KnifeBlade
from fruit.fruit_material import FruitMaterial
from fruit.knife_strokes import KnifeStroke, StrokeAroundPit
from fruit.random_pit import RandomPit
from fruit.resistance import CuttingResistance, MaterialResistance
from fruit.texture import AvocadoTexture, FruitTexture
from integrations.fruit_world import FruitWorld
from krrood.patterns.path_enumeration import PathEnumeration
from scipy.spatial.transform import Rotation
from typing_extensions import Iterator

from demos.exceptions import FruitNotCut, UnstableSimulation

# %% names


class SceneFile(PathEnumeration):
    """
    The files the scene is built from, in this repository.
    """

    SOLID_AVOCADO = (
        Path(__file__).resolve().parents[3]
        / "resources"
        / "objects"
        / "solid_avocado"
        / "model.xml"
    )
    """
    The avocado of three solid parts.
    """

    STUDIO = Path(__file__).resolve().parents[1] / "resources" / "studio.xml"
    """
    The sky, floor, lights and materials the scene is shown with.
    """


class SceneName(StrEnum):
    """
    The named things of the scene.
    """

    AVOCADO = "avocado"
    """
    The body of the whole avocado, as its model names it.
    """

    KNIFE = "knife"
    """
    The mocap body of the knife.
    """

    BLADE_EDGE = "knife_blade_edge"
    """
    The site in the middle of the knife's cutting edge.
    """

    BLADE = "knife_blade"
    """
    The geom of the knife's blade.
    """

    HANDLE = "knife_handle"
    """
    The geom of the knife's handle.
    """

    BOARD = "cutting_board"
    """
    The geom of the cutting board.
    """

    SCENERY = "scenery"
    """
    The body of the studio that holds its floor and lights.
    """

    STUDIO_PREFIX = "studio_"
    """
    What the names of the studio's parts begin with in the scene.
    """


class StudioMaterial(StrEnum):
    """
    The materials of the studio, as named in the scene.
    """

    WOOD = "studio_wood"
    """
    The cutting board's.
    """

    STEEL = "studio_steel"
    """
    The knife's blade's, the poles' and the spoon's.
    """

    HANDLE = "studio_handle"
    """
    The knife's handle's.
    """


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
    A knife on a mocap body works on the solid avocado above a cutting board.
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
    Speed of the knife through the fruit, in metres per second.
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
    Time between checks whether a closed viewer's window is gone, in seconds.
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
    How the avocado's texture follows its ripeness; None for an avocado that resists
    no tool, sticks nowhere and bruises nowhere.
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
    The pieces as a semantic digital twin world kept in step with the simulation;
    None keeps none.
    """

    world_update_interval: float = 0.05
    """
    Simulated time between updates of :attr:`fruit_world`, in seconds.
    """

    camera_target: tuple[float, float, float] = (0.0, 0.0, 0.05)
    """
    The point the viewer's camera looks at, in metres.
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

    viewer: mujoco.viewer.Handle | None = field(init=False, default=None)
    """
    The viewer, if one is open.
    """

    shown_model: mujoco.MjModel | None = field(init=False, default=None)
    """
    The model the viewer shows, if one is open.
    """

    simulated_time: float = field(init=False, default=0.0)
    """
    Time simulated so far, in seconds.
    """

    playback_start: float = field(init=False, default=0.0)
    """
    Wall-clock time at which the viewer started, in seconds.
    """

    world_updated_at: float = field(init=False, default=-np.inf)
    """
    Simulated time of the last update of :attr:`fruit_world`, in seconds.
    """

    whole_fruit: BodyPose = field(init=False)
    """
    The pose of the whole avocado at rest, the frame the strokes are given in.
    """

    def __post_init__(self) -> None:
        """
        Draw the seed if none is given, and build the scene: the avocado in the studio
        on or above the board, what else the demonstration needs, and the knife above it
        all.
        """
        if self.pit_seed is None:
            self.pit_seed = int(np.random.default_rng().integers(2**31))
        spec = mujoco.MjSpec.from_file(str(SceneFile.SOLID_AVOCADO))
        if self.random_pit is not None:
            self.random_pit.apply_to(
                spec=spec, body_name=SceneName.AVOCADO, seed=self.pit_seed
            )
        spec.option.enableflags |= mujoco.mjtEnableBit.mjENBL_SLEEP
        studio = mujoco.MjSpec.from_file(str(SceneFile.STUDIO))
        spec.worldbody.add_frame().attach_body(
            studio.body(SceneName.SCENERY), SceneName.STUDIO_PREFIX, ""
        )
        length, width, thickness = self.board_size
        spec.worldbody.add_geom(
            name=SceneName.BOARD,
            type=mujoco.mjtGeom.mjGEOM_BOX,
            size=[length / 2, width / 2, thickness / 2],
            pos=[0, 0, thickness / 2],
            material=StudioMaterial.WOOD,
            friction=[0.9, 0.01, 0.001],
        )
        self.place_avocado(avocado=spec.body(SceneName.AVOCADO))
        self.add_equipment(spec=spec)
        edge_length, height, blade_thickness = self.blade_size
        knife = spec.worldbody.add_body(
            name=SceneName.KNIFE, mocap=True, pos=[0, 0, 1.0]
        )
        knife.add_site(name=SceneName.BLADE_EDGE)
        knife.add_geom(
            name=SceneName.BLADE,
            type=mujoco.mjtGeom.mjGEOM_BOX,
            size=[edge_length / 2, height / 2, blade_thickness / 2],
            pos=[0, height / 2, 0],
            material=StudioMaterial.STEEL,
            contype=0,
            conaffinity=0,
        )
        knife.add_geom(
            name=SceneName.HANDLE,
            type=mujoco.mjtGeom.mjGEOM_BOX,
            size=[0.055, 0.012, 0.009],
            pos=[-edge_length / 2 - 0.055, height - 0.012, 0],
            material=StudioMaterial.HANDLE,
            contype=0,
            conaffinity=0,
        )
        model = spec.compile()
        self.fruit = CuttableFruit(
            spec=spec,
            model=model,
            data=mujoco.MjData(model),
            body_name=SceneName.AVOCADO,
            holders=self.holders(),
            texture=self.fruit_texture(),
            appearance=self.appearance,
        )
        self.blade = KnifeBlade(
            site_name=SceneName.BLADE_EDGE, edge_length=self.blade_size[0]
        )
        self.resistances = self.material_resistances()
        self.largest_tool_forces = [0.0 for _ in self.resistances]

    @classmethod
    def run_from_command_line(cls, *, description: str) -> None:
        """
        Build the demonstration with the options given on the command line, run it, and
        print the seed and what the avocado's material put up against the tools.

        :param description: What the demonstration does, for the command line's help.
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
        arguments = parser.parse_args()
        demonstration = cls(
            headless=arguments.headless,
            playback_speed=arguments.speed,
            pit_seed=arguments.seed,
            firmness=arguments.firmness,
        )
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
            self.playback_start = time.time()
            self.show_model()
            self.simulate(duration=self.rest_duration)
            self.whole_fruit = self.fruit.pose_of(piece=self.fruit.pieces[0])
            yield
            self.update_fruit_world()
            closing_time = time.time() + self.linger_duration
            while (
                self.viewer is not None
                and self.viewer.is_running()
                and time.time() < closing_time
            ):
                self.viewer.sync()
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
    def place_avocado(self, *, avocado: mujoco.MjsBody) -> None:
        """
        :param avocado: The body of the whole avocado, whose frame has its origin at the
            base and its z axis along the long axis to the stem; set its pose.
        """

    def add_equipment(self, *, spec: mujoco.MjSpec) -> None:
        """
        Add what the demonstration needs besides the board, the avocado and the knife;
        nothing by default.

        :param spec: The scene.
        """

    def holders(self) -> list[manifold3d.Manifold]:
        """
        :return: The solids in the world that hold the pieces reaching into them in
            place; none by default.
        """
        return []

    # %% moving tools

    def mocap_id(self, *, body_name: str) -> int:
        """
        :param body_name: The name of a mocap body.
        :return: Its index among the mocap bodies.
        """
        model = self.fruit.model
        return model.body_mocapid[
            mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, body_name)
        ]

    def move_mocap(
        self, *, body_name: str, position: np.ndarray, quaternion: np.ndarray
    ) -> None:
        """
        :param body_name: The name of a mocap body.
        :param position: Where its frame goes, in the world, in metres.
        :param quaternion: Its orientation, scalar first.
        """
        mocap_id = self.mocap_id(body_name=body_name)
        self.fruit.data.mocap_pos[mocap_id] = position
        self.fruit.data.mocap_quat[mocap_id] = quaternion

    def glide(
        self,
        *,
        body_name: str,
        position: np.ndarray,
        quaternion: np.ndarray,
        speed: float,
    ) -> None:
        """
        Move a mocap body in a straight line into a pose, turning it on the way.

        :param body_name: The name of the mocap body.
        :param position: Where its frame goes, in the world, in metres.
        :param quaternion: Its orientation there, scalar first.
        :param speed: How fast it moves, in metres per second.
        """
        data = self.fruit.data
        mocap_id = self.mocap_id(body_name=body_name)
        start = data.mocap_pos[mocap_id].copy()
        start_rotation = Rotation.from_quat(
            data.mocap_quat[mocap_id], scalar_first=True
        )
        turn = (
            Rotation.from_quat(quaternion, scalar_first=True) * start_rotation.inv()
        ).as_rotvec()
        distance = float(np.linalg.norm(position - start))
        steps = max(1, round(distance / speed / self.fruit.model.opt.timestep))
        for step in range(1, steps + 1):
            progress = step / steps
            self.move_mocap(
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
        data = self.fruit.data
        mocap_id = self.mocap_id(body_name=SceneName.KNIFE)
        self.glide(
            body_name=SceneName.KNIFE,
            position=data.mocap_pos[mocap_id] + np.array([0.0, 0.0, self.knife_lift]),
            quaternion=data.mocap_quat[mocap_id].copy(),
            speed=self.tool_speed,
        )

    # %% the viewer

    def show_model(self) -> None:
        """
        Show the fruit's current model in the viewer's window, from the same point of
        view as before; a model already shown is not loaded again.
        """
        if self.headless:
            return
        if self.viewer is None:
            self.viewer = mujoco.viewer.launch_passive(
                self.fruit.model, self.fruit.data
            )
            self.shown_model = self.fruit.model
            self.playback_start = time.time()
            self.viewer.cam.lookat = self.camera_target
            self.viewer.cam.distance = 0.6
            self.viewer.cam.azimuth = 120
            self.viewer.cam.elevation = -30
            return
        if not self.viewer.is_running() or self.shown_model is self.fruit.model:
            return
        self.viewer._sim().load(self.fruit.model, self.fruit.data, "")
        self.shown_model = self.fruit.model

    def close_viewer(self) -> None:
        """
        Close the viewer, if one is open, and wait until its window is gone, as Python
        exiting while the window still draws crashes the process.
        """
        if self.viewer is None:
            return
        self.viewer.close()
        while self.viewer._sim() is not None:
            time.sleep(self.viewer_poll_interval)

    # %% simulating

    def step(self) -> None:
        """
        Advance the simulation by one step with the forces the avocado's material puts
        up against the tools, let go of the pieces pulled apart, record bruises, bring
        :attr:`fruit_world` up to date once :attr:`world_update_interval` has passed,
        and show the step.

        :raises UnstableSimulation: If MuJoCo reports diverging accelerations.
        """
        for number, resistance in enumerate(self.resistances):
            force = float(np.linalg.norm(resistance.apply()))
            self.largest_tool_forces[number] = max(
                self.largest_tool_forces[number], force
            )
        data = self.fruit.data
        mujoco.mj_step(self.fruit.model, data)
        if self.fruit.break_adhesions():
            self.show_model()
        self.fruit.record_bruises()
        if data.warning[mujoco.mjtWarning.mjWARN_BADQACC].number:
            raise UnstableSimulation(simulation_time=data.time)
        self.simulated_time += self.fruit.model.opt.timestep
        if self.simulated_time - self.world_updated_at >= self.world_update_interval:
            self.update_fruit_world()
        if self.viewer is not None:
            self.viewer.sync()
        elif not self.paced:
            return
        shown_at = self.playback_start + self.simulated_time / self.playback_speed
        time.sleep(max(0.0, shown_at - time.time()))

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
        for _ in range(round(duration / self.fruit.model.opt.timestep)):
            self.step()

    # %% cutting

    def step_length(self) -> float:
        """
        :return: How far in metres the knife moves in one simulation step.
        """
        return self.stroke_speed * self.fruit.model.opt.timestep

    def cut_along(self, *, stroke: KnifeStroke) -> list[CutOff]:
        """
        Make a stroke with the knife. It cuts each piece once: what it has cut off may
        shift against the blade without being cut again.

        :param stroke: The stroke, given in the frame of :attr:`whole_fruit`.
        :return: The pieces the stroke made that are still whole.
        """
        fruit = self.fruit
        plane = stroke.plane_in(fruit_pose=self.whole_fruit)
        uncut = stroke.pieces_to_cut(fruit=fruit)
        materials = stroke.materials_cut(fruit=fruit)
        cut_off = []
        for blade_pose in stroke.blade_path(
            demonstration=self, fruit_pose=self.whole_fruit
        ):
            self.move_mocap(
                body_name=SceneName.KNIFE,
                position=blade_pose.edge,
                quaternion=blade_pose.quaternion(),
            )
            self.step()
            made = fruit.cut_with(blade=self.blade, pieces=uncut, materials=materials)
            uncut = [piece for piece in uncut if piece in fruit.pieces]
            if not made:
                continue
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
            self.show_model()
        return [entry for entry in cut_off if entry.piece in fruit.pieces]

    def halve(self) -> FruitPiece:
        """
        Halve the avocado round the pit, put the knife away, lay the upper half aside cut
        face up and take the pit out.

        :return: The lower half, which the pit has left.
        :raises FruitNotCut: If the stroke leaves the avocado whole.
        """
        fruit = self.fruit
        cut_off = self.cut_along(stroke=self.halving)
        if len(fruit.pieces) != 2:
            raise FruitNotCut(expected_pieces=2, actual_pieces=len(fruit.pieces))
        self.put_knife_away()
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
        self.show_model()
        self.lay_aside(
            piece=pit,
            offset=self.pit_place - self.centre_of_mass(piece=pit),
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

    def centre_of_mass(self, *, piece: FruitPiece) -> np.ndarray:
        """
        :param piece: A piece of the avocado.
        :return: Its centre of mass in the world, in metres.
        """
        return self.fruit.data.xipos[self.fruit.body_id(piece=piece)].copy()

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
        end = self.centre_of_mass(piece=piece) + np.array([offset[0], offset[1], 0.0])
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
            self.show_model()
        start_rotation = Rotation.from_quat(
            fruit.pose_of(piece=piece).quaternion, scalar_first=True
        )
        start = self.centre_of_mass(piece=piece)
        turn = (
            Rotation.from_quat(quaternion, scalar_first=True) * start_rotation.inv()
        ).as_rotvec()
        body_centre = piece.mass_distribution().centre
        reach = np.linalg.norm(piece.outline.vertices - body_centre, axis=1).max()
        carried = max(start[2], centre[2]) + max(self.lift_height, reach)
        steps = round(self.lay_aside_duration / fruit.model.opt.timestep)
        for step in range(1, steps + 1):
            position, across = self.carried_position(
                start=start, end=centre, carried=carried, progress=step / steps
            )
            turned = Rotation.from_rotvec(across * turn) * start_rotation
            joint = fruit.model.body_jntadr[fruit.body_id(piece=piece)]
            first_position = fruit.model.jnt_qposadr[joint]
            first_dof = fruit.model.jnt_dofadr[joint]
            fruit.data.qpos[first_position : first_position + 3] = (
                position - turned.as_matrix() @ body_centre
            )
            fruit.data.qpos[first_position + 3 : first_position + 7] = turned.as_quat(
                scalar_first=True
            )
            fruit.data.qvel[first_dof : first_dof + 6] = 0.0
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
