"""
Coverage for cutting the solid avocado of the avocado demos along a knife's plane.
"""

from __future__ import annotations

import hashlib
import importlib
import importlib.util
import io
import os
import sys
import time
import urllib.request
from copy import deepcopy
from dataclasses import dataclass, field, replace
from pathlib import Path
from types import ModuleType

import manifold3d
import mujoco
import mujoco.viewer
import numpy as np
import pytest
import trimesh
from krrood.adapters.json_serializer import from_json, to_json
from krrood.ormatic.data_access_objects.helper import to_dao
from krrood.ormatic.utils import create_engine
from krrood.patterns.called_positionally import called_positionally
from scipy.spatial.transform import Rotation
from semantic_digital_twin.adapters.package_resolver import PrefixPathPackageLocator
from semantic_digital_twin.adapters.urdf import URDFParser
from semantic_digital_twin.collision_checking.collision_matrix import (
    CollisionCheck,
    CollisionMatrix,
)
from semantic_digital_twin.datastructures.definitions import StaticJointState
from semantic_digital_twin.robots.tracy import Tracy, TracyJoint
from semantic_digital_twin.semantic_annotations.qualities.quality import (
    MassDensity,
    Ripeness,
    RipenessStage,
)
from semantic_digital_twin.semantic_annotations.semantic_annotations import (
    Avocado,
    AvocadoPiece,
    Flesh,
    Peel,
    Pit,
)
from sqlalchemy import select
from sqlalchemy.orm import Session
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.connections import ActiveConnection1DOF
from semantic_digital_twin.world_description.geometry import Box, Scale
from semantic_digital_twin.world_description.world_entity import Body
from typing_extensions import Any, Callable, Iterator

# %% the demo's modules and the scene


@dataclass
class DemoPaths:
    """
    Where the avocado demos and the solid avocado lie in this repository.
    """

    repository: Path = Path(__file__).resolve().parents[2]
    """
    The root of the repository.
    """

    def demo_directory(self) -> Path:
        """
        :return: The folder of the avocado demos, whose subpackages are imported from
            there.
        """
        return self.repository / "coraplex" / "demos" / "coraplex_solid_avocado_demo"


@dataclass
class KnifeInScene:
    """
    The knife the tests put next to the fruit: a mocap body holding the blade's site.
    """

    site_name: str = "blade_edge"
    """
    The name of the site in the middle of the cutting edge.
    """

    edge_length: float = 0.2
    """
    The length of the cutting edge in metres.
    """

    def add_to(self, spec: mujoco.MjSpec) -> None:
        """
        :param spec: The scene to add the knife to, far above the fruit.
        """
        knife = spec.worldbody.add_body(name="knife", mocap=True, pos=[0, 0, 1])
        knife.add_site(name=self.site_name)


@dataclass
class SpoonInScene:
    """
    The spoon the scooping tests lead through the fruit: a mocap body whose frame is in
    the middle of a small bowl.
    """

    body_name: str = "spoon"
    """
    The name of the spoon's body.
    """

    bowl_size: tuple[float, float, float] = (0.006, 0.004, 0.0015)
    """
    Half the length, width and thickness of the bowl, in metres.
    """

    reach: float = 0.004
    """
    How far beyond its back, on its hollow side, the bowl holds what it scoops, in
    metres.
    """

    def add_to(self, spec: mujoco.MjSpec) -> None:
        """
        :param spec: The scene to add the spoon to, far above the fruit.
        """
        spec.worldbody.add_body(name=self.body_name, mocap=True, pos=[0, 0, 1])


@pytest.fixture(scope="module")
def cutting() -> Iterator[ModuleType]:
    """
    The ``fruit.cutting`` module of the avocado demos, importable only from their
    folder.
    """
    demo_packages = ("fruit", "demos", "integrations")
    loaded = [
        name
        for name in list(sys.modules)
        if name in demo_packages
        or any(name.startswith(f"{package}.") for package in demo_packages)
    ]
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(DemoPaths().demo_directory()))
        for name in loaded:
            patch.delitem(sys.modules, name, raising=False)
        yield importlib.import_module("fruit.cutting")
        for name in list(sys.modules):
            if name in demo_packages or any(
                name.startswith(f"{package}.") for package in demo_packages
            ):
                sys.modules.pop(name, None)


@pytest.fixture
def knife_strokes(cutting: ModuleType) -> ModuleType:
    """
    The ``fruit.knife_strokes`` module of the avocado demos, imported while
    :func:`cutting` makes their folder importable.
    """
    return importlib.import_module("fruit.knife_strokes")


@pytest.fixture
def scooping_demo(cutting: ModuleType) -> ModuleType:
    """
    The ``demos.scooping_demo`` module of the avocado demos, imported while
    :func:`cutting` makes their folder importable.
    """
    return importlib.import_module("demos.scooping_demo")


@pytest.fixture
def knife() -> KnifeInScene:
    """
    The knife of the scene.
    """
    return KnifeInScene()


def avocado_spec() -> mujoco.MjSpec:
    """
    :return: The solid avocado's MuJoCo model, its meshes fetched; the ``cutting``
        module's folder must be importable.
    """
    return importlib.import_module("demos.avocado_model").AvocadoMeshes().spec()


def mujoco_simulation(spec: mujoco.MjSpec) -> Any:
    """
    :param spec: A scene holding the solid avocado; the ``cutting`` module's folder must
        be importable.
    :return: The scene compiled and simulated in MuJoCo.
    """
    model = spec.compile()
    return importlib.import_module("fruit.mujoco_simulation").MuJoCoFruitSimulation(
        spec=spec, model=model, data=mujoco.MjData(model)
    )


def floating_fruit(
    cutting: ModuleType,
    knife: KnifeInScene,
    holders: list[manifold3d.Manifold],
    spoon: SpoonInScene | None = None,
    fruit_texture: Any = None,
    fruit_appearance: Any = None,
) -> Any:
    """
    :param cutting: The ``cutting`` module.
    :param knife: The knife to put next to the fruit.
    :param holders: The solids that hold the fruit in place.
    :param spoon: The spoon to put next to the fruit too, if any.
    :param fruit_texture: The texture the fruit is built with, if any.
    :param fruit_appearance: How the fruit looks, if it is painted.
    :return: The whole solid avocado floating without gravity, its frame at the world's
        origin with the long axis along z, next to the knife.
    """
    spec = avocado_spec()
    spec.option.gravity = [0, 0, 0]
    knife.add_to(spec)
    if spoon is not None:
        spoon.add_to(spec)
    return cutting.CuttableFruit(
        simulation=mujoco_simulation(spec),
        body_name="avocado",
        holders=holders,
        texture=fruit_texture,
        appearance=fruit_appearance,
    )


@pytest.fixture
def fruit(cutting: ModuleType, knife: KnifeInScene) -> Any:
    """
    The whole solid avocado of :func:`floating_fruit`, free.
    """
    return floating_fruit(cutting, knife, [])


@pytest.fixture
def pole() -> manifold3d.Manifold:
    """
    A pole stuck sideways into the avocado near its base, from the side the y axis
    points away from, through skin and flesh and clear of the pit.
    """
    return (
        manifold3d.Manifold.cylinder(0.05, 0.003, 0.003, 24)
        .rotate([90.0, 0.0, 0.0])
        .translate([0.0, -0.012, 0.02])
    )


@pytest.fixture
def held_fruit(
    cutting: ModuleType, knife: KnifeInScene, pole: manifold3d.Manifold
) -> Any:
    """
    The whole solid avocado of :func:`floating_fruit`, held by :func:`pole`.
    """
    return floating_fruit(cutting, knife, [pole])


@pytest.fixture
def slanted_plane(cutting: ModuleType) -> Any:
    """
    A plane through the avocado and its pit, square to none of its axes.
    """
    return cutting.CuttingPlane(point=[0.004, 0.001, 0.05], normal=[1.0, 0.3, 0.4])


# %% the avocado's meshes from private_meshes


@dataclass(kw_only=True)
class FilesServedFromMemory:
    """
    Answers downloads from memory in place of a web server, and keeps the addresses
    asked for.
    """

    contents: dict[str, bytes]
    """
    The content of each file, by the name its address ends in.
    """

    requested_addresses: list[str] = field(default_factory=list)
    """
    The addresses asked for, in order.
    """

    @called_positionally
    def urlopen(self, address: str, timeout: float) -> io.BytesIO:
        """
        :param address: The address of a file, as :func:`urllib.request.urlopen` takes
            it.
        :param timeout: How long the download may wait, unused here.
        :return: The file's content, readable as a response is.
        """
        self.requested_addresses.append(address)
        (content,) = [
            content
            for name, content in self.contents.items()
            if address.endswith(f"/{name}")
        ]
        return io.BytesIO(content)


@pytest.fixture
def box_seamed_y_up() -> trimesh.Trimesh:
    """
    A box 1 cm wide, 2 cm high along y and 3 cm deep, split at every edge as a painted
    glTF part is at the seams of its painting.
    """
    box = trimesh.creation.box(extents=[0.01, 0.02, 0.03])
    box.unmerge_vertices()
    return box


@pytest.fixture
def served_parts(
    cutting: ModuleType,
    box_seamed_y_up: trimesh.Trimesh,
    monkeypatch: pytest.MonkeyPatch,
) -> FilesServedFromMemory:
    """
    The seamed box served as every part of the avocado, in place of ``private_meshes``.
    """
    content = box_seamed_y_up.export(file_type="glb")
    files = FilesServedFromMemory(
        contents={
            mesh.published_file_name: content
            for mesh in importlib.import_module("demos.avocado_model").AvocadoMesh
        }
    )
    monkeypatch.setattr(urllib.request, "urlopen", files.urlopen)
    return files


def test_avocado_meshes_are_fetched_once_turned_z_up_and_joined_at_their_seams(
    served_parts, box_seamed_y_up, tmp_path
):
    """
    Each part is downloaded the first time it is asked for, turned from y up to z up and
    joined at its seams into a closed surface, and read from the cache afterwards.
    """
    avocado_model = importlib.import_module("demos.avocado_model")
    digest = hashlib.sha256(next(iter(served_parts.contents.values()))).hexdigest()
    meshes = avocado_model.AvocadoMeshes(
        cache=tmp_path,
        published_digests={mesh: digest for mesh in avocado_model.AvocadoMesh},
    )
    folder = meshes.fetched_mesh_folder()
    meshes.fetched_mesh_folder()
    assert len(served_parts.requested_addresses) == len(avocado_model.AvocadoMesh)
    width, height, depth = box_seamed_y_up.extents
    for mesh in avocado_model.AvocadoMesh:
        surface = trimesh.load(folder / mesh.file_name, process=False, force="mesh")
        assert surface.extents == pytest.approx([width, depth, height])
        assert surface.is_watertight


def test_avocado_mesh_other_than_the_published_one_is_refused(served_parts, tmp_path):
    """
    A downloaded part whose digest is not the one published at the pinned commit is
    refused, and nothing is written for it.
    """
    avocado_model = importlib.import_module("demos.avocado_model")
    meshes = avocado_model.AvocadoMeshes(cache=tmp_path)
    with pytest.raises(
        importlib.import_module("demos.exceptions").AvocadoMeshCorrupted
    ):
        meshes.fetched_mesh_folder()
    assert list(meshes.mesh_folder.iterdir()) == []


# %% the whole fruit


def test_fruit_is_one_body_of_three_materials_until_cut(cutting, fruit):
    """
    The uncut fruit is a single body holding a part of every material.
    """
    assert fruit.simulation.model.nbody == 3
    assert [piece.body_name for piece in fruit.pieces] == [fruit.body_name]
    assert fruit.pieces[0].materials() == set(cutting.FruitMaterial)


def test_piece_weighs_what_mujoco_weighs_its_meshes(fruit):
    """
    A piece's mass and centre of mass match what MuJoCo computes from the meshes.
    """
    piece = fruit.pieces[0]
    body_id = fruit.simulation.body_id(body_name=piece.body_name)
    distribution = piece.mass_distribution()
    assert distribution.mass == pytest.approx(
        fruit.simulation.model.body_mass[body_id], rel=1e-5
    )
    assert distribution.centre == pytest.approx(
        fruit.simulation.model.body_ipos[body_id], abs=1e-6
    )


# %% cutting along a plane


def test_cut_surfaces_lie_in_the_plane(fruit, slanted_plane):
    """
    Every cut part ends exactly on the cutting plane, one piece on each side.
    """
    made = fruit.cut(plane=slanted_plane)
    assert len(made) == 2
    sides = set()
    for piece in made:
        for part in piece.parts:
            if part.material in fruit.uncuttable:
                continue
            vertices = part.triangle_mesh_of(solid=part.solid).vertices
            heights = (vertices - slanted_plane.point) @ slanted_plane.normal
            nearest, farthest = sorted(np.abs([heights.min(), heights.max()]))
            assert nearest == pytest.approx(0.0, abs=1e-6)
            assert farthest > 0.01
            sides.add(bool(heights.mean() > 0))
    assert sides == {True, False}


def test_cut_replaces_the_body_by_one_for_each_piece(fruit, slanted_plane):
    """
    A cut swaps the fruit's body for one body per piece and keeps the mass.
    """
    whole_mass = fruit.simulation.model.body_mass[
        fruit.simulation.body_id(body_name=fruit.pieces[0].body_name)
    ]
    made = fruit.cut(plane=slanted_plane)
    assert made == fruit.pieces
    assert fruit.simulation.model.nbody == 4
    assert fruit.simulation.body_id(
        body_name=made[0].body_name
    ) != fruit.simulation.body_id(body_name=made[1].body_name)
    assert (
        mujoco.mj_name2id(
            fruit.simulation.model, mujoco.mjtObj.mjOBJ_BODY, fruit.body_name
        )
        == -1
    )
    piece_masses = [
        fruit.simulation.model.body_mass[
            fruit.simulation.body_id(body_name=piece.body_name)
        ]
        for piece in made
    ]
    assert sum(piece_masses) == pytest.approx(whole_mass, rel=1e-4)


def test_pit_is_not_cut(cutting, fruit, slanted_plane):
    """
    A plane through the pit leaves the pit whole in one piece.
    """
    pit = cutting.FruitMaterial.PIT
    pit_volume = fruit.pieces[0].part_of(material=pit).solid.volume()
    made = fruit.cut(plane=slanted_plane)
    with_pit = [piece for piece in made if pit in piece.materials()]
    assert with_pit == [fruit.piece_with(material=pit)]
    assert with_pit[0].part_of(material=pit).solid.volume() == pytest.approx(pit_volume)


def test_plane_beside_the_fruit_cuts_nothing(cutting, fruit):
    """
    A plane that misses the fruit leaves the model untouched.
    """
    model = fruit.simulation.model
    assert (
        fruit.cut(
            plane=cutting.CuttingPlane(point=[0.0, 0.0, 0.5], normal=[0.0, 0.0, 1.0])
        )
        == []
    )
    assert fruit.simulation.model is model
    assert len(fruit.pieces) == 1


def test_nothing_smaller_than_the_smallest_piece_is_cut_off(cutting, fruit):
    """
    A plane grazing the stem end, cutting off a sliver, does not cut.
    """
    highest = fruit.pieces[0].outline.bounds[1][2]
    grazing = cutting.CuttingPlane(
        point=[0.0, 0.0, highest - 0.001], normal=[0.0, 0.0, 1.0]
    )
    assert fruit.cut(plane=grazing) == []


def test_pieces_carry_on_from_the_pose_and_velocity_of_the_whole(fruit, slanted_plane):
    """
    The pieces start where the cut body was, moving as it moved.
    """
    velocity = np.array([0.1, -0.2, 0.3, 0.5, -0.4, 0.2])
    fruit.simulation.data.qpos[:3] = [0.2, -0.1, 0.4]
    fruit.simulation.data.qvel[:6] = velocity
    mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
    before = fruit.pose_of(piece=fruit.pieces[0])
    for piece in fruit.cut(plane=slanted_plane):
        after = fruit.pose_of(piece=piece)
        assert after.position == pytest.approx(before.position)
        assert after.quaternion == pytest.approx(before.quaternion)
        assert after.velocity == pytest.approx(velocity)


def test_cut_pieces_do_not_push_each_other_apart(fruit, slanted_plane):
    """
    Without gravity the pieces of a cut through the pit stay where they are.
    """
    made = fruit.cut(plane=slanted_plane)
    body_ids = [fruit.simulation.body_id(body_name=piece.body_name) for piece in made]
    start = fruit.simulation.data.xipos[body_ids].copy()
    for _ in range(250):
        mujoco.mj_step(fruit.simulation.model, fruit.simulation.data)
    moved = np.linalg.norm(fruit.simulation.data.xipos[body_ids] - start, axis=1)
    assert moved.max() < 0.002


def test_second_cut_cuts_every_piece_it_crosses(cutting, fruit, slanted_plane):
    """
    A second plane cuts both pieces of the first cut.
    """
    fruit.cut(plane=slanted_plane)
    made = fruit.cut(
        plane=cutting.CuttingPlane(point=[0.0, 0.0, 0.06], normal=[0.0, 0.0, 1.0])
    )
    assert len(made) == 4
    assert made == fruit.pieces


# %% cutting with a blade


def test_blade_part_way_in_leaves_the_fruit_whole(cutting, fruit, knife):
    """
    A blade whose edge is still inside the fruit has not cut it.
    """
    blade = cutting.KnifeBlade(site_name=knife.site_name, edge_length=knife.edge_length)
    fruit.simulation.data.mocap_pos[0] = [0.0, 0.0, 0.05]
    mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
    assert fruit.cut_with(blade=blade) == []
    assert len(fruit.pieces) == 1


def test_blade_gone_through_cuts_along_its_plane(cutting, fruit, knife):
    """
    A blade whose edge has left the fruit cuts it along the blade's plane.
    """
    blade = cutting.KnifeBlade(site_name=knife.site_name, edge_length=knife.edge_length)
    fruit.simulation.data.mocap_pos[0] = [0.0, -0.06, 0.05]
    mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
    made = fruit.cut_with(blade=blade)
    assert len(made) == 2
    skin = cutting.FruitMaterial.SKIN
    skin_bounds = [
        piece.part_of(material=skin)
        .triangle_mesh_of(solid=piece.part_of(material=skin).solid)
        .bounds
        for piece in made
    ]
    lower, upper = sorted(skin_bounds, key=lambda bounds: bounds[0][2])
    assert lower[1][2] == pytest.approx(0.05, abs=1e-6)
    assert upper[0][2] == pytest.approx(0.05, abs=1e-6)


def test_blade_shorter_than_the_cut_leaves_the_fruit_whole(cutting, fruit, knife):
    """
    An edge shorter than the fruit is wide does not cut the fruit through.
    """
    blade = cutting.KnifeBlade(site_name=knife.site_name, edge_length=0.02)
    fruit.simulation.data.mocap_pos[0] = [0.0, -0.06, 0.05]
    mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
    assert fruit.cut_with(blade=blade) == []


def test_cut_adds_up_over_the_blade_poses_of_one_plane(cutting, fruit, knife):
    """
    A blade that goes past one half of the section and then, turned round in the same
    plane, past the other half cuts the fruit, as a knife going round the pit does.
    """
    blade = cutting.KnifeBlade(site_name=knife.site_name, edge_length=knife.edge_length)
    fruit.simulation.data.mocap_pos[0] = [0.0, 0.0, 0.05]
    mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
    assert fruit.cut_with(blade=blade) == []
    fruit.simulation.data.mocap_quat[0] = [0.0, 0.0, 0.0, 1.0]
    mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
    assert len(fruit.cut_with(blade=blade)) == 2


def test_blade_in_another_plane_starts_the_cut_over(cutting, fruit, knife):
    """
    What a blade went past in one plane does not count for a cut in another.
    """
    blade = cutting.KnifeBlade(site_name=knife.site_name, edge_length=knife.edge_length)
    fruit.simulation.data.mocap_pos[0] = [0.0, 0.0, 0.05]
    mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
    fruit.cut_with(blade=blade)
    fruit.simulation.data.mocap_pos[0] = [0.0, 0.0, 0.06]
    fruit.simulation.data.mocap_quat[0] = [0.0, 0.0, 0.0, 1.0]
    mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
    assert fruit.cut_with(blade=blade) == []
    assert len(fruit.pieces) == 1


# %% the pit in the blade's way


def test_pit_outline_lies_on_the_pit_in_the_plane(cutting, fruit):
    """
    The outline a plane cuts out of the pit lies in the plane, on the pit's surface.
    """
    plane = cutting.CuttingPlane(point=[0.0, 0.0, 0.05], normal=[0.0, 0.0, 1.0])
    outline = fruit.section_outline(plane=plane, materials=fruit.uncuttable)
    pit = fruit.pieces[0].part_of(material=cutting.FruitMaterial.PIT)
    pit_mesh = pit.triangle_mesh_of(solid=pit.solid)
    assert len(outline) > 0
    assert (outline - plane.point) @ plane.normal == pytest.approx(0.0, abs=1e-6)
    _, distances, _ = pit_mesh.nearest.on_surface(outline)
    assert distances.max() < 5e-5


def test_room_ahead_of_the_blade_ends_at_the_pit(cutting, fruit, knife):
    """
    A blade cutting through the pit's middle can move on until its edge reaches the
    pit's outline in its plane.
    """
    blade = cutting.KnifeBlade(site_name=knife.site_name, edge_length=knife.edge_length)
    fruit.simulation.data.mocap_pos[0] = [0.0, 0.06, 0.05]
    mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
    outline = fruit.section_outline(
        plane=blade.plane(simulation=fruit.simulation),
        materials=fruit.uncuttable,
    )
    room = blade.room_ahead(simulation=fruit.simulation, points=outline)
    assert room == pytest.approx(0.06 - outline[:, 1].max())


def test_blade_above_the_pit_has_room_all_the_way(cutting, fruit, knife):
    """
    A blade in a plane that misses the pit has nothing in its way.
    """
    blade = cutting.KnifeBlade(site_name=knife.site_name, edge_length=knife.edge_length)
    highest = fruit.pieces[0].outline.bounds[1][2]
    fruit.simulation.data.mocap_pos[0] = [0.0, 0.06, highest - 0.01]
    mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
    outline = fruit.section_outline(
        plane=blade.plane(simulation=fruit.simulation),
        materials=fruit.uncuttable,
    )
    assert blade.room_ahead(simulation=fruit.simulation, points=outline) == float("inf")


def test_section_to_cut_leaves_the_pit_out(cutting, fruit):
    """
    The points a blade has to go past lie in its plane, in the fruit, and none in the
    pit.
    """
    piece = fruit.pieces[0]
    plane = cutting.CuttingPlane(point=[0.0, 0.0, 0.05], normal=[0.0, 0.0, 1.0])
    samples = fruit.incision_into(piece=piece, plane=plane).samples
    pit = piece.part_of(material=cutting.FruitMaterial.PIT)
    assert (samples - plane.point) @ plane.normal == pytest.approx(0.0, abs=1e-6)
    assert not pit.triangle_mesh_of(solid=pit.solid).contains(samples).any()
    _, distances, _ = piece.outline.nearest.on_surface(samples)
    assert np.all(piece.outline.contains(samples) | (distances < 1e-6))


def test_section_between_two_parts_of_a_material_is_none(cutting, fruit):
    """
    A plane between two parts of one material of a piece, through neither, cuts nothing
    out of that material.
    """
    skin = fruit.pieces[0].part_of(material=cutting.FruitMaterial.SKIN)
    apart = cutting.FruitPiece(
        body_name="skin_apart",
        parts=[
            replace(
                skin,
                solid=skin.solid.translate((0.0, 0.0, -0.2))
                + skin.solid.translate((0.0, 0.0, 0.2)),
            )
        ],
    )
    section = apart.section(
        plane=cutting.CuttingPlane(point=[0.0, 0.0, 0.05], normal=[0.0, 0.0, 1.0]),
        materials={cutting.FruitMaterial.SKIN},
    )
    assert section is None


# %% held pieces


def test_fruit_reaching_into_a_holder_is_held(held_fruit):
    """
    A fruit something is stuck into is fixed in place: pushed, it stays where it is.
    """
    piece = held_fruit.pieces[0]
    assert held_fruit.is_held(piece=piece)
    start = held_fruit.pose_of(piece=piece).position
    for _ in range(10):
        held_fruit.simulation.apply_wrench(
            body_name=piece.body_name,
            force=np.array([1.0, 0.0, 0.0]),
            torque=np.zeros(3),
        )
        held_fruit.simulation.step()
    assert held_fruit.pose_of(piece=piece).position == pytest.approx(start)


def test_piece_cut_off_clear_of_the_holders_is_free(cutting, held_fruit):
    """
    Of the pieces of a cut through every material, only the one the pole reaches into
    stays held.
    """
    held_fruit.cut(
        plane=cutting.CuttingPlane(point=[0.0, 0.0, 0.085], normal=[0.0, 0.0, 1.0])
    )
    lowest_first = sorted(
        held_fruit.pieces,
        key=lambda piece: held_fruit.simulation.data.xipos[
            held_fruit.simulation.body_id(body_name=piece.body_name)
        ][2],
    )
    assert [held_fruit.is_held(piece=piece) for piece in lowest_first] == [True, False]


def test_pieces_of_a_cut_through_the_skin_only_stay_held(cutting, held_fruit):
    """
    Scoring the skin of a held fruit leaves the scored-off skin held too, as it stays
    stuck to the flesh, even where the pole does not reach into it.
    """
    skin = cutting.FruitMaterial.SKIN
    plane = cutting.CuttingPlane(point=[0.0, 0.0, 0.05], normal=[0.0, 1.0, 0.0])
    made = held_fruit.cut(plane=plane, materials=frozenset({skin}))
    assert sorted(len(piece.materials()) for piece in made) == [1, 3]
    assert all(held_fruit.is_held(piece=piece) for piece in made)
    skin_only = next(piece for piece in made if piece.materials() == {skin})
    assert not held_fruit.reaches_holder(
        piece=skin_only, pose=held_fruit.pose_of(piece=skin_only)
    )


def test_parts_left_uncut_stay_together(cutting, fruit):
    """
    A plane just beside the axis holds most of the flesh on one side and most of the pit
    on the other; scoring the skin along it leaves flesh and pit in one piece.
    """
    materials = cutting.FruitMaterial
    plane = cutting.CuttingPlane(point=[0.002, 0.0, 0.05], normal=[1.0, 0.0, 0.0])
    made = fruit.cut(plane=plane, materials=frozenset({materials.SKIN}))
    assert sorted(piece.materials() for piece in made) == sorted(
        [{materials.SKIN}, set(materials)]
    )


def test_scored_skin_is_each_side_as_the_plane_cuts_it(cutting, fruit, slanted_plane):
    """
    Scoring the skin gives the pieces the two sides the plane cuts off the skin, with no
    triangles added, so skin scored again and again stays as fine as its cuts.
    """
    skin = frozenset({cutting.FruitMaterial.SKIN})
    (whole,) = fruit.pieces
    (whole_skin,) = whole.parts_of(materials=skin)
    plane = slanted_plane.seen_from(pose=fruit.pose_of(piece=whole))
    sides = whole_skin.solid.split_by_plane(
        plane.normal.tolist(), float(plane.point @ plane.normal)
    )
    made = fruit.cut(plane=slanted_plane, materials=skin)
    cut_skin = [part.solid for piece in made for part in piece.parts_of(materials=skin)]
    assert sorted((solid.num_vert(), solid.num_tri()) for solid in cut_skin) == sorted(
        (side.num_vert(), side.num_tri()) for side in sides
    )


def test_released_piece_moves_freely_from_where_it_was(held_fruit):
    """
    Releasing a held piece gives its body a free joint and leaves it where it was.
    """
    piece = held_fruit.pieces[0]
    position = held_fruit.simulation.data.xpos[
        held_fruit.simulation.body_id(body_name=piece.body_name)
    ].copy()
    held_fruit.release(pieces=[piece])
    assert not held_fruit.is_held(piece=piece)
    assert held_fruit.simulation.data.xpos[
        held_fruit.simulation.body_id(body_name=piece.body_name)
    ] == pytest.approx(position)


def test_held_piece_stays_where_it_is(fruit):
    """
    Holding a moving piece fixes it where it is.
    """
    piece = fruit.pieces[0]
    fruit.simulation.data.qvel[:3] = [0.1, 0.0, 0.0]
    for _ in range(10):
        mujoco.mj_step(fruit.simulation.model, fruit.simulation.data)
    position = fruit.simulation.data.xpos[
        fruit.simulation.body_id(body_name=piece.body_name)
    ].copy()
    fruit.hold(pieces=[piece])
    for _ in range(10):
        mujoco.mj_step(fruit.simulation.model, fruit.simulation.data)
    assert fruit.is_held(piece=piece)
    assert fruit.simulation.data.xpos[
        fruit.simulation.body_id(body_name=piece.body_name)
    ] == pytest.approx(position)


# %% strokes round an outline


def test_circuit_edge_faces_the_outline_at_its_clearance(knife_strokes):
    """
    Going round an outline, the cutting edge faces the outline's middle and keeps the
    clearance from it; a negative clearance takes it inside.
    """
    square = np.array([[x, y, 0.0] for x in (-0.01, 0.01) for y in (-0.01, 0.01)])
    for clearance in (0.002, -0.003):
        circuit = knife_strokes.OutlineCircuit(
            centre=np.zeros(3),
            normal=np.array([0.0, 0.0, 1.0]),
            first_direction=np.array([1.0, 0.0, 0.0]),
            outline=square,
            clearance=clearance,
        )
        direction = circuit.direction(angle=np.pi / 2)
        distance = circuit.edge_distance(direction=direction)
        blade = circuit.blade_pose(direction=direction, distance=distance)
        assert direction == pytest.approx([0.0, 1.0, 0.0])
        assert distance == pytest.approx(0.01 + clearance)
        assert blade.edge == pytest.approx(distance * direction)
        assert blade.into_blade == pytest.approx(direction)


def test_transformation_of_a_blade_puts_its_axes_along_its_directions(knife_strokes):
    """
    A blade's homogeneous transformation has its edge as translation and its axes along
    the edge, into the blade and across it, as its site's orientation has them.
    """
    blade = knife_strokes.BladePose(
        edge=np.array([0.1, -0.2, 0.05]),
        along_edge=np.array([0.0, 1.0, 0.0]),
        into_blade=np.array([0.0, 0.0, 1.0]),
    )
    transformation = blade.transformation()
    np.testing.assert_allclose(transformation[:3, 3], blade.edge)
    np.testing.assert_allclose(transformation[:3, 0], blade.along_edge, atol=1e-12)
    np.testing.assert_allclose(transformation[:3, 1], blade.into_blade, atol=1e-12)
    np.testing.assert_allclose(
        transformation[:3, :3],
        Rotation.from_quat(blade.quaternion(), scalar_first=True).as_matrix(),
        atol=1e-12,
    )


def test_rotated_blade_keeps_its_place_on_what_turns_with_it(knife_strokes):
    """
    A blade rotated about a point is where a point fixed to the blade goes under that
    rotation, and faces the way the blade's directions are turned.
    """
    blade = knife_strokes.BladePose(
        edge=np.array([0.1, 0.0, 0.05]),
        along_edge=np.array([0.0, 1.0, 0.0]),
        into_blade=np.array([1.0, 0.0, 0.0]),
    )
    rotation = Rotation.from_rotvec([0.0, 0.0, np.pi / 2])
    centre = np.array([0.0, 0.02, 0.0])
    rotated = blade.rotated(rotation=rotation, centre=centre)
    assert rotated.edge == pytest.approx(centre + rotation.apply(blade.edge - centre))
    assert rotated.along_edge == pytest.approx([-1.0, 0.0, 0.0])
    assert rotated.into_blade == pytest.approx([0.0, 1.0, 0.0])


def test_tilted_blade_turns_its_tip_down_about_the_middle_of_its_edge(knife_strokes):
    """
    A blade tilted by its handle's rise keeps the middle of its edge where it was and is
    turned within its own plane by that angle, its tip down.
    """
    blade = knife_strokes.BladePose(
        edge=np.array([0.1, 0.0, 0.05]),
        along_edge=np.array([1.0, 0.0, 0.0]),
        into_blade=np.array([0.0, 0.0, 1.0]),
    )
    rise = 0.2
    tilted = blade.tilted(handle_rise=rise)
    assert tilted.edge == pytest.approx(blade.edge)
    assert tilted.along_edge == pytest.approx([np.cos(rise), 0.0, -np.sin(rise)])
    assert tilted.into_blade == pytest.approx([np.sin(rise), 0.0, np.cos(rise)])


@pytest.fixture
def plain_demonstration(cutting: ModuleType) -> Iterator[Any]:
    """
    The avocado of seed 7 come to rest on the board and held there, with the knife
    alone, headless, without a world of the pieces.
    """
    demo = importlib.import_module("demos.cutting_demo")
    demonstration = demo.AvocadoCuttingDemonstration(
        headless=True, pit_seed=7, fruit_world=None
    )
    with demonstration.shown():
        demonstration.fruit.hold(pieces=list(demonstration.fruit.pieces))
        yield demonstration


def slicing_stroke(*, knife_strokes: ModuleType, demonstration: Any) -> Any:
    """
    :param knife_strokes: The ``fruit.knife_strokes`` module.
    :param demonstration: A demonstration with the whole avocado lying on the board.
    :return: A downward stroke across the avocado's long axis between the pit and the
        stem, its handle raised and pointing towards the scene's +y.
    """
    return knife_strokes.DownwardStroke(
        through=np.array([0.0, 0.0, 0.09]),
        across_blade=np.array([0.0, 0.0, 1.0]),
        handle_rise=0.2,
        handle_side=demonstration.whole_fruit.rotation().T @ np.array([0.0, 1.0, 0.0]),
    )


def test_downward_stroke_with_its_handle_raised_cuts_through(
    knife_strokes, plain_demonstration
):
    """
    A downward stroke with the knife's handle raised parts the avocado in two.
    """
    plain_demonstration.cut_along(
        stroke=slicing_stroke(
            knife_strokes=knife_strokes, demonstration=plain_demonstration
        )
    )
    assert len(plain_demonstration.fruit.pieces) == 2


def test_downward_stroke_given_its_pieces_looks_only_at_pieces_left_of_the_fruit(
    knife_strokes, plain_demonstration, monkeypatch
):
    """
    A downward stroke given the pieces it may cut asks where a piece lies only while
    that piece is still part of the fruit, also once a piece of it has been cut in two
    while the knife goes down.
    """
    fruit = plain_demonstration.fruit
    whole = plain_demonstration.whole_fruit
    stroke = replace(
        slicing_stroke(knife_strokes=knife_strokes, demonstration=plain_demonstration),
        pieces=list(fruit.pieces),
    )
    blade_path = stroke.blade_path(demonstration=plain_demonstration, fruit_pose=whole)
    next(blade_path)
    fruit.cut(plane=stroke.plane_in(fruit_pose=whole))
    pieces_gone = []
    pose_of = fruit.pose_of

    def pose_of_recording_pieces_gone(*, piece: Any) -> Any:
        if piece not in fruit.pieces:
            pieces_gone.append(piece)
        return pose_of(piece=piece)

    monkeypatch.setattr(fruit, "pose_of", pose_of_recording_pieces_gone)
    next(blade_path)
    assert pieces_gone == []


def test_downward_stroke_holds_the_knife_by_its_handle_side(
    knife_strokes, plain_demonstration
):
    """
    All along a downward stroke given a handle side, the knife's tip points away from
    that side, its handle towards it.
    """
    blade_path = slicing_stroke(
        knife_strokes=knife_strokes, demonstration=plain_demonstration
    ).blade_path(
        demonstration=plain_demonstration,
        fruit_pose=plain_demonstration.whole_fruit,
    )
    tip_away_from_handle_side = {
        bool(blade.along_edge[1] < 0.0) for blade in blade_path
    }
    assert tip_away_from_handle_side == {True}


def test_peeling_stroke_takes_off_the_cap_beyond_its_plane(
    knife_strokes, cutting, plain_demonstration
):
    """
    A peeling stroke along the avocado's long axis, just under its top, takes one cap of
    skin and flesh off and leaves the rest round the pit whole.
    """
    material = cutting.FruitMaterial
    whole = plain_demonstration.fruit.pieces[0]
    upward = plain_demonstration.whole_fruit.rotation().T @ np.array([0.0, 0.0, 1.0])
    cuts = plain_demonstration.cut_along(
        stroke=knife_strokes.PeelingStroke(
            through=np.array([0.0, 0.0, 0.06]) + 0.025 * upward,
            across_blade=upward,
            pieces=[whole],
            towards=np.array([0.0, 0.0, -1.0]),
        )
    )
    strip = {material.FLESH, material.SKIN}
    assert [cut.piece.materials() for cut in cuts] == [strip, strip | {material.PIT}]


def test_level_stroke_round_the_pit_cuts_level_through_its_point_however_the_fruit_lies(
    knife_strokes, cutting
):
    """
    A level stroke round the pit cuts in the level plane through the stroke's point,
    its normal on the side the fruit's own plane faces, however far the fruit is rolled.
    """
    stroke = knife_strokes.LevelStrokeAroundPit(
        through=np.array([0.003, 0.002, 0.0485]),
        across_blade=np.array([-1.0, 0.0, 0.0]),
        approach=np.array([0.0, -1.0, 0.0]),
    )
    rolled = cutting.BodyPose(
        position=np.array([0.1, 0.0, 0.04]),
        quaternion=(
            Rotation.from_rotvec([0.12, 0.0, 0.0])
            * Rotation.from_quat(
                [np.sqrt(0.5), 0.0, np.sqrt(0.5), 0.0], scalar_first=True
            )
        ).as_quat(scalar_first=True),
        velocity=np.zeros(6),
    )
    own_plane = knife_strokes.StrokeAroundPit.plane_in(stroke, fruit_pose=rolled)
    plane = stroke.plane_in(fruit_pose=rolled)
    assert plane.point == pytest.approx(own_plane.point)
    assert plane.normal == pytest.approx([0.0, 0.0, np.sign(own_plane.normal[2])])


# %% taking a part out


def test_separated_pit_is_a_piece_of_its_own_where_it_was(cutting, fruit):
    """
    Taking the pit out makes it a piece that lies where the pit lay.
    """
    pit = cutting.FruitMaterial.PIT
    whole = fruit.pieces[0]
    pit_centre = whole.part_of(material=pit).mass_distribution().centre
    separated = fruit.separate(piece=whole, material=pit)
    assert separated.materials() == {pit}
    assert len(fruit.pieces) == 2
    assert fruit.piece_with(material=pit) is separated
    assert fruit.simulation.data.xipos[
        fruit.simulation.body_id(body_name=separated.body_name)
    ] == pytest.approx(pit_centre, abs=1e-6)
    remaining = next(piece for piece in fruit.pieces if piece is not separated)
    assert remaining.materials() == set(cutting.FruitMaterial) - {pit}


def test_missing_part_is_reported(cutting, fruit):
    """
    Asking a piece for a material it lacks raises the fitting exception.
    """
    pit = cutting.FruitMaterial.PIT
    separated = fruit.separate(piece=fruit.pieces[0], material=pit)
    exceptions = sys.modules["fruit.exceptions"]
    with pytest.raises(exceptions.FruitPartNotFound):
        separated.part_of(material=cutting.FruitMaterial.SKIN)


# %% scooping a region out


@pytest.fixture
def scoop() -> manifold3d.Manifold:
    """
    A small ball in the flesh between the pit and the stem, clear of skin and pit.
    """
    return manifold3d.Manifold.sphere(0.006, 32).translate([0.0, 0.0, 0.085])


def test_carved_flesh_comes_out_as_a_free_piece(cutting, held_fruit, scoop):
    """
    Carving a region out of a held fruit takes the flesh in it out as a free piece and
    leaves the rest held, the volume of the two adding up to the whole.
    """
    flesh = cutting.FruitMaterial.FLESH
    whole = held_fruit.pieces[0]
    whole_volume = whole.volume()
    expected = (whole.part_of(material=flesh).solid ^ scoop).volume()
    carved = held_fruit.carve(piece=whole, region=scoop, materials=frozenset({flesh}))
    rest = next(piece for piece in held_fruit.pieces if piece is not carved)
    assert carved.materials() == {flesh}
    assert carved.volume() == pytest.approx(expected)
    assert not held_fruit.is_held(piece=carved)
    assert held_fruit.is_held(piece=rest)
    assert rest.volume() + carved.volume() == pytest.approx(whole_volume)


def test_region_beside_the_fruit_carves_nothing(cutting, fruit):
    """
    A region that holds no fruit leaves the fruit whole.
    """
    beside = manifold3d.Manifold.sphere(0.006, 32).translate([0.2, 0.0, 0.05])
    assert fruit.carve(piece=fruit.pieces[0], region=beside) is None
    assert len(fruit.pieces) == 1


# %% hinged segments


@pytest.fixture
def hinge_planes(cutting: ModuleType) -> list[Any]:
    """
    Two planes across the avocado's long axis.
    """
    return [
        cutting.CuttingPlane(point=[0.0, 0.0, height], normal=[0.0, 0.0, 1.0])
        for height in (0.04, 0.07)
    ]


@pytest.fixture
def hinged_fruit(fruit: Any, hinge_planes: list[Any]) -> list[Any]:
    """
    The whole avocado hinged along :func:`hinge_planes`, the pit whole in the middle
    segment.
    """
    return fruit.hinge(piece=fruit.pieces[0], planes=hinge_planes)


def test_hinge_cuts_segments_joined_along_each_cut(fruit, hinge_planes, hinged_fruit):
    """
    Hinging the avocado along two planes cuts it into three segments, each joined to the
    next about a line in the plane between them.
    """
    assert len(hinged_fruit) == 3
    for first, second, plane in zip(hinged_fruit, hinged_fruit[1:], hinge_planes):
        for end in fruit.hinge_ends(first=first, second=second):
            assert (end - plane.point) @ plane.normal == pytest.approx(0.0, abs=1e-9)


def test_hinged_segments_stay_joined_while_they_turn(fruit, hinged_fruit):
    """
    Segments set spinning keep each hinge's ends together.
    """
    for number, segment in enumerate(hinged_fruit):
        first_dof = fruit.simulation.model.body_dofadr[
            fruit.simulation.body_id(body_name=segment.body_name)
        ]
        fruit.simulation.data.qvel[first_dof + 3 : first_dof + 6] = [
            0.0,
            0.5 * number,
            0.2,
        ]
    for _ in range(100):
        mujoco.mj_step(fruit.simulation.model, fruit.simulation.data)
    model, data = fruit.simulation.model, fruit.simulation.data
    for joint in range(model.neq):
        ends = [
            data.xpos[body_id] + data.xmat[body_id].reshape(3, 3) @ anchor
            for body_id, anchor in (
                (model.eq_obj1id[joint], model.eq_data[joint][:3]),
                (model.eq_obj2id[joint], model.eq_data[joint][3:6]),
            )
        ]
        assert np.linalg.norm(ends[0] - ends[1]) < 1e-3


def test_pieces_not_hinged_have_no_hinge_ends(fruit, hinged_fruit):
    """
    Asking for the hinge between segments that are not neighbours raises the fitting
    exception.
    """
    exceptions = sys.modules["fruit.exceptions"]
    with pytest.raises(exceptions.PiecesNotHinged):
        fruit.hinge_ends(first=hinged_fruit[0], second=hinged_fruit[2])


# %% gripping a piece


def test_gripped_piece_goes_where_it_is_led(fruit):
    """
    A gripped piece is held, and moves to wherever it is led.
    """
    piece = fruit.pieces[0]
    fruit.grip(pieces=[piece])
    led = fruit.simulation.led_body_pose(body_name=piece.body_name)
    fruit.simulation.move_led_body(
        body_name=piece.body_name,
        position=np.array([0.01, 0.02, 0.03]),
        quaternion=led.quaternion,
    )
    fruit.simulation.step()
    assert fruit.is_held(piece=piece)
    assert fruit.pose_of(piece=piece).position == pytest.approx([0.01, 0.02, 0.03])


def test_gripping_holding_and_releasing_leave_the_model_as_it_is(fruit):
    """
    Gripping, holding and releasing a piece change only where it may move, never the
    simulation's model, so a viewer showing it has nothing to load again.
    """
    piece = fruit.pieces[0]
    model = fruit.simulation.model
    fruit.grip(pieces=[piece])
    fruit.release(pieces=[piece])
    fruit.hold(pieces=[piece])
    fruit.release(pieces=[piece])
    assert fruit.simulation.model is model


def test_released_gripped_piece_moves_freely(cutting, fruit):
    """
    Releasing a gripped piece frees it where it is.
    """
    piece = fruit.pieces[0]
    fruit.grip(pieces=[piece])
    fruit.release(pieces=[piece])
    assert not fruit.is_held(piece=piece)
    start = fruit.pose_of(piece=piece)
    velocity = np.array([0.1, 0.0, 0.0, 0.0, 0.0, 0.0])
    fruit.simulation.put_free_body(
        body_name=piece.body_name,
        pose=cutting.BodyPose(
            position=start.position, quaternion=start.quaternion, velocity=velocity
        ),
    )
    fruit.simulation.step()
    assert fruit.pose_of(piece=piece).position == pytest.approx(
        start.position + velocity[:3] * fruit.simulation.time_step
    )


# %% scooping along a spoon's way


@pytest.fixture
def spoon() -> SpoonInScene:
    """
    The spoon of the scene.
    """
    return SpoonInScene()


@pytest.fixture
def fruit_with_spoon(
    cutting: ModuleType, knife: KnifeInScene, spoon: SpoonInScene
) -> Any:
    """
    The whole solid avocado of :func:`floating_fruit`, free, next to :func:`spoon`.
    """
    return floating_fruit(cutting, knife, [], spoon)


@dataclass
class SpoonWay:
    """
    A straight way for the spoon along the x axis through the flesh between the pit and
    the stem, its bowl's back facing the negative y axis.
    """

    height: float = 0.085
    """
    How far along the avocado's long axis the way lies, in metres.
    """

    side: float = -0.008
    """
    Where along the y axis the way lies, in metres.
    """

    step_length: float = 0.0005
    """
    How far the spoon moves per step, in metres.
    """

    def lead(
        self,
        cutting: ModuleType,
        fruit: Any,
        spoon: SpoonInScene,
        start: float,
        end: float,
    ) -> list[list[Any]]:
        """
        :param cutting: The ``cutting`` module.
        :param fruit: The fruit next to the spoon.
        :param spoon: The spoon.
        :param start: Where along the x axis the spoon starts, in metres.
        :param end: Where it ends.
        :return: The scoops of flesh each step made.
        """
        bowl = cutting.SpoonBowl(
            body_name=spoon.body_name, half_size=spoon.bowl_size, reach=spoon.reach
        )
        mocap_id = fruit.simulation.model.body_mocapid[
            mujoco.mj_name2id(
                fruit.simulation.model, mujoco.mjtObj.mjOBJ_BODY, spoon.body_name
            )
        ]
        fruit.simulation.data.mocap_quat[mocap_id] = [
            np.sqrt(0.5),
            np.sqrt(0.5),
            0.0,
            0.0,
        ]
        made = []
        for along in np.arange(start, end, self.step_length):
            fruit.simulation.data.mocap_pos[mocap_id] = [along, self.side, self.height]
            mujoco.mj_forward(fruit.simulation.model, fruit.simulation.data)
            made.append(
                fruit.scoop_with(
                    bowl=bowl, materials=frozenset({cutting.FruitMaterial.FLESH})
                )
            )
        return made


def test_spoon_led_through_the_flesh_scoops_what_its_bowl_held(
    cutting, fruit_with_spoon, spoon
):
    """
    A spoon led through the flesh and out again scoops nothing until it comes out, then
    the flesh its bowl held on the way, and nothing else.
    """
    way = SpoonWay()
    made = way.lead(cutting, fruit_with_spoon, spoon, -0.05, 0.05)
    scooping_steps = [number for number, scoops in enumerate(made) if scoops]
    assert len(scooping_steps) == 1
    (scooped,) = made[scooping_steps[0]]
    assert scooped.materials() == {cutting.FruitMaterial.FLESH}
    assert not fruit_with_spoon.is_held(piece=scooped)
    corners = fruit_with_spoon.pose_of(piece=scooped).to_world(
        points=scooped.outline.vertices
    )
    _, width, thickness = spoon.bowl_size
    tolerance = 1e-4
    assert corners[:, 1].min() >= way.side - thickness - tolerance
    assert corners[:, 1].max() <= way.side + thickness + spoon.reach + tolerance
    assert np.abs(corners[:, 2] - way.height).max() <= width + tolerance


def test_spoon_stopped_in_the_flesh_scoops_nothing(cutting, fruit_with_spoon, spoon):
    """
    A spoon that goes into the flesh but does not come out again scoops nothing.
    """
    made = SpoonWay().lead(cutting, fruit_with_spoon, spoon, -0.05, 0.0)
    assert not any(made)
    assert len(fruit_with_spoon.pieces) == 1


def test_spoon_beside_the_fruit_scoops_nothing(cutting, fruit_with_spoon, spoon):
    """
    A spoon led past the fruit scoops nothing.
    """
    beside = SpoonWay(side=-0.1)
    made = beside.lead(cutting, fruit_with_spoon, spoon, -0.05, 0.05)
    assert not any(made)
    assert len(fruit_with_spoon.pieces) == 1


# %% what stops a spoon


def bowl_at(cutting: ModuleType, spoon: SpoonInScene, position: np.ndarray) -> Any:
    """
    :param cutting: The ``cutting`` module.
    :param spoon: The spoon.
    :param position: Where the middle of the bowl would be, in metres.
    :return: The bowl and its pose there, unturned.
    """
    bowl = cutting.SpoonBowl(
        body_name=spoon.body_name, half_size=spoon.bowl_size, reach=spoon.reach
    )
    return bowl, cutting.BodyPose(
        position=position,
        quaternion=np.array([1.0, 0.0, 0.0, 0.0]),
        velocity=np.zeros(6),
    )


def test_bowl_in_the_flesh_is_not_blocked(cutting, fruit, spoon):
    """
    A bowl wholly in the flesh can move on when it scoops flesh.
    """
    bowl, pose = bowl_at(cutting, spoon, np.array([0.0, SpoonWay().side, 0.085]))
    flesh = frozenset({cutting.FruitMaterial.FLESH})
    assert not fruit.bowl_blocked(bowl=bowl, pose=pose, materials=flesh)


def test_bowl_reaching_the_skin_is_blocked_when_it_scoops_flesh(cutting, fruit, spoon):
    """
    A bowl reaching into the skin is stopped when it scoops flesh only, and not when it
    scoops the skin too.
    """
    skin = fruit.pieces[0].part_of(material=cutting.FruitMaterial.SKIN).solid
    vertices = skin.to_mesh().vert_properties[:, :3]
    at_height = vertices[np.abs(vertices[:, 2] - 0.085) < 0.002]
    outermost = at_height[np.argmin(at_height[:, 1])]
    bowl, pose = bowl_at(cutting, spoon, outermost)
    flesh = frozenset({cutting.FruitMaterial.FLESH})
    assert fruit.bowl_blocked(bowl=bowl, pose=pose, materials=flesh)
    assert not fruit.bowl_blocked(bowl=bowl, pose=pose)


def test_bowl_reaching_the_pit_is_blocked_whatever_it_scoops(cutting, fruit, spoon):
    """
    A bowl reaching into the pit is stopped even when it scoops every material, as no
    knife cuts the pit.
    """
    pit = fruit.pieces[0].part_of(material=cutting.FruitMaterial.PIT)
    bowl, pose = bowl_at(cutting, spoon, pit.mass_distribution().centre)
    assert fruit.bowl_blocked(
        bowl=bowl, pose=pose, materials=frozenset(cutting.FruitMaterial)
    )


def test_spoon_slides_along_the_skin_in_its_way(cutting, scooping_demo):
    """
    A spoon led deeper than the flesh is thick slides along the skin instead of being
    stopped, and scoops without cutting into the skin.
    """
    demonstration = scooping_demo.AvocadoScoopingDemonstration(
        headless=True, random_pit=None, scoop_rise=-0.008
    )
    skin = cutting.FruitMaterial.SKIN
    whole_skin = demonstration.fruit.pieces[0].part_of(material=skin).solid.volume()
    demonstration.run()
    skin_after = sum(
        piece.part_of(material=skin).solid.volume()
        for piece in demonstration.fruit.pieces
        if skin in piece.materials()
    )
    assert not demonstration.spoon_pass.stopped
    assert demonstration.spoon_pass.scooped.volume() > 0
    assert skin_after == pytest.approx(whole_skin, rel=1e-6)


# %% a random pit


@pytest.fixture
def random_pit(cutting: ModuleType) -> ModuleType:
    """
    The ``random_pit`` module of the avocado demos, imported while :func:`cutting` makes
    their folder importable.
    """
    return importlib.import_module("fruit.random_pit")


def fruit_with_pit(
    cutting: ModuleType, knife: KnifeInScene, pit: Any, seed: int
) -> Any:
    """
    :param cutting: The ``cutting`` module.
    :param knife: The knife to put next to the fruit.
    :param pit: The random pit to give the fruit.
    :param seed: The seed of the random pit.
    :return: The whole solid avocado of :func:`floating_fruit`, with the random pit.
    """
    spec = avocado_spec()
    spec.option.gravity = [0, 0, 0]
    knife.add_to(spec)
    pit.apply_to(spec=spec, body_name="avocado", seed=seed)
    return cutting.CuttableFruit(
        simulation=mujoco_simulation(spec), body_name="avocado"
    )


def pit_and_flesh(cutting: ModuleType, fruit: Any) -> tuple[Any, Any]:
    """
    :param cutting: The ``cutting`` module.
    :param fruit: A whole fruit.
    :return: Its pit and its flesh.
    """
    whole = fruit.pieces[0]
    return (
        whole.part_of(material=cutting.FruitMaterial.PIT),
        whole.part_of(material=cutting.FruitMaterial.FLESH),
    )


def test_random_pit_lies_in_a_cavity_of_the_flesh(cutting, knife, random_pit, fruit):
    """
    A random pit lies elsewhere than the avocado's own, and the flesh leaves room for
    it: the two do not overlap.
    """
    own_pit, _ = pit_and_flesh(cutting, fruit)
    pit, flesh = pit_and_flesh(
        cutting, fruit_with_pit(cutting, knife, random_pit.RandomPit(), 3)
    )
    assert (pit.solid ^ flesh.solid).volume() == pytest.approx(0.0, abs=1e-12)
    assert not np.allclose(
        pit.mass_distribution().centre, own_pit.mass_distribution().centre
    )


def test_same_seed_gives_the_same_pit(cutting, knife, random_pit):
    """
    The same seed gives the same pit, another seed another one.
    """
    pit = random_pit.RandomPit()
    centres = [
        pit_and_flesh(cutting, fruit_with_pit(cutting, knife, pit, seed))[0]
        .mass_distribution()
        .centre
        for seed in (5, 5, 6)
    ]
    assert centres[0] == pytest.approx(centres[1])
    assert not np.allclose(centres[0], centres[2])


def test_pit_too_large_for_the_flesh_is_refused(cutting, knife, random_pit):
    """
    A pit that cannot fit into the flesh raises the fitting exception.
    """
    exceptions = sys.modules["fruit.exceptions"]
    too_large = random_pit.RandomPit(size_range=(1.6, 1.6), attempts=2)
    with pytest.raises(exceptions.PitDoesNotFit):
        fruit_with_pit(cutting, knife, too_large, 0)


def test_points_next_to_the_pit_need_not_be_passed(cutting, fruit):
    """
    Of a section through the pit, the blade need not pass the points next to the pit,
    which it keeps clear of, but has to pass those farther away.
    """
    plane = cutting.CuttingPlane(point=[0.003, 0.002, 0.0485], normal=[1.0, 0.0, 0.0])
    whole = fruit.pieces[0]
    samples = whole.section(
        plane=plane, materials={cutting.FruitMaterial.FLESH, cutting.FruitMaterial.SKIN}
    ).samples(spacing=fruit.sample_spacing)
    reachable = fruit.reachable(piece=whole, plane=plane, samples=samples)
    pit_corners = whole.section(
        plane=plane, materials={cutting.FruitMaterial.PIT}
    ).outline_points()
    distances = np.linalg.norm(
        reachable[:, None, :] - pit_corners[None, :, :], axis=-1
    ).min(axis=1)
    assert 0 < len(reachable) < len(samples)
    assert distances.min() >= fruit.uncuttable_margin


# %% the pieces in a semantic digital twin


@pytest.fixture
def fruit_world(cutting: ModuleType) -> ModuleType:
    """
    The ``fruit_world`` module of the avocado demos, imported while :func:`cutting`
    makes their folder importable.
    """
    return importlib.import_module("integrations.fruit_world")


def move_every_piece(fruit: Any) -> None:
    """
    :param fruit: A fruit whose pieces are all free; each is moved and turned apart.
    """
    model = fruit.simulation.model
    for number, piece in enumerate(fruit.pieces):
        address = model.jnt_qposadr[
            model.body_jntadr[fruit.simulation.body_id(body_name=piece.body_name)]
        ]
        quaternion = np.array([1.0, 0.2 * number, -0.3, 0.1])
        fruit.simulation.data.qpos[address : address + 7] = [
            0.1 * number,
            -0.05,
            0.3,
            *(quaternion / np.linalg.norm(quaternion)),
        ]
    mujoco.mj_forward(model, fruit.simulation.data)


def test_world_holds_a_body_for_each_piece_and_its_parts(
    fruit_world, fruit, slanted_plane
):
    """
    Each piece is a body of the world holding a body for each of its parts; the body of
    a piece that was cut leaves the world with its parts.
    """
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    fruit.cut(plane=slanted_plane)
    mirror.update(fruit=fruit)
    for piece in fruit.pieces:
        body = mirror.body_of(piece=piece)
        assert body.name.name == piece.body_name
        assert {part.name.name for part in body.child_kinematic_structure_entities} == {
            f"{piece.body_name}_{part.material}" for part in piece.parts
        }
    assert len(mirror.world.bodies) == 1 + sum(
        1 + len(piece.parts) for piece in fruit.pieces
    )


def test_piece_bodies_are_where_the_pieces_are(fruit_world, fruit, slanted_plane):
    """
    After the pieces have moved, each piece's body lies where the piece does.
    """
    fruit.cut(plane=slanted_plane)
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    move_every_piece(fruit)
    mirror.update(fruit=fruit)
    for piece in fruit.pieces:
        pose = fruit.pose_of(piece=piece)
        transform = mirror.world.compute_forward_kinematics_np(
            root=mirror.world.root, tip=mirror.body_of(piece=piece)
        )
        assert transform[:3, 3] == pytest.approx(pose.position)
        assert transform[:3, :3] == pytest.approx(pose.rotation())


def test_part_bodies_look_like_the_parts(fruit_world, fruit, slanted_plane):
    """
    The body of each part has the part's shape.
    """
    fruit.cut(plane=slanted_plane)
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    for piece in fruit.pieces:
        bodies = {
            body.name.name: body
            for body in mirror.body_of(piece=piece).child_kinematic_structure_entities
        }
        for part in piece.parts:
            shapes = bodies[f"{piece.body_name}_{part.material}"].visual.shapes
            assert len(shapes) == 1
            assert shapes[0].mesh.volume == pytest.approx(part.solid.volume(), rel=1e-6)


def test_piece_bodies_collide_as_the_pieces_do_in_mujoco(
    fruit_world, fruit, slanted_plane
):
    """
    A piece's body collides through the convex hulls of the geoms the piece collides
    through in MuJoCo.
    """
    fruit.cut(plane=slanted_plane)
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    model = fruit.simulation.model
    for piece in fruit.pieces:
        body_id = fruit.simulation.body_id(body_name=piece.body_name)
        geom_ids = [
            geom_id
            for geom_id in range(model.ngeom)
            if model.geom_bodyid[geom_id] == body_id
            and (model.geom_contype[geom_id] or model.geom_conaffinity[geom_id])
        ]
        volumes = sorted(
            shape.mesh.volume for shape in mirror.body_of(piece=piece).collision.shapes
        )
        expected = sorted(
            fruit.simulation.mesh_in_body_frame(geom_id=geom_id).convex_hull.volume
            for geom_id in geom_ids
        )
        assert volumes == pytest.approx(expected, rel=1e-6)


def test_demonstration_runs_in_mujoco_by_default(scooping_demo):
    """
    A demonstration given no studio builds its scene in MuJoCo, and says so.
    """
    studio = importlib.import_module("demos.studio")
    demonstration = scooping_demo.AvocadoScoopingDemonstration(
        headless=True, random_pit=None
    )
    assert demonstration.studio.simulator_name == studio.SimulatorName.MUJOCO


def test_demonstration_keeps_its_world_in_step_with_the_simulation(scooping_demo):
    """
    Once the update interval has passed, a demonstration's world has a body where each
    piece is.
    """
    demonstration = scooping_demo.AvocadoScoopingDemonstration(
        headless=True, random_pit=None
    )
    fruit = demonstration.fruit
    fruit.release(pieces=[fruit.pieces[0]])
    timestep = fruit.simulation.model.opt.timestep
    for _ in range(round(demonstration.world_update_interval / timestep) + 1):
        demonstration.step()
    mirror = demonstration.fruit_world
    (piece,) = fruit.pieces
    transform = mirror.world.compute_forward_kinematics_np(
        root=mirror.world.root, tip=mirror.body_of(piece=piece)
    )
    assert transform[:3, 3] == pytest.approx(
        fruit.pose_of(piece=piece).position, abs=1e-3
    )


def test_world_builds_no_collision_shapes_of_its_own(fruit_world, fruit, slanted_plane):
    """
    The world leaves checking collisions to MuJoCo: its own collision detector builds no
    shapes for the pieces as they come and go.
    """
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    fruit.cut(plane=slanted_plane)
    mirror.update(fruit=fruit)
    detector = mirror.world.collision_manager.collision_detector
    assert detector.body_to_bullet_object == {}


def test_piece_bodies_weigh_what_the_pieces_weigh(fruit_world, fruit, slanted_plane):
    """
    A piece's body has the piece's mass, centre of mass and inertia.
    """
    fruit.cut(plane=slanted_plane)
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    for piece in fruit.pieces:
        inertial = mirror.body_of(piece=piece).inertial
        distribution = piece.mass_distribution()
        assert inertial.mass == pytest.approx(distribution.mass)
        assert inertial.center_of_mass.to_np()[:3] == pytest.approx(distribution.centre)
        assert inertial.inertia.data == pytest.approx(distribution.inertia)


# %% the scene's equipment in a semantic digital twin


@pytest.fixture
def mirrored_scooping(scooping_demo: ModuleType) -> Any:
    """
    The scooping demonstration, its world keeping the board, the poles and the tools as
    well as the pieces, brought up to date once.
    """
    demonstration = scooping_demo.AvocadoScoopingDemonstration(
        headless=True, random_pit=None
    )
    demonstration.fruit_world.equipment = importlib.import_module(
        "integrations.mirrored_equipment"
    ).MirroredEquipment(scene=demonstration.scene)
    demonstration.update_fruit_world()
    return demonstration


def test_world_holds_a_body_for_each_fixed_shape_and_tool(mirrored_scooping):
    """
    The world holds one body for each shape fixed in the scene and one for each tool, a
    named shape's body and a tool's body called as they are.
    """
    equipment = mirrored_scooping.fruit_world.equipment
    scene = mirrored_scooping.scene
    assert len(equipment.fixed_shape_bodies) == len(scene.shapes)
    assert list(equipment.tool_connections) == [tool.name for tool in scene.tools]
    for shape, body in zip(scene.shapes, equipment.fixed_shape_bodies):
        if shape.name is not None:
            assert body.name.name == shape.name
    world = mirrored_scooping.fruit_world.world
    for body in equipment.fixed_shape_bodies:
        assert body in world.bodies


def test_tool_bodies_follow_the_tools(mirrored_scooping):
    """
    After an update, each tool's body is where the simulation has led the tool.
    """
    simulation = mirrored_scooping.simulation
    for number, tool in enumerate(mirrored_scooping.scene.tools):
        quaternion = np.array([1.0, 0.1 * number, -0.2, 0.3])
        simulation.move_led_body(
            body_name=tool.name,
            position=np.array([0.1 * number, -0.2, 0.3]),
            quaternion=quaternion / np.linalg.norm(quaternion),
        )
    simulation.step()
    mirrored_scooping.update_fruit_world()
    mirror = mirrored_scooping.fruit_world
    for name, connection in mirror.equipment.tool_connections.items():
        pose = simulation.led_body_pose(body_name=name)
        transform = mirror.world.compute_forward_kinematics_np(
            root=mirror.world.root, tip=connection.child
        )
        assert transform[:3, 3] == pytest.approx(pose.position, abs=1e-9)
        assert transform[:3, :3] == pytest.approx(pose.rotation(), abs=1e-9)


def test_fixed_shapes_keep_their_place_size_and_colour(mirrored_scooping):
    """
    Each fixed shape's body, drawn in the world's frame, fills the box around the shape
    and has its material's colour.
    """
    studio = importlib.import_module("demos.studio")
    mirror = mirrored_scooping.fruit_world
    shapes = mirrored_scooping.scene.shapes
    for shape, body in zip(shapes, mirror.equipment.fixed_shape_bodies):
        (drawn,) = body.visual.shapes
        assert drawn.color.to_red_green_blue_opacity() == pytest.approx(
            shape.material.colour
        )
        bounds = drawn.mesh_in_frame(target_frame=mirror.world.root).bounds
        match shape:
            case studio.StudioBox():
                lower = np.array(shape.centre) - shape.half_size
                upper = np.array(shape.centre) + shape.half_size
            case studio.StudioCapsule():
                lower = np.minimum(shape.start, shape.end) - shape.radius
                upper = np.maximum(shape.start, shape.end) + shape.radius
        assert bounds[0] == pytest.approx(lower, abs=1e-6)
        assert bounds[1] == pytest.approx(upper, abs=1e-6)


# %% what the pieces are


def parts_annotated(cutting: ModuleType, annotation: Any) -> dict[Any, Any]:
    """
    :param annotation: The annotation of an avocado or of a piece of one.
    :return: The annotation of each part it has, by the part's material.
    """
    parts = {
        cutting.FruitMaterial.SKIN: annotation.peel,
        cutting.FruitMaterial.FLESH: annotation.flesh,
        cutting.FruitMaterial.PIT: annotation.pit,
    }
    return {material: part for material, part in parts.items() if part is not None}


def test_whole_avocado_is_an_avocado_of_skin_flesh_and_pit(cutting, fruit_world, fruit):
    """
    Before it is cut, the avocado's body is an avocado whose parts are the bodies of its
    skin, flesh and pit.
    """
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    (piece,) = fruit.pieces
    (avocado,) = mirror.world.get_semantic_annotations_by_type(
        semantic_annotation_type=Avocado
    )
    assert avocado.root is mirror.body_of(piece=piece)
    parts = parts_annotated(cutting, avocado)
    assert {material: type(part) for material, part in parts.items()} == {
        cutting.FruitMaterial.SKIN: Peel,
        cutting.FruitMaterial.FLESH: Flesh,
        cutting.FruitMaterial.PIT: Pit,
    }
    assert {material: part.root.name.name for material, part in parts.items()} == {
        part.material: f"{piece.body_name}_{part.material}" for part in piece.parts
    }
    assert (
        mirror.world.get_semantic_annotations_by_type(
            semantic_annotation_type=AvocadoPiece
        )
        == []
    )


def test_pieces_cut_from_the_avocado_are_avocado_pieces_of_their_parts(
    cutting, fruit_world, fruit
):
    """
    Once the pit is taken out, there is no whole avocado any more, but an avocado piece
    for each piece, whose parts are the bodies of the parts the piece has.
    """
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    fruit.separate(piece=fruit.pieces[0], material=cutting.FruitMaterial.PIT)
    mirror.update(fruit=fruit)
    assert (
        mirror.world.get_semantic_annotations_by_type(semantic_annotation_type=Avocado)
        == []
    )
    annotations = {
        annotation.root: annotation
        for annotation in mirror.world.get_semantic_annotations_by_type(
            semantic_annotation_type=AvocadoPiece
        )
    }
    assert len(annotations) == len(fruit.pieces)
    for piece in fruit.pieces:
        parts = parts_annotated(cutting, annotations[mirror.body_of(piece=piece)])
        assert {material: part.root.name.name for material, part in parts.items()} == {
            part.material: f"{piece.body_name}_{part.material}" for part in piece.parts
        }


def test_annotations_of_a_cut_piece_leave_the_world_with_it(
    fruit_world, fruit, slanted_plane
):
    """
    The world holds one annotation for each piece the fruit is in now and for each of
    their parts, and none of a piece that was cut.
    """
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    fruit.cut(plane=slanted_plane)
    mirror.update(fruit=fruit)
    world = mirror.world
    assert sorted(
        annotation.root.name.name for annotation in world.semantic_annotations
    ) == sorted(body.name.name for body in world.bodies if body is not mirror.root)


def test_stored_world_keeps_what_the_pieces_are(cutting, fruit_world, fruit):
    """
    A world of avocado pieces stored in a database comes back with the annotation of
    each piece and its parts.
    """
    from semantic_digital_twin.orm.ormatic_interface import Base, WorldMappingDAO

    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    fruit.separate(piece=fruit.pieces[0], material=cutting.FruitMaterial.PIT)
    mirror.update(fruit=fruit)
    session = Session(create_engine("sqlite:///:memory:"))
    Base.metadata.create_all(bind=session.bind)
    session.add(to_dao(mirror.world))
    session.commit()
    restored = session.scalar(select(WorldMappingDAO)).from_dao()
    session.close()
    assert sorted(
        (
            annotation.root.name.name,
            sorted(parts_annotated(cutting, annotation)),
            sorted(
                part.root.name.name
                for part in parts_annotated(cutting, annotation).values()
            ),
        )
        for annotation in restored.get_semantic_annotations_by_type(
            semantic_annotation_type=AvocadoPiece
        )
    ) == sorted(
        (
            piece.body_name,
            sorted(part.material for part in piece.parts),
            sorted(f"{piece.body_name}_{part.material}" for part in piece.parts),
        )
        for piece in fruit.pieces
    )


# %% the pieces on ROS


@pytest.fixture
def fruit_world_publisher(cutting: ModuleType) -> ModuleType:
    """
    The ``fruit_world_publisher`` module of the avocado demos, which needs ROS 2.
    """
    pytest.importorskip("rclpy")
    return importlib.import_module("integrations.fruit_world_publisher")


def wait_until(condition: Callable[[], bool], timeout: float = 10.0) -> None:
    """
    Wait until a condition holds, as a message on ROS takes a moment to arrive.

    :param condition: The condition.
    :param timeout: How long to wait at most, in seconds.
    """
    deadline = time.monotonic() + timeout
    while not condition() and time.monotonic() < deadline:
        time.sleep(0.05)


def test_names_in_a_demonstrations_world_are_plain_text(scooping_demo):
    """
    Every name in a demonstration's world is a plain string, of no type of the demos, so
    a process without their modules, such as one joining the world over ROS, can read
    it.
    """
    demonstration = scooping_demo.AvocadoScoopingDemonstration(
        headless=True, random_pit=None
    )
    demonstration.fruit_world.update(fruit=demonstration.fruit)
    world = demonstration.fruit_world.world
    names = [entity.name.name for entity in world.bodies] + [
        annotation.name.name for annotation in world.semantic_annotations
    ]
    assert {type(name) for name in names} == {str}


def test_world_joined_over_ros_follows_the_pieces(
    rclpy_node, cutting, fruit_world, fruit_world_publisher, fruit
):
    """
    A world joined over ROS while the avocado is whole gets the pieces it is cut into,
    annotated with their parts, where the pieces are.
    """
    world_fetcher = pytest.importorskip(
        "semantic_digital_twin.adapters.ros.world_fetcher"
    )
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    fruit_world_publisher.FruitWorldPublisher(fruit_world=mirror, node=rclpy_node)
    joined = world_fetcher.join_shared_world(rclpy_node)
    fruit.separate(piece=fruit.pieces[0], material=cutting.FruitMaterial.PIT)
    move_every_piece(fruit)
    mirror.update(fruit=fruit)

    def pieces_joined() -> list[Any]:
        """
        :return: The annotations of the pieces the joined world has now.
        """
        return joined.get_semantic_annotations_by_type(
            semantic_annotation_type=AvocadoPiece
        )

    wait_until(lambda: len(pieces_joined()) == len(fruit.pieces))
    assert sorted(
        (
            annotation.root.name.name,
            sorted(
                part.root.name.name
                for part in parts_annotated(cutting, annotation).values()
            ),
        )
        for annotation in pieces_joined()
    ) == sorted(
        (
            piece.body_name,
            sorted(f"{piece.body_name}_{part.material}" for part in piece.parts),
        )
        for piece in fruit.pieces
    )

    def positions_joined() -> list[np.ndarray]:
        """
        :return: Where each piece's body is in the joined world now.
        """
        return [
            joined.compute_forward_kinematics_np(
                root=joined.root, tip=joined.get_body_by_name(name=piece.body_name)
            )[:3, 3]
            for piece in fruit.pieces
        ]

    expected = [fruit.pose_of(piece=piece).position for piece in fruit.pieces]
    wait_until(lambda: np.allclose(positions_joined(), expected))
    assert np.array(positions_joined()) == pytest.approx(np.array(expected))


def test_frames_of_the_pieces_and_their_parts_are_published(
    rclpy_node, fruit_world, fruit_world_publisher, fruit, slanted_plane
):
    """
    Each piece's body has a frame on ``tf``, and each of its parts' bodies, fixed to it,
    a frame on ``tf_static``.
    """
    qos = pytest.importorskip("rclpy.qos")
    tf_publisher = pytest.importorskip(
        "semantic_digital_twin.adapters.ros.tf_publisher"
    )
    tf_messages = pytest.importorskip("tf2_msgs.msg")
    mirror = fruit_world.FruitWorld()
    publisher = fruit_world_publisher.FruitWorldPublisher(
        fruit_world=mirror, node=rclpy_node
    )
    frames = set()

    def take_frames(message: Any) -> None:
        """
        :param message: Transforms received; their frames are taken down.
        """
        frames.update(transform.child_frame_id for transform in message.transforms)

    rclpy_node.create_subscription(
        tf_messages.TFMessage, publisher.tf_publisher.tf_topic, take_frames, 10
    )
    rclpy_node.create_subscription(
        tf_messages.TFMessage,
        tf_publisher.TfTopic.STATIC,
        take_frames,
        qos.QoSProfile(depth=1, durability=qos.DurabilityPolicy.TRANSIENT_LOCAL),
    )
    fruit.cut(plane=slanted_plane)
    mirror.update(fruit=fruit)
    expected = {
        publisher.tf_publisher.frame_names.preferred_name(entity=body)
        for body in mirror.world.bodies
        if body is not mirror.root
    }
    wait_until(lambda: expected <= frames)
    assert expected <= frames


# %% the pieces in KnowRob


@pytest.fixture(scope="module")
def knowrob_bridge(cutting: ModuleType) -> ModuleType:
    """
    The bridge from a world to KnowRob; skips where KnowRob is not installed.
    """
    if importlib.util.find_spec("knowrob") is None:
        pytest.skip("KnowRob is not installed")
    return importlib.import_module("semantic_digital_twin.adapters.knowrob.bridge")


@pytest.fixture(scope="module")
def knowrob_session(knowrob_bridge: ModuleType) -> Any:
    """
    One KnowRob session for the tests of this module; every bridge forgets what it told
    it when it stops.
    """
    return knowrob_bridge.KnowRobSession.start()


@dataclass(kw_only=True)
class FruitInKnowRob:
    """
    A fruit, the world of its pieces and a bridge telling KnowRob about them.
    """

    fruit: Any
    """
    The fruit.
    """

    mirror: Any
    """
    The world of its pieces.
    """

    bridge: Any
    """
    The bridge from the world to KnowRob.
    """

    def update(self) -> None:
        """
        Bring the world, and so KnowRob, up to date with the fruit.
        """
        self.mirror.update(fruit=self.fruit)


@pytest.fixture
def fruit_in_knowrob(
    knowrob_bridge, knowrob_session, fruit_world, fruit
) -> Iterator[FruitInKnowRob]:
    """
    The whole fruit, told to KnowRob; the bridge is stopped afterwards.
    """
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    bridge = knowrob_bridge.KnowRobBridge(_world=mirror.world, session=knowrob_session)
    yield FruitInKnowRob(fruit=fruit, mirror=mirror, bridge=bridge)
    bridge.stop()


def individual(knowrob_bridge: ModuleType, name: str) -> str:
    """
    :param name: The name of an annotation.
    :return: The IRI KnowRob knows the annotation by.
    """
    return knowrob_bridge.Namespace.INDIVIDUALS.iri(name=name)


def test_knowrob_knows_the_whole_avocado_until_it_is_cut(
    cutting, knowrob_bridge, knowrob_session, fruit_in_knowrob
):
    """
    KnowRob knows the whole avocado as an avocado until it is cut, and then no more.
    """
    whole = fruit_in_knowrob.fruit.pieces[0]
    query = "rdf:type(?avocado, sdt:'Avocado')"
    assert knowrob_session.ask(query=query) == [
        {"?avocado": individual(knowrob_bridge, whole.body_name)}
    ]
    fruit_in_knowrob.fruit.separate(piece=whole, material=cutting.FruitMaterial.PIT)
    fruit_in_knowrob.update()
    assert knowrob_session.ask(query=query) == []


def test_knowrob_knows_each_piece_with_its_parts(
    cutting, knowrob_bridge, knowrob_session, fruit_in_knowrob
):
    """
    Once the pit is taken out, KnowRob knows each piece as an avocado piece that has the
    parts the piece has.
    """
    fruit = fruit_in_knowrob.fruit
    fruit.separate(piece=fruit.pieces[0], material=cutting.FruitMaterial.PIT)
    fruit_in_knowrob.update()
    answers = knowrob_session.ask(
        query="rdf:type(?piece, sdt:'AvocadoPiece'), dul:hasPart(?piece, ?part)"
    )
    assert {(answer["?piece"], answer["?part"]) for answer in answers} == {
        (
            individual(knowrob_bridge, piece.body_name),
            individual(knowrob_bridge, f"{piece.body_name}_{part.material}"),
        )
        for piece in fruit.pieces
        for part in piece.parts
    }


def test_knowrob_follows_the_pieces_over_ros(
    rclpy_node,
    cutting,
    knowrob_bridge,
    knowrob_session,
    fruit_world,
    fruit_world_publisher,
    fruit,
):
    """
    A bridge on a world joined over ROS lets KnowRob follow the pieces as they are cut.
    """
    world_fetcher = pytest.importorskip(
        "semantic_digital_twin.adapters.ros.world_fetcher"
    )
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    fruit_world_publisher.FruitWorldPublisher(fruit_world=mirror, node=rclpy_node)
    joined = world_fetcher.join_shared_world(rclpy_node)
    bridge = knowrob_bridge.KnowRobBridge(_world=joined, session=knowrob_session)
    fruit.separate(piece=fruit.pieces[0], material=cutting.FruitMaterial.PIT)
    mirror.update(fruit=fruit)

    def pieces_known() -> set[str]:
        """
        :return: The avocado pieces KnowRob knows now.
        """
        answers = knowrob_session.ask(query="rdf:type(?piece, sdt:'AvocadoPiece')")
        return {answer["?piece"] for answer in answers}

    expected = {individual(knowrob_bridge, piece.body_name) for piece in fruit.pieces}
    wait_until(lambda: pieces_known() == expected)
    known = pieces_known()
    bridge.stop()
    assert known == expected


# %% how the fruit looks


@pytest.fixture
def appearance(cutting: ModuleType) -> ModuleType:
    """
    The ``appearance`` module of the avocado demos, imported while :func:`cutting` makes
    their folder importable.
    """
    return importlib.import_module("fruit.appearance")


@pytest.fixture
def painted_fruit(
    cutting: ModuleType,
    knife: KnifeInScene,
    texture: ModuleType,
    appearance: ModuleType,
) -> Any:
    """
    The whole solid avocado of :func:`floating_fruit`, free, ripe and painted.
    """
    return floating_fruit(
        cutting,
        knife,
        [],
        fruit_texture=texture.FruitTexture(
            texture=texture.AvocadoTexture(), firmness=15.0, seed=5
        ),
        fruit_appearance=appearance.AvocadoAppearance(),
    )


def painting_colours(painting: np.ndarray, coordinates: np.ndarray) -> np.ndarray:
    """
    :param painting: A painting, its rows from the top down, in 8-bit colours.
    :param coordinates: Texture coordinates in it, along the last axis, from 0 at its
        left edge and bottom to 1 at its right edge and top, wrapping round across.
    :return: The colour of the pixel at each, from 0 to 1.
    """
    height, width, _ = painting.shape
    columns = np.minimum(
        (np.mod(coordinates[..., 0], 1.0) * width).astype(int), width - 1
    )
    rows = np.clip(((1.0 - coordinates[..., 1]) * height).astype(int), 0, height - 1)
    return painting[rows, columns] / 255.0


def equator_inward(cutting: ModuleType, fruit: Any) -> tuple[np.ndarray, np.ndarray]:
    """
    :param cutting: The ``cutting`` module.
    :param fruit: A whole painted fruit.
    :return: The vertices of the outside of its skin within 2 mm of half its length,
        and the unit directions straight into the fruit there.
    """
    skin = fruit.pieces[0].part_of(material=cutting.FruitMaterial.SKIN)
    surface = cutting.FruitPart.triangle_mesh_of(solid=skin.solid)
    shape = fruit.look.shape
    vertices, normals = surface.vertices, surface.vertex_normals
    outward = np.einsum("ij,ij->i", normals, vertices - shape.centre) > 0.0
    middle = np.abs(vertices[:, 2] - shape.length / 2.0) < 0.002
    return vertices[outward & middle], -normals[outward & middle]


def test_painted_fruit_shows_its_paintings_on_every_part(painted_fruit, slanted_plane):
    """
    The geom of every part of the whole fruit, and of every piece cut from it, shows its
    material's painting through texture coordinates at every corner of its mesh.
    """
    for cut in (False, True):
        if cut:
            painted_fruit.cut(plane=slanted_plane)
        model = painted_fruit.simulation.model
        for piece in painted_fruit.pieces:
            for part in piece.parts:
                geom_id = mujoco.mj_name2id(
                    model,
                    mujoco.mjtObj.mjOBJ_GEOM,
                    f"{piece.body_name}_{part.material}",
                )
                mesh_id = model.geom_dataid[geom_id]
                assert (
                    model.mesh_texcoordnum[mesh_id] == 3 * model.mesh_facenum[mesh_id]
                )
                texture_id = model.mat_texid[
                    model.geom_matid[geom_id], mujoco.mjtTextureRole.mjTEXROLE_RGB
                ]
                painting = painted_fruit.look.tissues[part.material].colour
                address = model.tex_adr[texture_id]
                assert np.array_equal(
                    model.tex_data[address : address + painting.size],
                    np.flipud(painting).ravel(),
                )


def test_painting_leaves_the_fruit_as_heavy_as_it_was(cutting, knife, painted_fruit):
    """
    The painted whole fruit weighs and turns what the same fruit does unpainted.
    """
    plain = floating_fruit(cutting, knife, [], fruit_texture=painted_fruit.texture)
    painted_body = painted_fruit.simulation.body_id(
        body_name=painted_fruit.pieces[0].body_name
    )
    plain_body = plain.simulation.body_id(body_name=plain.pieces[0].body_name)
    assert painted_fruit.simulation.model.body_mass[painted_body] == pytest.approx(
        plain.simulation.model.body_mass[plain_body], rel=1e-6
    )
    assert painted_fruit.simulation.model.body_inertia[painted_body] == pytest.approx(
        plain.simulation.model.body_inertia[plain_body], rel=1e-5
    )


def test_depth_under_the_skin_is_how_far_in_from_the_outside(cutting, painted_fruit):
    """
    A point straight in from the outside of the skin, round the middle of the fruit,
    lies as deep under the skin as it lies in from the outside.
    """
    shape = painted_fruit.look.shape
    outside, inward = equator_inward(cutting, painted_fruit)
    for depth in (0.0, 0.003, 0.008):
        assert shape.depths_under_skin(
            points=outside + depth * inward
        ) == pytest.approx(np.full(len(outside), depth), abs=shape.grid_spacing)


def test_flesh_is_painted_by_its_depth_under_the_skin(
    cutting, appearance, painted_fruit
):
    """
    The flesh shows, at each depth under the skin, the colour its painting gives that
    depth, give or take the fibres: green just under the skin, yellow deep inside.
    """
    look = painted_fruit.look
    flesh = look.appearance.flesh
    outside, inward = equator_inward(cutting, painted_fruit)
    for depth in (0.0025, 0.006, 0.014):
        points = outside + depth * inward
        corners = np.repeat(points[:, None, :], 3, axis=1)
        coordinates = flesh.texture_coordinates(
            corners=corners,
            kinds=np.full(len(points), appearance.SurfaceKind.FLAT_CUT),
            normals=np.zeros_like(points),
            shape=look.shape,
        )
        shown = painting_colours(
            look.tissues[cutting.FruitMaterial.FLESH].colour, coordinates
        )
        expected = flesh.depth_colours(
            depths=look.shape.depths_under_skin(points=corners)
        )
        assert (
            np.abs(shown - expected).max() <= 4.0 * flesh.fibre_contrast + 2.0 / 255.0
        )


def test_skin_shows_its_outside_inside_and_cut_faces_in_their_own_bands(
    cutting, appearance, painted_fruit
):
    """
    The outside of the skin, its inside against the flesh and the faces cut through it
    each lie in their own band of the skin's painting.
    """
    look = painted_fruit.look
    skin = look.appearance.skin
    outside, inward = equator_inward(cutting, painted_fruit)
    triangle = np.repeat(outside[:1, None, :], 3, axis=1) + np.array(
        [[0.0, 0.0, 0.0], [0.0, 0.0, 0.001], [0.0, 0.001, 0.0]]
    )
    kinds = appearance.SurfaceKind
    cases = [
        (kinds.OWN, -inward[:1], skin.outside),
        (kinds.OWN, inward[:1], skin.inside),
        (kinds.FLAT_CUT, -inward[:1], skin.cut),
    ]
    for kind, normal, band in cases:
        coordinates = skin.texture_coordinates(
            corners=triangle, kinds=np.array([kind]), normals=normal, shape=look.shape
        )
        rows = band.rows(height=skin.height)
        assert np.all(coordinates[..., 1] <= 1.0 - rows.start / skin.height)
        assert np.all(coordinates[..., 1] >= 1.0 - rows.stop / skin.height)


def test_cut_face_keeps_its_outline_and_gains_points_inside(appearance):
    """
    A square face with a square hole, refined, covers the same area facing the same way,
    has the same outline and has points inside it that it had not.
    """
    outline = np.array([[0.0, 0.0], [0.04, 0.0], [0.04, 0.04], [0.0, 0.04]])
    hole = np.array([[0.015, 0.015], [0.015, 0.025], [0.025, 0.025], [0.025, 0.015]])
    flat = np.concatenate([outline, hole])
    triangles = manifold3d.triangulate([outline, hole])
    vertices = np.column_stack([flat, np.full(len(flat), 0.05)])
    refined_vertices, refined = appearance.CutFaceRefinement().refine(
        vertices=vertices, triangles=triangles
    )

    def outline_edges(face: np.ndarray) -> set[frozenset[int]]:
        """
        :param face: Triangles.
        :return: The edges only one of them has.
        """
        edges = [
            frozenset(edge)
            for edge in np.concatenate(
                [face[:, [0, 1]], face[:, [1, 2]], face[:, [2, 0]]]
            ).tolist()
        ]
        return {edge for edge in edges if edges.count(edge) == 1}

    corners = refined_vertices[refined]
    normals = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    assert len(refined_vertices) > len(vertices)
    assert np.linalg.norm(normals, axis=1).sum() / 2.0 == pytest.approx(
        0.04**2 - 0.01**2, rel=1e-9
    )
    assert np.all(normals[:, 2] > 0.0)
    assert outline_edges(refined) == outline_edges(triangles)


def test_painted_surfaces_of_cut_pieces_are_closed_round_their_parts(
    cutting, painted_fruit, slanted_plane
):
    """
    The painted surface of every part of the pieces of a cut fruit, its cut faces
    refined, is still closed and encloses the part.
    """
    trimesh = pytest.importorskip("trimesh")
    painted_fruit.cut(plane=slanted_plane)
    for piece in painted_fruit.pieces:
        for part in piece.parts:
            surface = painted_fruit.part_surface(part=part)
            closed = trimesh.Trimesh(surface.vertices, surface.triangles)
            assert closed.is_watertight
            assert closed.volume == pytest.approx(part.solid.volume(), rel=1e-6)


def test_piece_keeps_the_painting_of_where_it_lay_in_the_fruit(
    cutting, painted_fruit, slanted_plane
):
    """
    Each triangle of the skin of a piece that the whole fruit's skin had too lies where
    it lay in the painting, though turns past the painting's edge wrap round.
    """
    skin = cutting.FruitMaterial.SKIN

    def painted_triangles(part: Any) -> dict[frozenset, dict[tuple, np.ndarray]]:
        """
        :param part: A skin part.
        :return: Where in the painting each corner of each of its triangles lies, by the
            triangle's corners.
        """
        surface = painted_fruit.part_surface(part=part)
        corners = np.round(surface.vertices[surface.triangles], 7)
        return {
            frozenset(map(tuple, triangle)): {
                tuple(corner): coordinate
                for corner, coordinate in zip(triangle, coordinates)
            }
            for triangle, coordinates in zip(corners, surface.texture_coordinates)
        }

    whole = painted_triangles(painted_fruit.pieces[0].part_of(material=skin))
    painted_fruit.cut(plane=slanted_plane)
    compared = 0
    for piece in painted_fruit.pieces:
        for triangle, corners in painted_triangles(
            piece.part_of(material=skin)
        ).items():
            if triangle not in whole:
                continue
            for corner, coordinate in corners.items():
                difference = coordinate - whole[triangle][corner]
                difference[0] = np.mod(difference[0] + 0.5, 1.0) - 0.5
                assert difference == pytest.approx(np.zeros(2), abs=1e-6)
                compared += 1
    assert compared > 0


def test_solid_sent_as_its_mesh_comes_back_with_its_tolerance(cutting, fruit):
    """
    A cut skin rebuilt from its mesh keeps the tolerance manifold3d gave it, so another
    process cuts and covers it as the solid itself would be.
    """
    (skin,) = fruit.pieces[0].parts_of(
        materials=frozenset({cutting.FruitMaterial.SKIN})
    )
    side, _ = skin.solid.split_by_plane([1.0, 0.3, 0.4], 0.004)
    rebuilt = cutting.SolidMesh.from_solid(solid=side).to_solid()
    assert rebuilt.get_tolerance() == side.get_tolerance()


def test_a_cut_worked_out_in_another_process_makes_what_a_cut_here_makes(
    cutting, painted_fruit, slanted_plane
):
    """
    What another process works out ahead for a cut is what the cut makes here: the same
    parts with the same convex shapes, their cut faces painted as cut faces rather than
    as the fruit's own surface.
    """
    whole = painted_fruit.pieces[0]
    materials = painted_fruit.materials_cut(materials=None)
    plane = slanted_plane.seen_from(pose=painted_fruit.pose_of(piece=whole))
    preparation = cutting.CutPreparation()
    try:
        preparation.begin(
            geometry=painted_fruit.geometry,
            piece=whole,
            plane=plane,
            materials=materials,
        )
        prepared = preparation.take(piece=whole, plane=plane, materials=materials)
    finally:
        preparation.close()
    here = painted_fruit.geometry.split_groups(
        parts=whole.parts, plane=plane, materials=materials
    )

    def surfaces(groups: list[list[Any]]) -> list[list[Any]]:
        return [
            [painted_fruit.part_surface(part=part) for part in group]
            for group in groups
        ]

    assert [[part.material for part in group] for group in prepared.groups] == [
        [part.material for part in group] for group in here
    ]
    for made_there, made_here in zip(
        sum(surfaces(prepared.groups), []), sum(surfaces(here), [])
    ):
        assert np.array_equal(made_there.vertices, made_here.vertices)
        assert np.array_equal(made_there.triangles, made_here.triangles)
        assert np.array_equal(
            made_there.texture_coordinates, made_here.texture_coordinates
        )
    shapes_here = [
        painted_fruit.geometry.collision_shapes(parts=group) for group in here
    ]
    assert [len(shapes) for shapes in prepared.collision_shapes] == [
        len(shapes) for shapes in shapes_here
    ]
    for shapes_there, shapes_made_here in zip(prepared.collision_shapes, shapes_here):
        assert [shape.volume for shape in shapes_there] == pytest.approx(
            [shape.volume for shape in shapes_made_here], rel=1e-6
        )
    for group, shapes, files in zip(here, shapes_here, prepared.mesh_files):
        assert sorted(files.parts) == sorted(part.material for part in group)
        assert len(files.collision) == len(shapes) + sum(
            part.collides_as_is for part in group
        )
        assert all(path.is_file() for path in [*files.collision, *files.parts.values()])


def test_painted_mesh_saves_its_paintings_smaller_at_a_higher_compression_level(
    painted_fruit, tmp_path
):
    skin = painted_fruit.pieces[0].parts[0]
    tissue = painted_fruit.look.tissues[skin.material]
    surface = painted_fruit.part_surface(part=skin)
    sizes = []
    for level in [0, 9]:
        path = tmp_path / f"compressed_{level}.glb"
        surface.painted_mesh(tissue=tissue, compression_level=level).export(path)
        sizes.append(path.stat().st_size)
    assert sizes[0] > sizes[1]


def test_same_seed_paints_the_same_fruit(cutting, texture, appearance, painted_fruit):
    """
    Painted from the same seed, a fruit looks the same; from another, it does not.
    """
    solids = {part.material: part.solid for part in painted_fruit.pieces[0].parts}

    def painted(seed: int) -> Any:
        """
        :param seed: The seed of the fruit.
        :return: How the fruit looks for that seed.
        """
        return appearance.FruitLook.from_solids(
            appearance=painted_fruit.look.appearance,
            solids=solids,
            ripening=0.5,
            generator=texture.DrawnQuantity.APPEARANCE.generator(seed=seed),
        )

    first, again, other = painted(5), painted(5), painted(6)
    for material in solids:
        assert np.array_equal(
            first.tissues[material].colour, again.tissues[material].colour
        )
        assert not np.array_equal(
            first.tissues[material].colour, other.tissues[material].colour
        )


def test_skin_turns_from_green_to_purple_black_as_the_fruit_ripens(
    appearance, painted_fruit
):
    """
    On average, the outside of the skin of an unripe fruit has the unripe colour and
    that of an overripe fruit the ripe colour, when no fruit strays from its ripeness.
    """
    skin = appearance.SkinPainting(colour_spread=0.0)
    for ripening, colour in ((0.0, skin.unripe_colour), (1.0, skin.ripe_colour)):
        look = skin.paint(
            shape=painted_fruit.look.shape,
            ripening=ripening,
            generator=np.random.default_rng(5),
        )
        outside = look.colour[skin.outside.rows(height=skin.height)] / 255.0
        assert outside.reshape(-1, 3).mean(axis=0) == pytest.approx(
            np.asarray(colour.to_red_green_blue()), abs=0.02
        )


# %% the pieces as a USD stage


@dataclass
class StageOfCutFruit:
    """
    A fruit cut in two, its pieces moved apart, and the USD stage written of its world.
    """

    fruit: Any
    """
    The fruit.
    """

    mirror: Any
    """
    The world of its pieces.
    """

    stage: Any
    """
    The stage, read back from its file.
    """

    floor_height: float
    """
    The height of the floor the stage was written with, in metres.
    """


@pytest.fixture
def stage_of_cut_fruit(
    cutting: ModuleType, fruit: Any, slanted_plane: Any, tmp_path: Path
) -> StageOfCutFruit:
    """
    The stage of :class:`StageOfCutFruit`; skipped where USD is not installed.
    """
    usd = pytest.importorskip("pxr.Usd")
    fruit_world = importlib.import_module("integrations.fruit_world")
    fruit_stage = importlib.import_module("integrations.fruit_stage")
    fruit.cut(plane=slanted_plane)
    move_every_piece(fruit)
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    path = tmp_path / "pieces.usda"
    floor_height = 0.02
    fruit_stage.FruitStage(fruit_world=mirror, floor_height=floor_height).write(
        path=path
    )
    return StageOfCutFruit(fruit, mirror, usd.Stage.Open(str(path)), floor_height)


def test_stage_has_a_rigid_body_where_each_piece_is(stage_of_cut_fruit):
    """
    Each piece is a rigid body of the stage, where the piece is, weighing what it
    weighs.
    """
    pxr = pytest.importorskip("pxr")
    fruit = stage_of_cut_fruit.fruit
    for piece in fruit.pieces:
        prim = stage_of_cut_fruit.stage.GetPrimAtPath(f"/World/{piece.body_name}")
        assert prim.HasAPI(pxr.UsdPhysics.RigidBodyAPI)
        transform = pxr.UsdGeom.Xformable(prim).ComputeLocalToWorldTransform(
            pxr.Usd.TimeCode.Default()
        )
        pose = fruit.pose_of(piece=piece)
        assert np.array(transform.ExtractTranslation()) == pytest.approx(
            pose.position, abs=1e-6
        )
        assert np.array(transform.ExtractRotationMatrix()).T == pytest.approx(
            pose.rotation(), abs=1e-5
        )
        mass = pxr.UsdPhysics.MassAPI(prim)
        distribution = piece.mass_distribution()
        assert mass.GetMassAttr().Get() == pytest.approx(distribution.mass, rel=1e-6)
        assert np.array(mass.GetCenterOfMassAttr().Get()) == pytest.approx(
            distribution.centre, abs=1e-6
        )


def test_parts_are_meshes_seen_but_not_collided_with(stage_of_cut_fruit):
    """
    Each part is a mesh of its piece's rigid body with the part's surface, which is seen
    and takes no part in collisions.
    """
    pxr = pytest.importorskip("pxr")
    stage = stage_of_cut_fruit.stage
    for piece in stage_of_cut_fruit.fruit.pieces:
        for part in piece.parts:
            name = f"{piece.body_name}_{part.material}"
            prim = stage.GetPrimAtPath(f"/World/{piece.body_name}/{name}")
            surface = part.triangle_mesh_of(solid=part.solid)
            assert len(pxr.UsdGeom.Mesh(prim).GetPointsAttr().Get()) == len(
                surface.vertices
            )
            assert not prim.HasAPI(pxr.UsdPhysics.CollisionAPI)


def test_pieces_collide_through_convex_hulls(stage_of_cut_fruit):
    """
    Each piece collides through one convex hull per collision shape of its body, which
    is not seen.
    """
    pxr = pytest.importorskip("pxr")
    stage = stage_of_cut_fruit.stage
    for piece in stage_of_cut_fruit.fruit.pieces:
        body = stage_of_cut_fruit.mirror.body_of(piece=piece)
        colliders = [
            prim
            for prim in stage.GetPrimAtPath(
                f"/World/{piece.body_name}"
            ).GetAllChildren()
            if prim.HasAPI(pxr.UsdPhysics.CollisionAPI)
        ]
        assert len(colliders) == len(body.collision.shapes)
        for prim in colliders:
            assert (
                pxr.UsdPhysics.MeshCollisionAPI(prim).GetApproximationAttr().Get()
                == pxr.UsdPhysics.Tokens.convexHull
            )
            assert (
                pxr.UsdGeom.Imageable(prim).GetPurposeAttr().Get()
                == pxr.UsdGeom.Tokens.guide
            )


def test_stage_is_simulated_on_a_floor_under_gravity(stage_of_cut_fruit):
    """
    The stage has a physics scene with gravity and a floor at the given height, in
    metres with z up.
    """
    pxr = pytest.importorskip("pxr")
    stage = stage_of_cut_fruit.stage
    assert pxr.UsdGeom.GetStageMetersPerUnit(stage) == 1.0
    assert pxr.UsdGeom.GetStageUpAxis(stage) == pxr.UsdGeom.Tokens.z
    scenes = [prim for prim in stage.Traverse() if prim.IsA(pxr.UsdPhysics.Scene)]
    assert len(scenes) == 1
    floor = stage.GetPrimAtPath("/World/floor")
    assert floor.HasAPI(pxr.UsdPhysics.CollisionAPI)
    assert not floor.HasAPI(pxr.UsdPhysics.RigidBodyAPI)
    height = (
        pxr.UsdGeom.Xformable(floor)
        .ComputeLocalToWorldTransform(pxr.Usd.TimeCode.Default())
        .ExtractTranslation()[2]
    )
    assert height == pytest.approx(stage_of_cut_fruit.floor_height)


@dataclass
class StageOfPaintedFruit:
    """
    A ripe painted fruit cut round its pit, its halves stuck together, and the USD stage
    written of its world with the fruit.
    """

    fruit: Any
    """
    The fruit.
    """

    mirror: Any
    """
    The world of its pieces.
    """

    stage: Any
    """
    The stage, read back from its file.
    """

    path: Path
    """
    The stage's file.
    """


@pytest.fixture
def stage_of_painted_fruit(
    painted_fruit: Any, slanted_plane: Any, tmp_path: Path
) -> StageOfPaintedFruit:
    """
    The stage of :class:`StageOfPaintedFruit`; skipped where USD is not installed.
    """
    usd = pytest.importorskip("pxr.Usd")
    fruit_world = importlib.import_module("integrations.fruit_world")
    fruit_stage = importlib.import_module("integrations.fruit_stage")
    painted_fruit.cut(plane=slanted_plane)
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=painted_fruit)
    path = tmp_path / "pieces.usda"
    fruit_stage.FruitStage(fruit_world=mirror, fruit=painted_fruit).write(path=path)
    return StageOfPaintedFruit(painted_fruit, mirror, usd.Stage.Open(str(path)), path)


def part_prims(
    stage_of_painted_fruit: StageOfPaintedFruit,
) -> Iterator[tuple[Any, Any, Any]]:
    """
    :param stage_of_painted_fruit: A stage of a painted fruit.
    :return: Each piece of the fruit, one of its parts and the part's mesh on the stage.
    """
    for piece in stage_of_painted_fruit.fruit.pieces:
        for part in piece.parts:
            yield (
                piece,
                part,
                stage_of_painted_fruit.stage.GetPrimAtPath(
                    f"/World/{piece.body_name}/{piece.body_name}_{part.material}"
                ),
            )


def painting_file(mesh: Any) -> Path:
    """
    :param mesh: The prim of a painted part's mesh on a stage.
    :return: The image the material bound to it shows as its diffuse colour.
    """
    pxr = pytest.importorskip("pxr")
    material, _ = pxr.UsdShade.MaterialBindingAPI(mesh).ComputeBoundMaterial()
    surface = pxr.UsdShade.Shader(material.GetSurfaceOutput().GetConnectedSource()[0])
    painting = pxr.UsdShade.Shader(
        surface.GetInput("diffuseColor").GetConnectedSource()[0]
    )
    return Path(painting.GetInput("file").Get().resolvedPath)


def shown_tissue() -> Any:
    """
    :return: The enumeration of the tissues a piece's body shows besides its parts.
    """
    return importlib.import_module("fruit.mujoco_simulation").ShownTissue


def bruised_and_cut(cutting: ModuleType, painted_fruit: Any) -> Any:
    """
    :param cutting: The ``cutting`` module.
    :param painted_fruit: A painted whole avocado.
    :return: The bruise pressed into the avocado at the side of its widest section,
        once the avocado is cut level through it.
    """
    whole = painted_fruit.pieces[0]
    outline = whole.outline.vertices
    middle = (outline.min(axis=0) + outline.max(axis=0)) / 2
    side = outline[np.argmax((outline - middle) @ np.array([1.0, 0.0, 0.0]))]
    bruise = cutting.Bruise(
        point=side, pressure=painted_fruit.texture.bruising_pressure
    )
    painted_fruit.bruises.append(bruise)
    painted_fruit.cut(
        plane=cutting.CuttingPlane(point=side, normal=np.array([0.0, 1.0, 0.0]))
    )
    return bruise


def test_flesh_of_a_cut_piece_shows_brown_where_it_was_bruised(cutting, painted_fruit):
    """
    Each piece cut through a bruise shows the flesh the bruise reaches with the bruise's
    painting, and the rest of its flesh with the flesh's.
    """
    bruise = bruised_and_cut(cutting, painted_fruit)
    ball = cutting.FruitPart.triangle_mesh_of(solid=bruise.region())
    inradius = np.min(
        np.abs(
            np.einsum(
                "ij,ij->i", ball.triangles_center - bruise.point, ball.face_normals
            )
        )
    )
    simulation = painted_fruit.simulation
    model = simulation.model
    flesh_material = model.geom_matid[
        mujoco.mj_name2id(
            model,
            mujoco.mjtObj.mjOBJ_GEOM,
            f"{painted_fruit.pieces[0].body_name}_{cutting.FruitMaterial.FLESH}",
        )
    ]
    assert len(painted_fruit.pieces) == 2
    for piece in painted_fruit.pieces:
        pose = painted_fruit.pose_of(piece=piece)
        geoms = {
            mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, geom): geom
            for geom in range(model.ngeom)
            if model.geom_bodyid[geom] == simulation.body_id(body_name=piece.body_name)
        }
        bruised = geoms[f"{piece.body_name}_{shown_tissue().BRUISE}"]
        assert model.geom_matid[bruised] != flesh_material
        assert model.geom_contype[bruised] == 0
        assert model.geom_conaffinity[bruised] == 0
        for name, inside in (
            (f"{piece.body_name}_{shown_tissue().BRUISE}", True),
            (f"{piece.body_name}_{cutting.FruitMaterial.FLESH}", False),
        ):
            vertices = simulation.mesh_in_body_frame(geom_id=geoms[name]).vertices
            distances = np.linalg.norm(
                pose.to_world(points=vertices)
                - pose.to_world(points=bruise.point[None, :]),
                axis=1,
            )
            if inside:
                assert distances.max() <= bruise.reach * 1.01
            else:
                assert distances.min() >= inradius * 0.99


def test_bruise_shows_in_the_bruise_painting(cutting, painted_fruit):
    """
    The material the bruised flesh is shown with reads the look's bruise painting.
    """
    bruised_and_cut(cutting, painted_fruit)
    model = painted_fruit.simulation.model
    piece = painted_fruit.pieces[0]
    geom = mujoco.mj_name2id(
        model, mujoco.mjtObj.mjOBJ_GEOM, f"{piece.body_name}_{shown_tissue().BRUISE}"
    )
    texture = model.mat_texid[
        model.geom_matid[geom], mujoco.mjtTextureRole.mjTEXROLE_RGB
    ]
    colour = painted_fruit.look.bruise.colour
    height, width, channels = colour.shape
    stored = model.tex_data[
        model.tex_adr[texture] : model.tex_adr[texture] + height * width * channels
    ].reshape(height, width, channels)
    assert np.array_equal(stored, np.flipud(colour))


def test_unbruised_piece_shows_no_bruise(cutting, painted_fruit, slanted_plane):
    """
    Pieces cut from a fruit nothing has bruised show no bruised flesh.
    """
    painted_fruit.cut(plane=slanted_plane)
    names = {
        mujoco.mj_id2name(
            painted_fruit.simulation.model, mujoco.mjtObj.mjOBJ_GEOM, geom
        )
        for geom in range(painted_fruit.simulation.model.ngeom)
    }
    assert not any(
        name and name.endswith(f"_{shown_tissue().BRUISE}") for name in names
    )


def test_painted_parts_show_their_paintings_on_the_stage(stage_of_painted_fruit):
    """
    Every part's mesh is bound to a preview surface whose diffuse colour reads its
    material's painting, written next to the stage, at one texture coordinate and one
    normal per point of the mesh.
    """
    pxr = pytest.importorskip("pxr")
    image = pytest.importorskip("PIL.Image")
    look = stage_of_painted_fruit.fruit.look
    for piece, part, prim in part_prims(stage_of_painted_fruit):
        mesh = pxr.UsdGeom.Mesh(prim)
        points = len(mesh.GetPointsAttr().Get())
        coordinates = pxr.UsdGeom.PrimvarsAPI(prim).GetPrimvar("st")
        assert coordinates.GetInterpolation() == pxr.UsdGeom.Tokens.vertex
        assert len(coordinates.Get()) == points
        assert mesh.GetNormalsInterpolation() == pxr.UsdGeom.Tokens.vertex
        assert len(mesh.GetNormalsAttr().Get()) == points
        assert np.array_equal(
            np.asarray(image.open(painting_file(prim)).convert("RGB")),
            look.tissues[part.material].colour,
        )


def test_stage_labels_each_piece_and_part_with_what_it_is(stage_of_painted_fruit):
    """
    Each piece and part carries its kind as a semantic label, and its annotation's
    class, firmness and ripeness in the semantic digital twin's namespace.
    """
    pxr = pytest.importorskip("pxr")
    stage = stage_of_painted_fruit.stage
    texture_of_fruit = stage_of_painted_fruit.fruit.texture
    labels = {AvocadoPiece: "avocado_piece", Peel: "peel", Flesh: "flesh", Pit: "pit"}
    for piece, annotation in stage_of_painted_fruit.mirror.annotations.items():
        prim = stage.GetPrimAtPath(f"/World/{piece.body_name}")
        prims = [(prim, annotation)] + [
            (
                stage.GetPrimAtPath(f"/World/{piece.body_name}/{part.root.name.name}"),
                part,
            )
            for part in annotation.parts
        ]
        for labelled, labelled_annotation in prims:
            assert list(
                pxr.UsdSemantics.LabelsAPI(labelled, "class").GetLabelsAttr().Get()
            ) == [labels[type(labelled_annotation)]]
            assert (
                labelled.GetAttribute("sdt:class").Get()
                == type(labelled_annotation).__name__
            )
        assert prim.GetAttribute("sdt:firmness").Get() == pytest.approx(
            texture_of_fruit.firmness, rel=1e-6
        )
        assert prim.GetAttribute("sdt:ripenessStage").Get() == (
            texture_of_fruit.ripeness.stage.name.lower()
        )


def test_pieces_collide_as_slippery_and_as_soft_as_the_fruit(stage_of_painted_fruit):
    """
    The convex shapes of each piece are bound to a physics material as slippery as the
    fruit, whose compliant contact sinks in as far per newton as the standard press and
    is critically damped for the piece's mass.
    """
    pxr = pytest.importorskip("pxr")
    piece_prim_name = importlib.import_module("integrations.fruit_prims").PiecePrimName
    fruit = stage_of_painted_fruit.fruit
    texture_of_fruit = fruit.texture
    stiffness = texture_of_fruit.firmness / texture_of_fruit.texture.press_depth
    for piece in fruit.pieces:
        body = stage_of_painted_fruit.mirror.body_of(piece=piece)
        colliders = [
            prim
            for prim in stage_of_painted_fruit.stage.GetPrimAtPath(
                f"/World/{piece.body_name}"
            ).GetAllChildren()
            if prim.HasAPI(pxr.UsdPhysics.CollisionAPI)
            and prim.GetName().startswith(f"{piece_prim_name.COLLISION}_")
        ]
        assert len(colliders) == len(body.collision.shapes)
        for collider in colliders:
            material, _ = pxr.UsdShade.MaterialBindingAPI(
                collider
            ).ComputeBoundMaterial("physics")
            physics = pxr.UsdPhysics.MaterialAPI(material.GetPrim())
            assert physics.GetDynamicFrictionAttr().Get() == pytest.approx(
                fruit.simulation.sliding_friction
            )
            assert physics.GetStaticFrictionAttr().Get() == pytest.approx(
                fruit.simulation.sliding_friction
            )
            prim = material.GetPrim()
            assert "PhysxMaterialAPI" in (
                prim.GetMetadata("apiSchemas").GetAddedOrExplicitItems()
            )
            assert prim.GetAttribute(
                "physxMaterial:compliantContactStiffness"
            ).Get() == pytest.approx(stiffness, rel=1e-6)
            assert prim.GetAttribute(
                "physxMaterial:compliantContactDamping"
            ).Get() == pytest.approx(
                2.0 * np.sqrt(stiffness * body.inertial.mass), rel=1e-6
            )


def test_cores_of_the_convex_shapes_collide_more_stiffly(stage_of_painted_fruit):
    """
    Each core on the stage lies inside the convex shape of its number and is bound to a
    physics material as many times stiffer as the stage's prims make it, critically
    damped for the piece's mass.
    """
    pxr = pytest.importorskip("pxr")
    fruit_prims = importlib.import_module("integrations.fruit_prims")
    piece_prim_name = fruit_prims.PiecePrimName
    core_stiffening = fruit_prims.FruitPrims(
        stage=stage_of_painted_fruit.stage, paintings_folder=Path()
    ).core_stiffening
    fruit = stage_of_painted_fruit.fruit
    texture_of_fruit = fruit.texture
    stiffness = texture_of_fruit.firmness / texture_of_fruit.texture.press_depth
    cores = 0
    for piece in fruit.pieces:
        body = stage_of_painted_fruit.mirror.body_of(piece=piece)
        piece_prim = stage_of_painted_fruit.stage.GetPrimAtPath(
            f"/World/{piece.body_name}"
        )
        for prim in piece_prim.GetAllChildren():
            if not (
                prim.HasAPI(pxr.UsdPhysics.CollisionAPI)
                and prim.GetName().startswith(f"{piece_prim_name.CORE}_")
            ):
                continue
            cores += 1
            number = prim.GetName().removeprefix(f"{piece_prim_name.CORE}_")
            shape = pxr.UsdGeom.Mesh(
                piece_prim.GetChild(f"{piece_prim_name.COLLISION}_{number}")
            )
            core_extent = np.array(pxr.UsdGeom.Mesh(prim).GetExtentAttr().Get())
            shape_extent = np.array(shape.GetExtentAttr().Get())
            assert np.all(core_extent[0] > shape_extent[0])
            assert np.all(core_extent[1] < shape_extent[1])
            material, _ = pxr.UsdShade.MaterialBindingAPI(prim).ComputeBoundMaterial(
                "physics"
            )
            assert material.GetPrim().GetAttribute(
                "physxMaterial:compliantContactStiffness"
            ).Get() == pytest.approx(core_stiffening * stiffness, rel=1e-6)
            assert material.GetPrim().GetAttribute(
                "physxMaterial:compliantContactDamping"
            ).Get() == pytest.approx(
                2.0 * np.sqrt(core_stiffening * stiffness * body.inertial.mass),
                rel=1e-6,
            )
    assert cores > 0


def test_halves_stuck_together_are_joined_until_pulled_apart(stage_of_painted_fruit):
    """
    Each two pieces stuck together are joined by a fixed joint at the point they stick
    at, which breaks under the force and torque their adhesion bears.
    """
    pxr = pytest.importorskip("pxr")
    stage = stage_of_painted_fruit.stage
    adhesions = stage_of_painted_fruit.fruit.adhesions
    joints = [prim for prim in stage.Traverse() if prim.IsA(pxr.UsdPhysics.FixedJoint)]
    assert sorted(joint.GetName() for joint in joints) == sorted(
        adhesion.name for adhesion in adhesions
    )
    for adhesion in adhesions:
        joint = pxr.UsdPhysics.FixedJoint(
            stage.GetPrimAtPath(f"/World/adhesions/{adhesion.name}")
        )
        assert joint.GetBody0Rel().GetTargets() == [
            pxr.Sdf.Path(f"/World/{adhesion.held}")
        ]
        assert joint.GetBody1Rel().GetTargets() == [
            pxr.Sdf.Path(f"/World/{adhesion.holder}")
        ]
        assert np.array(joint.GetLocalPos0Attr().Get()) == pytest.approx(
            adhesion.anchor, abs=1e-7
        )
        assert joint.GetBreakForceAttr().Get() == pytest.approx(
            adhesion.break_force, rel=1e-6
        )
        assert joint.GetBreakTorqueAttr().Get() == pytest.approx(
            adhesion.break_torque, rel=1e-6
        )


def test_stage_is_lit_from_all_round_and_from_one_side(stage_of_painted_fruit):
    """
    The stage has a light from all round and one from one side, as bright as the stage
    was told.
    """
    pxr = pytest.importorskip("pxr")
    fruit_stage = importlib.import_module("integrations.fruit_stage")
    told = fruit_stage.FruitStage(fruit_world=stage_of_painted_fruit.mirror)
    stage = stage_of_painted_fruit.stage
    sky = pxr.UsdLux.DomeLight(stage.GetPrimAtPath(fruit_stage.StagePath.SKY))
    sun = pxr.UsdLux.DistantLight(stage.GetPrimAtPath(fruit_stage.StagePath.SUN))
    assert sky.GetIntensityAttr().Get() == pytest.approx(told.sky_intensity)
    assert sun.GetIntensityAttr().Get() == pytest.approx(told.sun_intensity)


def test_semantic_digital_twin_reads_the_painted_pieces_back(
    cutting, knife, appearance, slanted_plane, tmp_path
):
    """
    The semantic digital twin's USD parser reads a stage of painted pieces that stick
    nowhere into one body per piece, labelled as an avocado piece and painted.
    """
    pytest.importorskip("pxr.UsdSemantics")
    pxr = pytest.importorskip("pxr")
    parser = importlib.import_module("semantic_digital_twin.adapters.usd.parser")
    labels = importlib.import_module(
        "semantic_digital_twin.semantic_annotations.usd_semantics"
    )
    trimesh = pytest.importorskip("trimesh")
    fruit_world = importlib.import_module("integrations.fruit_world")
    fruit_stage = importlib.import_module("integrations.fruit_stage")
    fruit = floating_fruit(
        cutting, knife, [], fruit_appearance=appearance.AvocadoAppearance()
    )
    fruit.cut(plane=slanted_plane)
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=fruit)
    path = tmp_path / "pieces.usda"
    fruit_stage.FruitStage(fruit_world=mirror, fruit=fruit).write(path=path)
    world = parser.USDComponentParser(
        stage=pxr.Usd.Stage.Open(str(path)), prefix="read"
    ).create_world()
    for piece in fruit.pieces:
        [body] = [
            body for body in world.bodies if body.name.name == str(piece.body_name)
        ]
        [annotation] = [
            annotation
            for annotation in world.semantic_annotations
            if isinstance(annotation, labels.USDSemanticLabels)
            and annotation.root is body
        ]
        assert annotation.labels == ["avocado_piece"]
        painted = [
            shape
            for shape in body.visual.shapes
            if isinstance(shape.mesh.visual, trimesh.visual.TextureVisuals)
        ]
        assert len(painted) == len(piece.parts)


def test_core_of_a_convex_shape_lies_the_given_depth_inside_it(cutting, tmp_path):
    """
    The core of a box of 40 mm is the box of 20 mm in its middle, 10 mm inside each
    face, closed and facing outward, and a slab thinner than twice the depth has none,
    which leaves the box's core as it is.
    """
    usd = pytest.importorskip("pxr.Usd")
    trimesh = pytest.importorskip("trimesh")
    prims = importlib.import_module("integrations.fruit_prims").FruitPrims(
        stage=usd.Stage.CreateInMemory(), paintings_folder=tmp_path
    )
    slab = trimesh.creation.box(extents=[0.04, 0.04, 0.015])
    box = trimesh.creation.box(extents=[0.04] * 3)
    slab_core, box_core = prims.cores_of(surfaces=[slab, box], depth=0.01)
    assert slab_core is None
    assert box_core.bounds == pytest.approx(
        np.array([[-0.01] * 3, [0.01] * 3]), abs=1e-9
    )
    assert box_core.volume == pytest.approx(0.02**3)


# %% every stage of ripeness side by side on a stage


@dataclass(kw_only=True)
class RipenessLineupOnStage:
    """
    The lineup of a whole avocado at each stage of ripeness, written to a file and read
    back.
    """

    lineup: Any
    """
    The lineup.
    """

    stage: Any
    """
    The stage of its file, read back.
    """

    path: Path
    """
    Its file.
    """


@pytest.fixture(scope="module")
def ripeness_lineup_on_stage(
    cutting: ModuleType, tmp_path_factory: pytest.TempPathFactory
) -> RipenessLineupOnStage:
    """
    The lineup of :class:`RipenessLineupOnStage`, grown from seed 5; skipped where USD
    is not installed.
    """
    usd = pytest.importorskip("pxr.Usd")
    export_ripeness_to_usd = importlib.import_module(
        "integrations.export_ripeness_to_usd"
    )
    lineup = export_ripeness_to_usd.RipenessLineup(pit_seed=5)
    path = tmp_path_factory.mktemp("lineup") / "avocado_ripeness.usda"
    lineup.write(path=path)
    return RipenessLineupOnStage(
        lineup=lineup, stage=usd.Stage.Open(str(path)), path=path
    )


def lineup_avocados(
    ripeness_lineup_on_stage: RipenessLineupOnStage,
) -> dict[RipenessStage, Any]:
    """
    :param ripeness_lineup_on_stage: A lineup read back from its file.
    :return: The rigid body of each avocado on its stage, by the stage of ripeness it is
        labelled with; one body per stage.
    """
    pxr = pytest.importorskip("pxr")
    bodies = [
        prim
        for prim in ripeness_lineup_on_stage.stage.Traverse()
        if prim.HasAPI(pxr.UsdPhysics.RigidBodyAPI)
    ]
    avocados = {
        RipenessStage[prim.GetAttribute("sdt:ripenessStage").Get().upper()]: prim
        for prim in bodies
    }
    assert len(avocados) == len(bodies)
    return avocados


def test_lineup_holds_a_whole_avocado_from_the_middle_of_each_stage_of_ripeness(
    ripeness_lineup_on_stage,
):
    """
    The lineup holds one whole avocado at each stage of ripeness, as firm as the middle
    of that stage.
    """
    texture_over_ripening = ripeness_lineup_on_stage.lineup.texture
    avocados = lineup_avocados(ripeness_lineup_on_stage)
    assert set(avocados) == set(RipenessStage)
    for ripeness_stage, avocado in avocados.items():
        assert avocado.GetAttribute("sdt:class").Get() == Avocado.__name__
        assert avocado.GetAttribute("sdt:firmness").Get() == pytest.approx(
            texture_over_ripening.firmness(ripeness=ripeness_stage.value.center()),
            rel=1e-6,
        )


def test_lineup_lays_the_avocados_apart_in_a_row_on_one_floor_in_one_light(
    ripeness_lineup_on_stage,
):
    """
    The avocados lie apart in a row, from unripe to overripe, on the stage's one floor,
    in its one physics scene, lit from all round and from one side once; the floors,
    lights and physics scenes of their own stages are left out.
    """
    pxr = pytest.importorskip("pxr")
    fruit_stage = importlib.import_module("integrations.fruit_stage")
    avocados = lineup_avocados(ripeness_lineup_on_stage)
    bounds = pxr.UsdGeom.BBoxCache(
        pxr.Usd.TimeCode.Default(), [pxr.UsdGeom.Tokens.default_]
    )
    extents = [
        bounds.ComputeWorldBound(avocados[ripeness_stage]).ComputeAlignedRange()
        for ripeness_stage in RipenessStage
    ]
    for nearer, further in zip(extents, extents[1:]):
        assert nearer.GetMax()[1] < further.GetMin()[1]
    prims = list(ripeness_lineup_on_stage.stage.Traverse())
    for kind in (pxr.UsdPhysics.Scene, pxr.UsdLux.DomeLight, pxr.UsdLux.DistantLight):
        assert sum(prim.IsA(kind) for prim in prims) == 1
    seen_colliders = [
        prim.GetPath()
        for prim in prims
        if prim.HasAPI(pxr.UsdPhysics.CollisionAPI)
        and pxr.UsdGeom.Imageable(prim).ComputePurpose() != pxr.UsdGeom.Tokens.guide
    ]
    assert seen_colliders == [pxr.Sdf.Path(fruit_stage.StagePath.FLOOR)]


def test_lineup_shows_the_skin_of_a_riper_avocado_darker(ripeness_lineup_on_stage):
    """
    Each avocado's skin shows a painting written into the folder next to the lineup's
    file, darker the riper the avocado.
    """
    image = pytest.importorskip("PIL.Image")
    avocados = lineup_avocados(ripeness_lineup_on_stage)
    paintings = []
    for ripeness_stage in RipenessStage:
        [skin] = [
            part
            for part in avocados[ripeness_stage].GetChildren()
            if part.GetAttribute("sdt:class").Get() == Peel.__name__
        ]
        paintings.append(painting_file(skin))
    folder = ripeness_lineup_on_stage.path.with_suffix("")
    assert all(painting.is_relative_to(folder) for painting in paintings)
    brightness = [
        np.asarray(image.open(painting).convert("RGB")).mean() for painting in paintings
    ]
    assert np.all(np.diff(brightness) < 0)


# %% the texture over ripening


@pytest.fixture
def texture(cutting: ModuleType) -> ModuleType:
    """
    The ``texture`` module of the avocado demos, imported while :func:`cutting` makes
    their folder importable.
    """
    return importlib.import_module("fruit.texture")


def texture_properties(texture: ModuleType) -> dict[str, Any]:
    """
    :param texture: The ``texture`` module.
    :return: Each property of the default texture over ripening, by its name.
    """
    defaults = texture.AvocadoTexture()
    return {
        name: value
        for name, value in vars(defaults).items()
        if isinstance(value, texture.TextureProperty)
    }


def test_properties_run_from_hard_to_overripe(texture):
    """
    Each property has its hard value in a fruit as firm as a hard one and its overripe
    value in a fruit as firm as an overripe one.
    """
    defaults = texture.AvocadoTexture()
    assert defaults.softening(firmness=defaults.hard_firmness) == 0.0
    assert defaults.softening(firmness=defaults.overripe_firmness) == 1.0
    for texture_property in texture_properties(texture).values():
        assert texture_property.value_at(softening=0.0) == pytest.approx(
            texture_property.when_hard
        )
        assert texture_property.value_at(softening=1.0) == pytest.approx(
            texture_property.when_overripe
        )


def test_riper_fruit_has_softer_material(texture):
    """
    Of two fruits drawn from one seed, the softer has the weaker flesh, skin and hold on
    its pit, property by property.
    """
    defaults = texture.AvocadoTexture()
    hard, ripe = (
        texture.FruitTexture(texture=defaults, firmness=firmness, seed=3)
        for firmness in (150.0, 12.0)
    )
    for name in texture_properties(texture):
        assert getattr(ripe, name) < getattr(hard, name)


def test_stage_follows_firmness(texture):
    """
    A fruit as firm as where a stage of ripeness begins is at that stage; a fruit at
    least as firm as a hard one has not started ripening, and one at most as firm as an
    overripe one has ended it.
    """
    defaults = texture.AvocadoTexture()
    for stage, firmness in defaults.stage_firmness.items():
        assert defaults.ripeness(firmness=firmness).stage == stage
    for firmness in (defaults.hard_firmness, 2.0 * defaults.hard_firmness):
        ripeness = defaults.ripeness(firmness=firmness)
        assert ripeness.value.lower == Ripeness.scale.lower
    for firmness in (defaults.overripe_firmness, 0.5 * defaults.overripe_firmness):
        ripeness = defaults.ripeness(firmness=firmness)
        assert ripeness.value.upper == Ripeness.scale.upper


def test_firmness_undoes_ripeness(texture):
    """
    A fruit as ripe as one of some firmness between hard and overripe is that firm, and
    where a stage of ripeness begins it is as firm as that stage begins.
    """
    defaults = texture.AvocadoTexture()
    for firmness in np.geomspace(defaults.hard_firmness, defaults.overripe_firmness, 9):
        ripeness = defaults.ripeness(firmness=firmness)
        assert defaults.firmness(ripeness=ripeness.value.lower) == pytest.approx(
            firmness
        )
    for stage, firmness in defaults.stage_firmness.items():
        assert defaults.firmness(ripeness=stage.value.lower) == pytest.approx(firmness)


def test_same_seed_gives_the_same_fruit(texture):
    """
    A fruit of random ripeness drawn twice from one seed is the same fruit, and as firm
    as a fruit can be between hard and overripe.
    """
    defaults = texture.AvocadoTexture()
    first, second = (
        texture.FruitTexture.random(texture=defaults, seed=11) for _ in range(2)
    )
    assert first == second
    assert defaults.overripe_firmness <= first.firmness <= defaults.hard_firmness


def test_texture_round_trips_through_json(texture):
    """
    A texture over ripening written to JSON and read back is the same, as a calibration
    file stores it.
    """
    defaults = texture.AvocadoTexture()
    assert from_json(to_json(defaults)) == defaults


# %% pieces that stick together


@pytest.fixture
def ripe_fruit(cutting: ModuleType, knife: KnifeInScene, texture: ModuleType) -> Any:
    """
    The whole solid avocado of :func:`floating_fruit`, free and ripe.
    """
    fruit = floating_fruit(cutting, knife, [])
    fruit.texture = texture.FruitTexture(
        texture=texture.AvocadoTexture(), firmness=15.0, seed=5
    )
    return fruit


def pull_apart(fruit: Any, adhesion: Any, force: float, torque: float) -> bool:
    """
    :param fruit: A fruit whose pieces float without gravity.
    :param adhesion: One of its adhesions.
    :param force: The force in newtons pulling the two pieces apart along x.
    :param torque: The torque in newton metres twisting them apart about x.
    :return: Whether the adhesion broke within 0.2 s.
    """
    model = fruit.simulation.model
    for step in range(round(0.2 / model.opt.timestep)):
        data = fruit.simulation.data
        for name, sign in ((adhesion.held, 1.0), (adhesion.holder, -1.0)):
            body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, name)
            data.xfrc_applied[body_id] = sign * np.array(
                [force, 0.0, 0.0, torque, 0.0, 0.0]
            )
        mujoco.mj_step(model, data)
        if adhesion in fruit.break_adhesions():
            return True
    return False


def test_halves_cut_round_the_pit_stick_together(cutting, ripe_fruit, slanted_plane):
    """
    The half without the pit sticks to the half the pit stays in.
    """
    halves = ripe_fruit.cut(plane=slanted_plane)
    pit = cutting.FruitMaterial.PIT
    with_pit = next(piece for piece in halves if pit in piece.materials())
    without_pit = next(piece for piece in halves if pit not in piece.materials())
    assert [(adhesion.held, adhesion.holder) for adhesion in ripe_fruit.adhesions] == [
        (without_pit.body_name, with_pit.body_name)
    ]


def test_halves_hold_under_a_light_pull(ripe_fruit, slanted_plane):
    """
    Pulled apart by a fifth of what their adhesion bears, the halves stay together.
    """
    ripe_fruit.cut(plane=slanted_plane)
    adhesion = ripe_fruit.adhesions[0]
    assert not pull_apart(ripe_fruit, adhesion, 0.2 * adhesion.break_force, 0.0)
    assert ripe_fruit.adhesions == [adhesion]


def test_halves_come_apart_under_a_hard_pull(ripe_fruit, slanted_plane):
    """
    Pulled apart by twice what their adhesion bears, the halves come apart.
    """
    ripe_fruit.cut(plane=slanted_plane)
    adhesion = ripe_fruit.adhesions[0]
    assert pull_apart(ripe_fruit, adhesion, 2.0 * adhesion.break_force, 0.0)
    assert ripe_fruit.adhesions == []


def test_twist_separates_the_halves(ripe_fruit, slanted_plane):
    """
    Twisted against each other by twice the torque that frees the pit, the halves come
    apart.
    """
    ripe_fruit.cut(plane=slanted_plane)
    adhesion = ripe_fruit.adhesions[0]
    assert pull_apart(ripe_fruit, adhesion, 0.0, 2.0 * adhesion.break_torque)


def test_harder_fruit_holds_its_pit_more_firmly(cutting, knife, texture, slanted_plane):
    """
    The halves of a hard fruit take more to twist apart than those of a ripe one.
    """
    torques = []
    for firmness in (150.0, 12.0):
        fruit = floating_fruit(cutting, knife, [])
        fruit.texture = texture.FruitTexture(
            texture=texture.AvocadoTexture(), firmness=firmness, seed=5
        )
        fruit.cut(plane=slanted_plane)
        torques.append(fruit.adhesions[0].break_torque)
    assert torques[0] > torques[1]


def test_pit_taken_out_sticks_in_both_halves(cutting, ripe_fruit, slanted_plane):
    """
    The pit separated from its half sticks to that half and to the other half, whose
    flesh also touches it, and the halves no longer stick to each other.
    """
    halves = ripe_fruit.cut(plane=slanted_plane)
    pit_material = cutting.FruitMaterial.PIT
    with_pit = next(piece for piece in halves if pit_material in piece.materials())
    other = next(piece for piece in halves if piece is not with_pit)
    pit = ripe_fruit.separate(piece=with_pit, material=pit_material)
    rest = next(piece for piece in ripe_fruit.pieces if piece not in (pit, other))
    assert {(adhesion.held, adhesion.holder) for adhesion in ripe_fruit.adhesions} == {
        (pit.body_name, rest.body_name),
        (other.body_name, pit.body_name),
    }


def test_piece_moved_away_by_hand_tears_off(cutting, ripe_fruit, slanted_plane):
    """
    A half gripped and moved away, which no force stops, tears off the other.
    """
    ripe_fruit.cut(plane=slanted_plane)
    adhesion = ripe_fruit.adhesions[0]
    held = ripe_fruit.piece_named(body_name=adhesion.held)
    ripe_fruit.grip(pieces=[held])
    led = ripe_fruit.simulation.led_body_pose(body_name=held.body_name)
    ripe_fruit.simulation.move_led_body(
        body_name=held.body_name,
        position=led.position + [0.0, 0.0, 2 * adhesion.break_distance],
        quaternion=led.quaternion,
    )
    ripe_fruit.simulation.step()
    assert ripe_fruit.break_adhesions() == [adhesion]


def test_fruit_without_texture_sticks_nowhere(fruit, slanted_plane):
    """
    Cut without a texture, the halves do not stick together.
    """
    fruit.cut(plane=slanted_plane)
    assert fruit.adhesions == []


@pytest.fixture
def ripe_held_fruit(
    cutting: ModuleType,
    knife: KnifeInScene,
    texture: ModuleType,
    pole: manifold3d.Manifold,
) -> Any:
    """
    The whole solid avocado of :func:`floating_fruit`, held by :func:`pole` and ripe.
    """
    fruit = floating_fruit(cutting, knife, [pole])
    fruit.texture = texture.FruitTexture(
        texture=texture.AvocadoTexture(), firmness=15.0, seed=5
    )
    return fruit


def test_scored_skin_sticks_to_the_flesh(cutting, ripe_held_fruit):
    """
    The skin scored off a held ripe fruit sticks to the piece with the flesh, as
    strongly as the skin's peel strength over the strip's width.
    """
    skin = cutting.FruitMaterial.SKIN
    plane = cutting.CuttingPlane(point=[0.0, 0.0, 0.05], normal=[0.0, 1.0, 0.0])
    made = ripe_held_fruit.cut(plane=plane, materials=frozenset({skin}))
    skin_only = next(piece for piece in made if piece.materials() == {skin})
    rest = next(piece for piece in made if piece is not skin_only)
    [adhesion] = ripe_held_fruit.adhesions
    assert (adhesion.held, adhesion.holder) == (skin_only.body_name, rest.body_name)
    lowest, highest = skin_only.outline.bounds
    width = np.sort(highest - lowest)[1]
    assert adhesion.break_force == pytest.approx(
        ripe_held_fruit.texture.peel_strength * width
    )


def test_flesh_cut_apart_sticks_to_the_skin_and_not_to_each_other(
    cutting, ripe_held_fruit
):
    """
    Flesh scored off a held ripe fruit in two cuts, the second through what kept the
    skin, sticks to the piece with the skin, each slice on its own, and not to the
    other slice.
    """
    flesh = cutting.FruitMaterial.FLESH
    [first, kept] = sorted(
        ripe_held_fruit.cut(
            plane=cutting.CuttingPlane(point=[0.0, 0.0, 0.08], normal=[0.0, 0.0, 1.0]),
            materials=frozenset({flesh}),
        ),
        key=lambda piece: len(piece.parts),
    )
    [second, rest] = sorted(
        ripe_held_fruit.cut(
            plane=cutting.CuttingPlane(point=[0.0, 0.0, 0.07], normal=[0.0, 0.0, 1.0]),
            pieces=[kept],
            materials=frozenset({flesh}),
        ),
        key=lambda piece: len(piece.parts),
    )
    assert {
        (adhesion.held, adhesion.holder) for adhesion in ripe_held_fruit.adhesions
    } == {
        (first.body_name, rest.body_name),
        (second.body_name, rest.body_name),
    }


def scored_slice(cutting: ModuleType, fruit: Any) -> Any:
    """
    :param fruit: A held ripe fruit, whole.
    :return: The slice of flesh one cut scores off it, sticking to the rest.
    """
    made = fruit.cut(
        plane=cutting.CuttingPlane(point=[0.0, 0.0, 0.08], normal=[0.0, 0.0, 1.0]),
        materials=frozenset({cutting.FruitMaterial.FLESH}),
    )
    return min(made, key=lambda piece: len(piece.parts))


def region_above(*, height: float) -> manifold3d.Manifold:
    """
    :param height: A height in metres.
    :return: A box from that height up, wider than the fruit.
    """
    return manifold3d.Manifold.cube([1.0, 1.0, 1.0], center=True).translate(
        [0.0, 0.0, height + 0.5]
    )


def test_flesh_a_region_holds_most_of_comes_loose(cutting, ripe_held_fruit):
    """
    A scored slice of flesh of which a region holds most comes loose: it lets go of
    the skin.
    """
    slice_ = scored_slice(cutting, ripe_held_fruit)
    assert ripe_held_fruit.loosen(
        region=region_above(height=0.07), pieces=[slice_]
    ) == [slice_]
    assert ripe_held_fruit.adhesions == []


def test_flesh_a_region_holds_little_of_stays_stuck(cutting, ripe_held_fruit):
    """
    A scored slice of flesh of which a region holds only a sliver stays stuck to the
    skin.
    """
    slice_ = scored_slice(cutting, ripe_held_fruit)
    [adhesion] = ripe_held_fruit.adhesions
    lowest, highest = slice_.outline.bounds
    assert (
        ripe_held_fruit.loosen(
            region=region_above(height=highest[2] - 0.001), pieces=[slice_]
        )
        == []
    )
    assert ripe_held_fruit.adhesions == [adhesion]


def test_peeled_skin_comes_off(cutting, ripe_held_fruit):
    """
    The scored skin gripped and pulled away from the flesh comes off it.
    """
    skin = cutting.FruitMaterial.SKIN
    plane = cutting.CuttingPlane(point=[0.0, 0.0, 0.05], normal=[0.0, 1.0, 0.0])
    made = ripe_held_fruit.cut(plane=plane, materials=frozenset({skin}))
    skin_only = next(piece for piece in made if piece.materials() == {skin})
    [adhesion] = ripe_held_fruit.adhesions
    ripe_held_fruit.grip(pieces=[skin_only])
    led = ripe_held_fruit.simulation.led_body_pose(body_name=skin_only.body_name)
    ripe_held_fruit.simulation.move_led_body(
        body_name=skin_only.body_name,
        position=led.position + [0.0, 2 * adhesion.break_distance, 0.0],
        quaternion=led.quaternion,
    )
    ripe_held_fruit.simulation.step()
    assert ripe_held_fruit.break_adhesions() == [adhesion]


# %% giving under a press


def contact_softness(fruit: Any, piece: Any) -> list[float]:
    """
    :param fruit: A fruit with a texture.
    :param piece: One of its pieces.
    :return: For each convex shape the piece collides through, the square of the time
        constant of its contacts over the piece's mass, which is in proportion to how far
        a press sinks into the piece per newton.
    """
    mass = piece.mass_distribution().mass
    return [
        geom.solref[0] ** 2 / mass
        for geom in fruit.simulation.spec.body(piece.body_name).geoms
        if geom.classname.name == fruit.simulation.collision_class
    ]


def test_pieces_give_under_a_press_as_far_per_newton_as_the_whole_fruit(
    cutting, knife, texture, slanted_plane
):
    """
    The convex shapes of every piece cut from a fruit give under a press as far per
    newton as those of the whole fruit, however much lighter the piece is.
    """
    fruit = floating_fruit(
        cutting,
        knife,
        [],
        fruit_texture=texture.FruitTexture(
            texture=texture.AvocadoTexture(), firmness=15.0, seed=5
        ),
    )
    (whole,) = fruit.pieces
    whole_softness = contact_softness(fruit, whole)
    fruit.cut(plane=slanted_plane)
    for piece in fruit.pieces:
        softness = contact_softness(fruit, piece)
        assert softness == pytest.approx([whole_softness[0]] * len(softness))


# %% bruising


@dataclass(kw_only=True)
class WeightOnFruit:
    """
    A weight lying on the whole solid avocado, which lies on its side on the floor.
    """

    fruit: Any
    """
    The avocado.
    """

    def rest(self, *, duration: float) -> list[Any]:
        """
        :param duration: How long the weight lies on the fruit, in seconds.
        :return: The bruises the fruit has then.
        """
        for _ in range(round(duration / self.fruit.simulation.model.opt.timestep)):
            mujoco.mj_step(self.fruit.simulation.model, self.fruit.simulation.data)
            self.fruit.record_bruises()
        return self.fruit.bruises


@pytest.fixture
def weight_on_fruit(cutting: ModuleType) -> Callable[..., WeightOnFruit]:
    """
    :return: A function that lays a flat weight of a given mass, in kilograms, on the
        whole solid avocado of a given texture.
    """

    def lay_weight(texture_of_fruit: Any, mass: float) -> WeightOnFruit:
        """
        :param texture_of_fruit: The texture of the avocado.
        :param mass: The mass of the weight, in kilograms.
        :return: The weight lying on the avocado.
        """
        spec = avocado_spec()
        spec.worldbody.add_geom(type=mujoco.mjtGeom.mjGEOM_PLANE, size=[1, 1, 0.1])
        avocado = spec.body("avocado")
        avocado.pos = [0.0, 0.0, 0.034]
        avocado.quat = [np.sqrt(0.5), np.sqrt(0.5), 0.0, 0.0]
        weight = spec.worldbody.add_body(name="weight", pos=[0.0, 0.05, 0.078])
        weight.add_freejoint()
        weight.add_geom(
            type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.05, 0.08, 0.01], mass=mass
        )
        return WeightOnFruit(
            fruit=cutting.CuttableFruit(
                simulation=mujoco_simulation(spec),
                body_name="avocado",
                texture=texture_of_fruit,
            )
        )

    return lay_weight


def overripe(texture: ModuleType) -> Any:
    """
    :param texture: The ``texture`` module.
    :return: The texture of an overripe fruit.
    """
    return texture.FruitTexture(texture=texture.AvocadoTexture(), firmness=8.0, seed=2)


def test_contacts_of_a_fruit_give_as_its_firmness_whatever_it_touches(
    texture, weight_on_fruit
):
    """
    Every contact of a fruit, with the ground below it and with a weight on it alike,
    sinks with the fruit's own contact time constant, not with one mixed with that of
    what it touches.
    """
    pressed = weight_on_fruit(overripe(texture), 1.0)
    pressed.rest(duration=0.2)
    fruit = pressed.fruit
    simulation = fruit.simulation
    expected = simulation.contact_time_constant(
        mass=fruit.pieces[0].mass_distribution().mass, texture=fruit.texture
    )
    avocado = simulation.body_id(body_name=fruit.pieces[0].body_name)
    time_constants = [
        contact.solref[0]
        for contact in simulation.data.contact[: simulation.data.ncon]
        if avocado in simulation.model.geom_bodyid[contact.geom]
    ]
    assert len(time_constants) > 1
    assert time_constants == pytest.approx([expected] * len(time_constants), rel=0.01)


def test_light_weight_leaves_an_overripe_fruit_whole(texture, weight_on_fruit):
    """
    An overripe fruit under a weight of 100 g is not bruised.
    """
    assert weight_on_fruit(overripe(texture), 0.1).rest(duration=0.8) == []


def test_heavy_weight_bruises_an_overripe_fruit_where_it_presses(
    texture, weight_on_fruit
):
    """
    An overripe fruit under a weight of 30 kg is bruised harder than its flesh bears, on
    its top, where the weight presses it, too.
    """
    pressed = weight_on_fruit(overripe(texture), 30.0)
    bruises = pressed.rest(duration=0.8)
    fruit = pressed.fruit
    assert min(bruise.pressure for bruise in bruises) > fruit.texture.bruising_pressure
    pose = fruit.pose_of(piece=fruit.pieces[0])
    heights = pose.to_world(points=np.array([bruise.point for bruise in bruises]))[:, 2]
    assert heights.max() > pose.position[2]


def test_pieces_of_a_fruit_pressing_on_each_other_do_not_bruise_it(
    cutting, knife, texture
):
    """
    The tip cut off a fruit and pushed into the rest presses on it harder than the flesh
    bears, yet leaving the fruit's pieces out leaves no patch, and the pieces do not
    bruise each other, as the convex shapes of a fruit's pieces may overlap where they
    bridge a cavity.
    """
    tender = texture.FruitTexture(
        texture=texture.AvocadoTexture(
            bruising_pressure=texture.TextureProperty(
                when_hard=1.0e3, when_overripe=1.0e3
            )
        ),
        firmness=15.0,
        seed=5,
    )
    fruit = floating_fruit(cutting, knife, [], fruit_texture=tender)
    plane = cutting.CuttingPlane(point=[0.0, 0.0, 0.085], normal=[0.0, 0.0, 1.0])
    fruit.cut(plane=plane)
    tip = next(
        piece
        for piece in fruit.pieces
        if (piece.mass_distribution().centre - plane.point) @ plane.normal > 0
    )
    joint_id = fruit.simulation.model.body_jntadr[
        fruit.simulation.body_id(body_name=tip.body_name)
    ]
    fruit.simulation.data.qpos[fruit.simulation.model.jnt_qposadr[joint_id] + 2] -= (
        0.004
    )
    mujoco.mj_step(fruit.simulation.model, fruit.simulation.data)
    pressures = [
        tender.contact_pressure(force=patch.force, radius=fruit.contact_radius)
        for patch in fruit.simulation.contact_patches(ignored_bodies=frozenset())
    ]
    pieces = frozenset(piece.body_name for piece in fruit.pieces)
    assert max(pressures) > tender.bruising_pressure
    assert fruit.simulation.contact_patches(ignored_bodies=pieces) == []
    assert fruit.record_bruises() == []


def test_weight_bruising_an_overripe_fruit_leaves_a_hard_one_whole(
    texture, weight_on_fruit
):
    """
    The weight that bruises an overripe fruit leaves a hard fruit unbruised.
    """
    hard = texture.FruitTexture(
        texture=texture.AvocadoTexture(), firmness=150.0, seed=2
    )
    assert weight_on_fruit(hard, 30.0).rest(duration=0.8) == []


# %% the material's resistance


@pytest.fixture
def resistance(cutting: ModuleType) -> ModuleType:
    """
    The ``resistance`` module of the avocado demos, imported while :func:`cutting` makes
    their folder importable.
    """
    return importlib.import_module("fruit.resistance")


def firm_as(texture: ModuleType, fruit: Any, firmness: float) -> Any:
    """
    :param texture: The ``texture`` module.
    :param fruit: A fruit.
    :param firmness: How firm it is to be, in newtons.
    :return: The fruit, with the texture of that firmness.
    """
    fruit.texture = texture.FruitTexture(
        texture=texture.AvocadoTexture(), firmness=firmness, seed=7
    )
    return fruit


@dataclass(kw_only=True)
class KnifeAcross:
    """
    A way for the knife's edge, along the x axis, across the avocado above its pit,
    pushing along the negative y axis with its blade in the plane square to the long
    axis.
    """

    height: float = 0.09
    """
    How far along the avocado's long axis the blade's plane lies, in metres.
    """

    reach: float = 0.05
    """
    How far from the long axis the edge starts and ends, in metres.
    """

    speed: float = 0.05
    """
    How fast the edge pushes, in metres per second.
    """

    def largest_force(
        self,
        *,
        cutting: ModuleType,
        resistance: ModuleType,
        fruit: Any,
        knife: KnifeInScene,
        drawing_speed: float,
    ) -> float:
        """
        :param drawing_speed: How fast the edge draws along itself meanwhile, in
            metres per second.
        :return: The largest force in newtons the fruit puts up against the knife on
            the way.
        """
        model, data = fruit.simulation.model, fruit.simulation.data
        mocap_id = model.body_mocapid[
            mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "knife")
        ]
        pushing = resistance.CuttingResistance(
            fruit=fruit,
            tool_body="knife",
            blade=cutting.KnifeBlade(
                site_name=knife.site_name, edge_length=knife.edge_length
            ),
        )
        steps = round(2 * self.reach / self.speed / model.opt.timestep)
        largest = 0.0
        for step in range(steps + 1):
            time = step * model.opt.timestep
            data.mocap_pos[mocap_id] = [
                drawing_speed * time,
                self.reach - self.speed * time,
                self.height,
            ]
            data.mocap_quat[mocap_id] = [1.0, 0.0, 0.0, 0.0]
            mujoco.mj_step(model, data)
            largest = max(largest, float(np.linalg.norm(pushing.apply())))
        return largest


def test_knife_meets_more_resistance_in_a_hard_fruit(
    cutting, resistance, texture, knife, held_fruit, pole
):
    """
    Pushed across at the same speed, the knife meets more force in a hard fruit than in
    a ripe one, and some force in both.
    """
    forces = []
    for firmness in (150.0, 12.0):
        fruit = firm_as(texture, floating_fruit(cutting, knife, [pole]), firmness)
        forces.append(
            KnifeAcross().largest_force(
                cutting=cutting,
                resistance=resistance,
                fruit=fruit,
                knife=knife,
                drawing_speed=0.0,
            )
        )
    assert forces[0] > forces[1] > 0.0


def test_slicing_takes_less_force_than_pushing(
    cutting, resistance, texture, knife, pole
):
    """
    Drawn along its edge as fast as it pushes, the knife meets less force than pushed
    straight.
    """
    forces = [
        KnifeAcross().largest_force(
            cutting=cutting,
            resistance=resistance,
            fruit=firm_as(texture, floating_fruit(cutting, knife, [pole]), 40.0),
            knife=knife,
            drawing_speed=drawing_speed,
        )
        for drawing_speed in (0.0, KnifeAcross().speed)
    ]
    assert forces[1] < forces[0]


def test_fruit_without_texture_does_not_resist(cutting, resistance, knife, held_fruit):
    """
    A fruit without a texture puts up no force against the knife.
    """
    assert (
        KnifeAcross().largest_force(
            cutting=cutting,
            resistance=resistance,
            fruit=held_fruit,
            knife=knife,
            drawing_speed=0.0,
        )
        == 0.0
    )


def knife_pushed_with(
    cutting: ModuleType,
    resistance: ModuleType,
    fruit_texture: Any,
    force: float,
    pole: manifold3d.Manifold,
) -> float:
    """
    :param fruit_texture: The texture of the held fruit.
    :param force: How hard a free knife, its edge against the fruit's side, is pushed
        into the fruit, in newtons.
    :return: Where along the y axis the edge is after 0.5 s, in metres.
    """
    spec = avocado_spec()
    spec.option.gravity = [0, 0, 0]
    knife = spec.worldbody.add_body(name="knife", pos=[0.0, 0.03, KnifeAcross().height])
    knife.add_freejoint()
    knife.add_site(name="blade_edge")
    knife.add_geom(
        type=mujoco.mjtGeom.mjGEOM_BOX,
        size=[0.1, 0.02, 0.001],
        pos=[0.0, 0.02, 0.0],
        mass=0.1,
        contype=0,
        conaffinity=0,
    )
    fruit = cutting.CuttableFruit(
        simulation=mujoco_simulation(spec),
        body_name="avocado",
        holders=[pole],
        texture=fruit_texture,
    )
    pushing = resistance.CuttingResistance(
        fruit=fruit,
        tool_body="knife",
        blade=cutting.KnifeBlade(site_name="blade_edge", edge_length=0.2),
    )
    knife_id = mujoco.mj_name2id(
        fruit.simulation.model, mujoco.mjtObj.mjOBJ_BODY, "knife"
    )
    along_y = fruit.simulation.model.body_dofadr[knife_id] + 1
    for _ in range(round(0.5 / fruit.simulation.model.opt.timestep)):
        pushing.apply()
        fruit.simulation.data.qfrc_applied[along_y] = -force
        mujoco.mj_step(fruit.simulation.model, fruit.simulation.data)
    return float(fruit.simulation.data.xpos[knife_id, 1])


def test_weak_push_stalls_the_knife_in_the_fruit(cutting, resistance, texture, pole):
    """
    A knife pushed with a newton into a hard fruit stops in it before the long axis,
    while one pushed with 200 N goes through.
    """
    hard = texture.FruitTexture(
        texture=texture.AvocadoTexture(), firmness=150.0, seed=7
    )
    assert knife_pushed_with(cutting, resistance, hard, 1.0, pole) > 0.0
    assert knife_pushed_with(cutting, resistance, hard, 200.0, pole) < -0.03


def test_spoon_meets_more_resistance_in_a_hard_fruit(
    cutting, resistance, texture, knife, spoon
):
    """
    Led along the same way through the flesh, the spoon meets more force in a hard fruit
    than in a ripe one, and some force in both.
    """
    way = SpoonWay()
    forces = []
    for firmness in (150.0, 12.0):
        fruit = firm_as(texture, floating_fruit(cutting, knife, [], spoon), firmness)
        model, data = fruit.simulation.model, fruit.simulation.data
        mocap_id = model.body_mocapid[
            mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, spoon.body_name)
        ]
        scooping = resistance.ScoopingResistance(
            fruit=fruit,
            tool_body=spoon.body_name,
            bowl=cutting.SpoonBowl(
                body_name=spoon.body_name, half_size=spoon.bowl_size, reach=spoon.reach
            ),
        )
        largest = 0.0
        for offset in np.linspace(-0.01, 0.01, 40):
            data.mocap_pos[mocap_id] = [offset, way.side, way.height]
            data.mocap_quat[mocap_id] = [1.0, 0.0, 0.0, 0.0]
            mujoco.mj_step(model, data)
            largest = max(largest, float(np.linalg.norm(scooping.apply())))
        forces.append(largest)
    assert forces[0] > forces[1] > 0.0


def test_diverging_simulation_says_when_it_diverged(cutting, fruit):
    """
    A simulation whose accelerations blow up reports the time of the step they blew up
    in, not the time MuJoCo starts over from.
    """
    exceptions = sys.modules["fruit.exceptions"]
    simulation = fruit.simulation
    simulation.data.time = 1.0
    simulation.apply_wrench(
        body_name="avocado", force=np.array([1e40, 0.0, 0.0]), torque=np.zeros(3)
    )
    with pytest.raises(exceptions.UnstableSimulation) as raised:
        simulation.step()
    assert raised.value.simulation_time == pytest.approx(1.0 + simulation.time_step)


def test_simulation_whose_velocities_blew_up_is_unstable(cutting, fruit):
    """
    A body moving impossibly fast makes the step raise instead of letting MuJoCo start
    over from the initial state unnoticed.
    """
    exceptions = sys.modules["fruit.exceptions"]
    simulation = fruit.simulation
    body_id = mujoco.mj_name2id(simulation.model, mujoco.mjtObj.mjOBJ_BODY, "avocado")
    simulation.data.qvel[simulation.model.body_dofadr[body_id]] = 1e20
    with pytest.raises(exceptions.UnstableSimulation):
        simulation.step()


def test_spoon_dragging_a_die_gives_it_no_energy(
    cutting, resistance, texture, knife, spoon
):
    """
    A spoon led steadily through a free die of a hard fruit, off the die's centre of
    mass, only ever takes from the energy the die moves with as seen from the spoon,
    turning included, as dry friction does.
    """
    fruit = firm_as(texture, floating_fruit(cutting, knife, [], spoon), 150.0)
    simulation = fruit.simulation
    die = fruit.carve(
        piece=fruit.pieces[0],
        region=manifold3d.Manifold.cube([0.01, 0.006, 0.008], center=True).translate(
            [0.0, 0.0, 0.085]
        ),
        materials=frozenset({cutting.FruitMaterial.FLESH}),
    )
    resting = simulation.body_pose(body_name=die.body_name)
    simulation.put_free_body(
        body_name=die.body_name,
        pose=cutting.BodyPose(
            position=resting.position + [0.1, 0.0, 0.0],
            quaternion=resting.quaternion,
            velocity=np.zeros(6),
        ),
    )
    model, data = simulation.model, simulation.data
    mujoco.mj_forward(model, data)
    centre = simulation.centre_of_mass(body_name=die.body_name)
    mocap_id = model.body_mocapid[
        mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, spoon.body_name)
    ]
    data.mocap_quat[mocap_id] = [np.sqrt(0.5), np.sqrt(0.5), 0.0, 0.0]
    scooping = resistance.ScoopingResistance(
        fruit=fruit,
        tool_body=spoon.body_name,
        bowl=cutting.SpoonBowl(
            body_name=spoon.body_name, half_size=spoon.bowl_size, reach=spoon.reach
        ),
    )
    spoon_velocity = np.array([0.05, 0.0, 0.0])
    mass = simulation.body_mass(body_name=die.body_name)
    energies = []
    for along in np.arange(-0.015, 0.015, spoon_velocity[0] * model.opt.timestep):
        data.mocap_pos[mocap_id] = centre + [along, -0.001, 0.003]
        simulation.step()
        scooping.apply()
        pose = simulation.body_pose(body_name=die.body_name)
        sliding = (
            simulation.point_velocity(
                body_name=die.body_name,
                point=simulation.centre_of_mass(body_name=die.body_name),
            )
            - spoon_velocity
        )
        turning = pose.rotation() @ pose.velocity[3:]
        energies.append(
            mass * sliding @ sliding / 2
            + turning @ simulation.body_inertia(body_name=die.body_name) @ turning / 2
        )
    assert max(energies) <= 1.01 * mass * spoon_velocity @ spoon_velocity / 2
    assert min(energies) < 0.99 * mass * spoon_velocity @ spoon_velocity / 2


def test_die_tumbling_freely_gains_no_energy(cutting, knife):
    """
    A die cut far from the fruit's frame, tumbling freely about its centre of mass,
    never turns faster than the energy it started with allows.
    """
    fruit = floating_fruit(cutting, knife, [])
    simulation = fruit.simulation
    die = fruit.carve(
        piece=fruit.pieces[0],
        region=manifold3d.Manifold.cube([0.01, 0.006, 0.008], center=True).translate(
            [0.0, 0.0, 0.085]
        ),
        materials=frozenset({cutting.FruitMaterial.FLESH}),
    )
    resting = simulation.body_pose(body_name=die.body_name)
    centre = simulation.centre_of_mass(body_name=die.body_name)
    spin = np.array([80.0, 60.0, 50.0])
    simulation.put_free_body(
        body_name=die.body_name,
        pose=cutting.BodyPose(
            position=resting.position + [0.1, 0.0, 0.0],
            quaternion=resting.quaternion,
            velocity=np.concatenate(
                [np.cross(resting.rotation() @ spin, resting.position - centre), spin]
            ),
        ),
    )
    mujoco.mj_forward(simulation.model, simulation.data)

    def energy() -> float:
        pose = simulation.body_pose(body_name=die.body_name)
        moving = simulation.point_velocity(
            body_name=die.body_name,
            point=simulation.centre_of_mass(body_name=die.body_name),
        )
        turning = pose.rotation() @ pose.velocity[3:]
        return (
            simulation.body_mass(body_name=die.body_name) * moving @ moving / 2
            + turning @ simulation.body_inertia(body_name=die.body_name) @ turning / 2
        )

    start = energy()
    energies = []
    for _ in range(500):
        simulation.step()
        energies.append(energy())
    assert max(energies) <= 1.01 * start


def test_annotations_state_the_texture(cutting, fruit_world, ripe_fruit):
    """
    The whole avocado's annotation states how firm and ripe the fruit is, and its parts'
    annotations their density and how their material gives way, in the single precision
    the qualities hold their values in.
    """
    single_precision = 1e-6
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=ripe_fruit)
    texture = ripe_fruit.texture
    (piece,) = ripe_fruit.pieces
    avocado = mirror.annotations[piece]
    assert avocado.ripeness == texture.ripeness
    stated = [
        (avocado.firmness, texture.firmness),
        (avocado.peel.cutting_resistance, texture.skin_cutting_resistance),
        (avocado.peel.peel_strength, texture.peel_strength),
        (avocado.flesh.cutting_resistance, texture.flesh_cutting_resistance),
        (avocado.flesh.scooping_resistance, texture.scooping_resistance),
        (avocado.flesh.bruising_pressure, texture.bruising_pressure),
        (avocado.pit.release_torque, texture.release_torque),
    ]
    assert [quality.value.lower for quality, _ in stated] == pytest.approx(
        [value for _, value in stated], rel=single_precision
    )
    elasticity = avocado.flesh.material_elasticity
    assert (
        elasticity.youngs_modulus.lower,
        elasticity.poissons_ratio.lower,
    ) == pytest.approx(
        (texture.elastic_modulus, texture.texture.poisson_ratio), rel=single_precision
    )
    parts = parts_annotated(cutting, avocado)
    assert {
        material: part.mass_density.value.lower for material, part in parts.items()
    } == pytest.approx(
        {part.material: part.density for part in piece.parts}, rel=single_precision
    )


def test_annotations_stick_while_the_pieces_do(fruit_world, ripe_fruit, slanted_plane):
    """
    After the cut round the pit, the annotation of the half without the pit sticks to
    that of the half with it; once they are pulled apart, it no longer does.
    """
    mirror = fruit_world.FruitWorld()
    ripe_fruit.cut(plane=slanted_plane)
    mirror.update(fruit=ripe_fruit)
    adhesion = ripe_fruit.adhesions[0]
    held, holder = (
        mirror.annotations[ripe_fruit.piece_named(body_name=name)]
        for name in (adhesion.held, adhesion.holder)
    )
    assert held.adheres_to == [holder]
    pull_apart(ripe_fruit, adhesion, 2.0 * adhesion.break_force, 0.0)
    mirror.update(fruit=ripe_fruit)
    assert held.adheres_to == []


def test_bruise_reaches_the_annotation_of_the_flesh(
    texture, fruit_world, weight_on_fruit
):
    """
    The flesh of a fruit bruised under a weight states its worst bruise.
    """
    pressed = weight_on_fruit(overripe(texture), 30.0)
    bruises = pressed.rest(duration=0.8)
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=pressed.fruit)
    flesh = mirror.annotations[pressed.fruit.pieces[0]].flesh
    assert flesh.worst_bruise_pressure.value.lower == pytest.approx(
        max(bruise.pressure for bruise in bruises), rel=1e-6
    )


def test_knowrob_knows_the_halves_stick_together_until_pulled_apart(
    knowrob_bridge, knowrob_session, fruit_world, ripe_fruit, slanted_plane
):
    """
    KnowRob knows the half without the pit is linked to the half with it while they
    stick together, and no longer once they are pulled apart.
    """
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=ripe_fruit)
    bridge = knowrob_bridge.KnowRobBridge(_world=mirror.world, session=knowrob_session)
    try:
        ripe_fruit.cut(plane=slanted_plane)
        mirror.update(fruit=ripe_fruit)
        adhesion = ripe_fruit.adhesions[0]
        query = "soma:isLinkedTo(?piece, ?other)"
        assert knowrob_session.ask(query=query) == [
            {
                "?piece": individual(knowrob_bridge, adhesion.held),
                "?other": individual(knowrob_bridge, adhesion.holder),
            }
        ]
        pull_apart(ripe_fruit, adhesion, 2.0 * adhesion.break_force, 0.0)
        mirror.update(fruit=ripe_fruit)
        assert knowrob_session.ask(query=query) == []
    finally:
        bridge.stop()


def test_knowrob_knows_which_parts_a_knife_can_cut(
    knowrob_bridge, knowrob_session, fruit_world, ripe_fruit
):
    """
    KnowRob knows a knife can cut the avocado's peel and flesh, and not its pit.
    """
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=ripe_fruit)
    bridge = knowrob_bridge.KnowRobBridge(_world=mirror.world, session=knowrob_session)
    try:
        answers = knowrob_session.ask(
            query="soma:hasDisposition(?part, ?disposition), "
            "rdf:type(?disposition, soma:'Cuttability')"
        )
        avocado = mirror.annotations[ripe_fruit.pieces[0]]
        assert {answer["?part"] for answer in answers} == {
            individual(knowrob_bridge, part.name.name)
            for part in (avocado.peel, avocado.flesh)
        }
    finally:
        bridge.stop()


def test_knowrob_knows_how_ripe_the_avocado_is_and_how_dense_its_parts_are(
    knowrob_bridge, knowrob_session, fruit_world, ripe_fruit
):
    """
    KnowRob knows the stage of ripeness the avocado is at, and the mass density of each
    of its parts.
    """
    mirror = fruit_world.FruitWorld()
    mirror.update(fruit=ripe_fruit)
    bridge = knowrob_bridge.KnowRobBridge(_world=mirror.world, session=knowrob_session)
    try:
        avocado = mirror.annotations[ripe_fruit.pieces[0]]
        stage = knowrob_bridge.Namespace.CLASSES.camel_case_iri(
            words=ripe_fruit.texture.ripeness.stage.name
        )
        answers = knowrob_session.ask(
            query="dul:hasRegion(?avocado, ?region), "
            f"rdf:type(?region, sdt:'{stage.rpartition('#')[2]}')"
        )
        assert [answer["?avocado"] for answer in answers] == [
            individual(knowrob_bridge, avocado.name.name)
        ]
        answers = knowrob_session.ask(
            query="dul:hasRegion(?part, ?region), "
            f"rdf:type(?region, sdt:'{MassDensity.__name__}'), "
            "dul:hasRegionDataValue(?region, ?density)"
        )
        assert {
            answer["?part"]: float(answer["?density"]) for answer in answers
        } == pytest.approx(
            {
                individual(
                    knowrob_bridge, part.name.name
                ): part.mass_density.value.lower
                for part in (avocado.peel, avocado.flesh, avocado.pit)
            },
            rel=1e-6,
        )
    finally:
        bridge.stop()


# %% shapes of the scene in the studios


@pytest.fixture
def studio(cutting: ModuleType) -> ModuleType:
    """
    The ``demos.studio`` module of the avocado demos, imported while :func:`cutting`
    makes their folder importable.
    """
    return importlib.import_module("demos.studio")


@pytest.fixture
def scene_with_a_mesh(cutting: ModuleType, studio: ModuleType) -> Any:
    """
    A scene with the model's own pit, a fixed box mesh and a tool of a box mesh that
    starts turned a quarter turn about the vertical, its floor half a metre down.
    """
    return studio.StudioScene(
        avocado_pose=cutting.BodyPose(
            position=np.array([0.0, 0.0, 0.1]),
            quaternion=np.array([1.0, 0.0, 0.0, 0.0]),
            velocity=np.zeros(6),
        ),
        shapes=[
            studio.StudioMesh(
                name="fixed_box",
                surface=trimesh.creation.box(extents=[0.1, 0.2, 0.3]),
                material=studio.StudioMaterial.ROBOT,
                collides=False,
            )
        ],
        tools=[
            studio.LedTool(
                name="turned_tool",
                position=(0.0, 0.0, 1.0),
                quaternion=(np.sqrt(0.5), 0.0, 0.0, np.sqrt(0.5)),
                shapes=[
                    studio.StudioMesh(
                        name="tool_box",
                        surface=trimesh.creation.box(extents=[0.05, 0.05, 0.05]),
                        material=studio.StudioMaterial.GRIPPER,
                        collides=False,
                    )
                ],
            )
        ],
        pit_seed=1,
        random_pit=None,
        floor_height=-0.5,
    )


@pytest.fixture
def mujoco_scene_with_a_mesh(scene_with_a_mesh: Any) -> Any:
    """
    The simulation the MuJoCo studio builds of :func:`scene_with_a_mesh`.
    """
    return (
        importlib.import_module("demos.mujoco_studio")
        .MuJoCoStudio()
        .build(scene=scene_with_a_mesh)
    )


def test_tool_sites_are_not_drawn_in_mujocos_viewer(scene_with_a_mesh):
    """
    A site of a tool marks a point for the demonstrations alone: MuJoCo's viewer does
    not draw it unless asked to.
    """
    (tool,) = scene_with_a_mesh.tools
    tool.site_names.append("marked_point")
    model = (
        importlib.import_module("demos.mujoco_studio")
        .MuJoCoStudio()
        .build(scene=scene_with_a_mesh)
        .model
    )
    (group,) = model.site("marked_point").group
    assert not mujoco.MjvOption().sitegroup[group]


def test_unseen_shapes_are_not_drawn_in_mujocos_viewer_but_touch(
    scene_with_a_mesh, studio
):
    """
    A shape that is not shown still touches what meets it, but MuJoCo's viewer does not
    draw it unless asked to.
    """
    scene_with_a_mesh.shapes.append(
        studio.StudioBox(
            name="unseen_box",
            half_size=(0.1, 0.1, 0.1),
            material=studio.StudioMaterial.ROBOT,
            shown=False,
        )
    )
    model = (
        importlib.import_module("demos.mujoco_studio")
        .MuJoCoStudio()
        .build(scene=scene_with_a_mesh)
        .model
    )
    geom = model.geom("unseen_box")
    (group,) = geom.group
    assert not mujoco.MjvOption().geomgroup[group]
    assert geom.contype[0] or geom.conaffinity[0]


@pytest.fixture
def avocado_over_a_plate(cutting: ModuleType, studio: ModuleType) -> Any:
    """
    The MuJoCo studio's simulation of the whole avocado, a cuttable fruit, standing on
    its base 5 cm above a level plate, a led tool touching nothing but the fruit, its
    top at the world's origin and the floor half a metre down.
    """
    plate = studio.LedTool(
        name="plate",
        position=(0.0, 0.0, -0.01),
        shapes=[
            studio.StudioMesh(
                name="plate_box",
                surface=trimesh.creation.box(extents=[0.3, 0.3, 0.02]),
                material=studio.StudioMaterial.STEEL,
                collides=False,
                touches_fruit=True,
            )
        ],
    )
    scene = studio.StudioScene(
        avocado_pose=cutting.BodyPose(
            position=np.array([0.0, 0.0, 0.05]),
            quaternion=np.array([1.0, 0.0, 0.0, 0.0]),
            velocity=np.zeros(6),
        ),
        shapes=[],
        tools=[plate],
        pit_seed=1,
        random_pit=None,
        floor_height=-0.5,
    )
    simulation = (
        importlib.import_module("demos.mujoco_studio").MuJoCoStudio().build(scene=scene)
    )
    cutting.CuttableFruit(simulation=simulation, body_name="avocado", holders=[])
    return simulation


def lowest_avocado_point_after_a_second(*, simulation: Any) -> float:
    """
    :param simulation: :func:`avocado_over_a_plate`.
    :return: How high the whole avocado's base is after a second's fall, in metres.
    """
    for _ in range(round(1.0 / simulation.time_step)):
        simulation.step()
    return float(simulation.body_pose(body_name="avocado").position[2])


def test_avocado_comes_to_rest_on_a_tool_that_touches_the_fruit(avocado_over_a_plate):
    """
    A led tool's shape that touches the fruit holds up a piece falling onto it, as
    firmly as the fruit's softness lets it.
    """
    assert lowest_avocado_point_after_a_second(
        simulation=avocado_over_a_plate
    ) == pytest.approx(0.0, abs=0.003)


def test_avocado_falls_through_a_tool_the_simulation_lets_pass_through_it(
    avocado_over_a_plate,
):
    """
    A led tool the simulation lets pass through a piece does not hold it up.
    """
    avocado_over_a_plate.let_bodies_pass(passing={"plate": frozenset({"avocado"})})
    assert lowest_avocado_point_after_a_second(simulation=avocado_over_a_plate) < -0.1


def test_avocado_touches_a_tool_again_once_it_is_no_longer_let_through(
    avocado_over_a_plate,
):
    """
    Letting a led tool pass through no piece any more, while the piece is still falling
    towards it, makes them touch again.
    """
    avocado_over_a_plate.let_bodies_pass(passing={"plate": frozenset({"avocado"})})
    for _ in range(round(0.05 / avocado_over_a_plate.time_step)):
        avocado_over_a_plate.step()
    avocado_over_a_plate.let_bodies_pass(passing={})
    assert lowest_avocado_point_after_a_second(
        simulation=avocado_over_a_plate
    ) == pytest.approx(0.0, abs=0.003)


def test_a_led_tool_tells_the_pieces_it_reaches_into(avocado_over_a_plate, cutting):
    """
    A led tool reaches into the pieces its shapes touching the fruit overlap, and into
    none it keeps clear of.
    """
    names = frozenset({"avocado"})
    simulation = avocado_over_a_plate
    clear = simulation.bodies_reached_into(body_name="plate", body_names=names)
    simulation.move_led_body(
        body_name="plate",
        position=np.array([0.0, 0.0, 0.06]),
        quaternion=np.array([1.0, 0.0, 0.0, 0.0]),
    )
    simulation.step()
    assert (
        clear,
        simulation.bodies_reached_into(body_name="plate", body_names=names),
    ) == (frozenset(), names)


def test_mujoco_studio_lays_the_floor_at_the_height_the_scene_gives(
    mujoco_scene_with_a_mesh, scene_with_a_mesh
):
    """
    The MuJoCo studio's floor lies at the scene's floor height.
    """
    model, data = mujoco_scene_with_a_mesh.model, mujoco_scene_with_a_mesh.data
    mujoco.mj_kinematics(model, data)
    floor = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "studio_floor")
    assert data.geom_xpos[floor][2] == pytest.approx(scene_with_a_mesh.floor_height)


def test_mujoco_studio_starts_a_tool_turned_as_the_scene_gives(
    mujoco_scene_with_a_mesh, scene_with_a_mesh
):
    """
    A tool starts where the scene puts it, turned as the scene turns it.
    """
    (tool,) = scene_with_a_mesh.tools
    pose = mujoco_scene_with_a_mesh.led_body_pose(body_name=tool.name)
    assert pose.position == pytest.approx(tool.position)
    assert pose.quaternion == pytest.approx(tool.quaternion)


def test_mujoco_studio_shows_a_mesh_with_its_triangles(
    mujoco_scene_with_a_mesh, scene_with_a_mesh
):
    """
    A mesh of the scene is a mesh geom of as many triangles, touching nothing.
    """
    model = mujoco_scene_with_a_mesh.model
    (shape,) = scene_with_a_mesh.shapes
    geom = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, shape.name)
    assert model.geom_type[geom] == mujoco.mjtGeom.mjGEOM_MESH
    assert model.mesh_facenum[model.geom_dataid[geom]] == len(shape.surface.faces)
    assert (model.geom_contype[geom], model.geom_conaffinity[geom]) == (0, 0)


def test_mirrored_equipment_draws_a_mesh_as_its_own_surface(cutting, scene_with_a_mesh):
    """
    The world mirroring a scene draws a mesh of the scene with the mesh's own triangles.
    """
    (shape,) = scene_with_a_mesh.shapes
    surface = (
        importlib.import_module("integrations.mirrored_equipment")
        .MirroredEquipment(scene=scene_with_a_mesh)
        .surface_of(shape=shape)
    )
    assert np.array_equal(surface.vertices, shape.surface.vertices)
    assert np.array_equal(surface.faces, shape.surface.faces)


# %% showing a run in MuJoCo's viewer


@dataclass(kw_only=True)
class ViewerCamera:
    """
    Where a viewer window's camera looks from, as a viewer points it.
    """

    lookat: np.ndarray = field(default_factory=lambda: np.zeros(3))
    """
    The point the camera looks at, in metres.
    """

    distance: float = 0.0
    """
    How far the camera stands from :attr:`lookat`, in metres.
    """

    azimuth: float = 0.0
    """
    The camera's direction about the vertical, in degrees.
    """

    elevation: float = 0.0
    """
    The camera's height angle, in degrees.
    """


@dataclass(kw_only=True)
class ViewerWindowThatRecordsSyncs:
    """
    Stands in for a window of MuJoCo's passive viewer, keeping whether each drawing sent
    the simulation's state alone and each model loaded into it.
    """

    cam: ViewerCamera = field(default_factory=ViewerCamera)
    """
    The window's camera.
    """

    state_only_syncs: list[bool] = field(default_factory=list)
    """
    For each sync, whether it sent the simulation's state alone, in order.
    """

    loaded_models: list[mujoco.MjModel] = field(default_factory=list)
    """
    The models loaded into the window after it opened, in order.
    """

    @called_positionally
    def launch_passive(self, model: mujoco.MjModel, data: mujoco.MjData) -> Any:
        """
        :param model: The model the window opens on.
        :param data: Its data.
        :return: This window, open.
        """
        return self

    def sync(self, *, state_only: bool = False) -> None:
        """
        :param state_only: Whether to send the simulation's state alone.
        """
        self.state_only_syncs.append(state_only)

    def is_running(self) -> bool:
        """
        :return: Whether the window is open, which it always is.
        """
        return True

    def _sim(self) -> Any:
        """
        :return: What loads models into the window: the window itself.
        """
        return self

    @called_positionally
    def load(self, model: mujoco.MjModel, data: mujoco.MjData, file_name: str) -> None:
        """
        :param model: The model to show.
        :param data: Its data.
        :param file_name: The file it came from, unused here.
        """
        self.loaded_models.append(model)


@pytest.fixture
def recording_window(monkeypatch: pytest.MonkeyPatch) -> ViewerWindowThatRecordsSyncs:
    """
    The window every viewer opened during the test draws into.
    """
    window = ViewerWindowThatRecordsSyncs()
    monkeypatch.setattr(mujoco.viewer, "launch_passive", window.launch_passive)
    return window


def test_viewer_sends_the_whole_model_once_and_then_the_state_alone(
    fruit, recording_window
):
    """
    A viewer's first drawing sends its window the whole model, each drawing after it
    the simulation's state alone, which is all that moves the bodies.
    """
    viewer = fruit.simulation.open_viewer(camera_target=np.zeros(3))
    for _ in range(3):
        viewer.draw()
    assert recording_window.state_only_syncs == [False, True, True]


def test_viewer_sends_the_whole_model_again_after_showing_a_changed_scene(
    fruit, recording_window, slanted_plane
):
    """
    Once the viewer shows the scene a cut has changed, its next drawing sends the whole
    new model, and the drawings after it the state alone.
    """
    viewer = fruit.simulation.open_viewer(camera_target=np.zeros(3))
    viewer.draw()
    fruit.cut(plane=slanted_plane)
    viewer.show_changes()
    viewer.draw()
    viewer.draw()
    assert recording_window.loaded_models == [fruit.simulation.model]
    assert recording_window.state_only_syncs == [False, False, True]


@dataclass(kw_only=True)
class ViewerThatRecordsDrawingTimes:
    """
    Stands in for a demonstration's viewer, keeping when in the playback each drawing
    came.
    """

    demonstration: Any
    """
    The demonstration drawing into it.
    """

    drawn_at: list[float] = field(default_factory=list)
    """
    The playback time of each drawing, simulated time over playback speed, in seconds.
    """

    def draw(self) -> None:
        """
        Keep the playback time of this drawing.
        """
        demonstration = self.demonstration
        self.drawn_at.append(
            demonstration.simulated_time / demonstration.playback_speed
        )


def test_demo_draws_its_viewer_once_a_drawing_interval_has_passed(cutting):
    """
    A demonstration draws its viewer at the first step once its drawing interval of
    playback time has passed since the last drawing, and at no other step.
    """
    demo = importlib.import_module("demos.cutting_demo")
    demonstration = demo.AvocadoCuttingDemonstration(
        headless=True, pit_seed=7, fruit_world=None, playback_speed=4.0
    )
    viewer = ViewerThatRecordsDrawingTimes(demonstration=demonstration)
    demonstration.viewer = viewer
    for _ in range(100):
        demonstration.step()
    step = demonstration.simulation.time_step / demonstration.playback_speed
    gaps = np.diff(viewer.drawn_at)
    assert len(gaps) > 0
    assert gaps.min() >= demonstration.drawing_interval - 1e-12
    assert gaps.max() < demonstration.drawing_interval + step


def test_paced_demo_goes_on_at_its_playback_speed_after_a_pause(cutting):
    """
    A paced demonstration that falls behind its playback, as while it plans a motion,
    goes on at its playback speed from where it is instead of hurrying to catch up.
    """
    demo = importlib.import_module("demos.cutting_demo")
    demonstration = demo.AvocadoCuttingDemonstration(
        headless=True, pit_seed=7, fruit_world=None, paced=True
    )
    demonstration.playback_start = time.time()
    demonstration.step()
    time.sleep(0.2)
    steps = 50
    started = time.time()
    for _ in range(steps):
        demonstration.step()
    played = steps * demonstration.simulation.time_step / demonstration.playback_speed
    assert time.time() - started >= played - demonstration.drawing_interval


# %% the knife's speed through the fruit


@pytest.fixture
def knife_under_load(cutting: ModuleType) -> tuple[Any, Any]:
    """
    A headless cutting demonstration of seed 7 and the resistance its knife meets.
    """
    demo = importlib.import_module("demos.cutting_demo")
    demonstration = demo.AvocadoCuttingDemonstration(
        headless=True, pit_seed=7, fruit_world=None
    )
    knife = importlib.import_module("demos.studio").SceneName.KNIFE
    resistance = next(
        resistance
        for resistance in demonstration.resistances
        if resistance.tool_body == knife
    )
    return demonstration, resistance


def cutting_speed_against(
    *, demonstration: Any, resistance: Any, force: float
) -> float:
    """
    :param force: The force in newtons the knife meets, held for a second.
    :return: The knife's speed through the fruit after that second, in metres per
        second.
    """
    resistance.force = np.array([0.0, 0.0, force])
    for _ in range(round(1.0 / demonstration.simulation.time_step)):
        demonstration.adjust_cutting_speed()
    return demonstration.cutting_speed


def test_knife_cuts_with_no_more_than_its_cutting_power(knife_under_load):
    """
    Against a force, the knife goes through the fruit as fast as its cutting power
    allows, never faster than its stroke speed nor slower than its slowest.
    """
    demonstration, resistance = knife_under_load
    power = demonstration.cutting_power
    allowed = cutting_speed_against(
        demonstration=demonstration,
        resistance=resistance,
        force=2.0 * power / demonstration.stroke_speed,
    )
    assert allowed == pytest.approx(demonstration.stroke_speed / 2.0)
    unhindered = cutting_speed_against(
        demonstration=demonstration, resistance=resistance, force=0.0
    )
    assert unhindered == pytest.approx(demonstration.stroke_speed)
    slowest = cutting_speed_against(
        demonstration=demonstration,
        resistance=resistance,
        force=2.0 * power / demonstration.slowest_stroke_speed,
    )
    assert slowest == pytest.approx(demonstration.slowest_stroke_speed)


def test_knife_changes_its_speed_gradually(knife_under_load):
    """
    Meeting a force all at once, the knife slows down by no more than its stroke
    acceleration allows in a step.
    """
    demonstration, resistance = knife_under_load
    before = demonstration.cutting_speed
    resistance.force = np.array([0.0, 0.0, 1e6])
    demonstration.adjust_cutting_speed()
    change = demonstration.stroke_acceleration * demonstration.simulation.time_step
    assert demonstration.cutting_speed == pytest.approx(before - change)


def test_knife_moves_at_its_cutting_speed(knife_under_load):
    """
    Each step of a stroke takes the knife as far as its cutting speed goes in a step.
    """
    demonstration, resistance = knife_under_load
    speed = cutting_speed_against(
        demonstration=demonstration,
        resistance=resistance,
        force=2.0 * demonstration.cutting_power / demonstration.stroke_speed,
    )
    assert demonstration.step_length() == pytest.approx(
        speed * demonstration.simulation.time_step
    )


def test_knife_takes_longer_through_a_hard_avocado(cutting):
    """
    Halving a hard avocado takes the knife longer than halving a ripe one, as the hard
    flesh puts up more force against it.
    """
    demo = importlib.import_module("demos.cutting_demo")
    durations = []
    for firmness in (150.0, 12.0):
        demonstration = demo.AvocadoCuttingDemonstration(
            headless=True, pit_seed=7, firmness=firmness, fruit_world=None
        )
        with demonstration.shown():
            demonstration.fruit.hold(pieces=list(demonstration.fruit.pieces))
            started = demonstration.simulated_time
            demonstration.cut_along(stroke=demonstration.halving)
            durations.append(demonstration.simulated_time - started)
    assert durations[0] > durations[1]


# %% the demos' command line


@pytest.mark.parametrize(
    "options, prepares_cuts",
    [(["--headless"], True), (["--headless", "--no-prepare-cuts"], False)],
    ids=["by default", "told not to"],
)
def test_demo_from_the_command_line_works_out_cuts_ahead(
    cutting, options, prepares_cuts
):
    """
    A demonstration started from the command line works out each begun cut in another
    process, unless told not to.
    """
    demo = importlib.import_module("demos.cutting_demo")
    demonstration = demo.AvocadoCuttingDemonstration.from_command_line(
        description="", arguments=options
    )
    try:
        assert demonstration.fruit.prepares_cuts is prepares_cuts
    finally:
        demonstration.fruit.close()


# %% an arm's kinematics


@pytest.fixture
def robot_in_scene(cutting: ModuleType) -> ModuleType:
    """
    The ``demos.robot_in_scene`` module of the avocado demos, imported while
    :func:`cutting` makes their folder importable.
    """
    return importlib.import_module("demos.robot_in_scene")


@pytest.fixture
def right_arm_kinematics(robot_in_scene: ModuleType, tracy_world: World) -> Any:
    """
    The kinematics of Tracy's right arm, bringing its gripper's tool frame to poses.
    """
    (tracy,) = tracy_world.get_semantic_annotations_by_type(
        semantic_annotation_type=Tracy
    )
    arm = tracy.right_arm
    return robot_in_scene.ArmKinematics(
        world=tracy_world, arm=arm, tip=arm.end_effector.tool_frame
    )


@pytest.fixture
def right_arm_positions(
    right_arm_kinematics: Any, tracy_arm_pose: dict[TracyJoint, float]
) -> np.ndarray:
    """
    The elbow-up pose of Tracy's right arm, as positions from shoulder to wrist.
    """
    return np.array(
        [
            tracy_arm_pose[connection.name.name]
            for connection in right_arm_kinematics.arm.active_connections
        ]
    )


def test_transformation_of_a_pose_brings_back_the_pose(cutting):
    """
    The 4x4 homogeneous transformation of a body's pose is the pose its body has at
    rest there.
    """
    pose = cutting.BodyPose(
        position=np.array([0.1, -0.2, 0.3]),
        quaternion=Rotation.from_euler("xyz", [0.4, -1.1, 2.0]).as_quat(
            scalar_first=True
        ),
        velocity=np.zeros(6),
    )
    again = cutting.BodyPose.from_transformation(transformation=pose.transformation())
    np.testing.assert_allclose(again.position, pose.position)
    assert abs(again.quaternion @ pose.quaternion) == pytest.approx(1.0)


def test_poses_of_several_transformations_at_once_are_the_poses_of_each(cutting):
    """
    Bodies at rest at several transformations at once each have the transformation's
    translation as position and its rotation as quaternion, scalar first.
    """
    rotations = Rotation.from_euler(
        "xyz", [[0.1, 0.2, 0.3], [1.0, -0.5, 2.0], [0.0, 0.0, 0.0]]
    )
    translations = np.array([[1.0, 2.0, 3.0], [0.0, 0.0, 0.0], [-1.0, 0.5, 0.0]])
    transformations = np.tile(np.eye(4), (3, 1, 1))
    transformations[:, :3, :3] = rotations.as_matrix()
    transformations[:, :3, 3] = translations
    poses = cutting.BodyPose.from_transformations(transformations=transformations)
    assert np.array([pose.position for pose in poses]) == pytest.approx(translations)
    assert np.array([pose.quaternion for pose in poses]) == pytest.approx(
        rotations.as_quat(scalar_first=True)
    )
    assert np.array([pose.velocity for pose in poses]) == pytest.approx(
        np.zeros((3, 6))
    )


def test_arm_kinematics_bring_the_tip_to_a_pose_within_reach(
    right_arm_kinematics, right_arm_positions
):
    """
    Starting a little off, the arm's joints are turned until the tip is within the
    tolerance of a pose the arm can reach.
    """
    kinematics = right_arm_kinematics
    goal = kinematics.frame_pose(
        frame=kinematics.tip, joint_positions=right_arm_positions
    )
    reached = kinematics.joint_positions_reaching(
        tip_pose=goal, start=right_arm_positions + 0.1
    )
    error = kinematics.pose_error(tip_pose=goal, joint_positions=reached)
    assert np.linalg.norm(error) <= kinematics.tolerance


def test_unwound_arm_keeps_its_tip_with_each_joint_nearest_zero(
    right_arm_kinematics, right_arm_positions
):
    """
    Joints wound whole turns away are turned back as near to zero as their limits
    allow, and the tip stays where it was.
    """
    kinematics = right_arm_kinematics
    wound = right_arm_positions.copy()
    wound[3] -= 2 * np.pi
    wound[5] += 2 * np.pi
    unwound = kinematics.unwind(joint_positions=wound)
    assert np.all(np.abs(unwound) <= np.pi)
    assert np.all(
        (unwound >= kinematics.lower_limits) & (unwound <= kinematics.upper_limits)
    )
    assert kinematics.frame_pose(
        frame=kinematics.tip, joint_positions=unwound
    ) == pytest.approx(
        kinematics.frame_pose(frame=kinematics.tip, joint_positions=wound), abs=1e-9
    )


def test_arm_kinematics_refuse_a_pose_out_of_reach(
    right_arm_kinematics, right_arm_positions
):
    """
    A pose further away than the arm is long is out of its reach.
    """
    goal = np.eye(4)
    goal[:3, 3] = [5.0, 0.0, 1.0]
    with pytest.raises(importlib.import_module("demos.exceptions").PoseOutOfReach):
        right_arm_kinematics.joint_positions_reaching(
            tip_pose=goal, start=right_arm_positions
        )


# %% planning Tracy's arm motions


@pytest.fixture
def motion_planning(cutting: ModuleType) -> ModuleType:
    """
    The ``demos.motion_planning`` module of the avocado demos, imported while
    :func:`cutting` makes their folder importable.
    """
    return importlib.import_module("demos.motion_planning")


@pytest.fixture
def three_tick_trajectory(motion_planning: ModuleType) -> Any:
    """
    Two joints moving from (0, 1) through (1, 3) to (3, 3) at ticks a tenth of a second
    apart.
    """
    return motion_planning.JointTrajectory(
        times=np.array([0.0, 0.1, 0.2]),
        positions=np.array([[0.0, 1.0], [1.0, 3.0], [3.0, 3.0]]),
    )


def test_trajectory_between_two_ticks_is_on_the_line_between_them(
    three_tick_trajectory,
):
    """
    Between two ticks a trajectory's joints lie as far along the way from the first
    tick's positions to the second's as the time has come.
    """
    np.testing.assert_allclose(
        three_tick_trajectory.positions_at(time=0.15), [2.0, 3.0]
    )


def test_trajectory_keeps_its_end_positions_outside_its_duration(
    three_tick_trajectory,
):
    """
    Before its first tick a trajectory stays at its first positions, after its last at
    its last.
    """
    np.testing.assert_allclose(
        three_tick_trajectory.positions_at(time=-1.0), [0.0, 1.0]
    )
    np.testing.assert_allclose(three_tick_trajectory.positions_at(time=5.0), [3.0, 3.0])


def test_reversed_trajectory_runs_the_same_way_back(three_tick_trajectory):
    """
    A reversed trajectory takes as long and passes the same positions in the opposite
    order.
    """
    reversed_trajectory = three_tick_trajectory.reversed()
    assert reversed_trajectory.duration == three_tick_trajectory.duration
    for time_passed in (0.0, 0.05, 0.13, 0.2):
        np.testing.assert_allclose(
            reversed_trajectory.positions_at(time=time_passed),
            three_tick_trajectory.positions_at(
                time=three_tick_trajectory.duration - time_passed
            ),
        )


@pytest.fixture
def tracy_planner(motion_planning: ModuleType, tracy_world_copy: World) -> Any:
    """
    A planner of Tracy's arm motions, both its arms parked, with a box of 10 cm a side
    on the table in front of it.
    """
    planner = motion_planning.MotionPlanner(world=tracy_world_copy)
    tracy = planner.robot
    for arm in (tracy.left_arm, tracy.right_arm):
        arm.get_joint_state_by_type(state_type=StaticJointState.PARK).apply_to(
            world=planner.world
        )
    box_pose = np.eye(4)
    box_pose[:3, 3] = [0.75, 0.0, tracy.table.top_z + 0.05]
    planner.add_obstacle(
        name="box",
        parent=planner.world.root,
        parent_T_obstacle=box_pose,
        size=(0.1, 0.1, 0.1),
    )
    return planner


def test_planner_plans_on_once_a_body_its_hand_held_is_taken_away(tracy_planner):
    """
    Once a body attached to a hand is taken out of the planner's world, after the
    planner planned a motion carrying it, the planner plans the hand's next motion to a
    pose as if the body had never been there.
    """
    tracy = tracy_planner.robot
    arm = tracy.left_arm
    held = tracy_planner.attach_to_hand(
        arm=arm,
        name="held box",
        tool_T_held=np.eye(4),
        shapes=[Box(scale=Scale(x=0.02, y=0.02, z=0.02))],
    )
    carrying = np.diag([1.0, -1.0, -1.0, 1.0])
    carrying[:3, 3] = [0.6, 0.3, tracy.table.top_z + 0.2]
    tracy_planner.move_to_pose(arm=arm, pose=carrying, touched=[])
    tracy_planner.remove_obstacle(obstacle=held)
    pose = np.diag([1.0, -1.0, -1.0, 1.0])
    pose[:3, 3] = [0.6, 0.2, tracy.table.top_z + 0.2]
    tracy_planner.move_to_pose(arm=arm, pose=pose, touched=[])
    world = tracy_planner.world
    np.testing.assert_allclose(
        world.compute_forward_kinematics_np(
            root=world.root, tip=arm.end_effector.tool_frame
        ),
        pose,
        atol=0.01,
    )


def test_planned_motion_keeps_the_robot_off_an_obstacle_it_may_not_touch(
    tracy_planner,
):
    """
    A hand moved to a pose inside an obstacle it may not touch stops short of the
    obstacle.
    """
    tracy = tracy_planner.robot
    arm = tracy.left_arm
    box = tracy_planner.world.get_body_by_name(name="box")
    pose = np.diag([1.0, -1.0, -1.0, 1.0])
    pose[:3, 3] = [0.75, 0.0, tracy.table.top_z + 0.05]
    tracy_planner.move_to_pose(arm=arm, pose=pose, touched=[])
    for body in arm.end_effector.bodies_with_collision:
        contact = tracy_planner.world.collision_manager.collision_detector.check_collision_between_bodies(
            body_a=body, body_b=box
        )
        assert contact is None


def test_planned_motion_lets_only_the_hand_touch_what_it_may_touch(tracy_planner):
    """
    A hand moved into a tall obstacle it may touch goes in alone: the rest of its arm
    keeps clear of the obstacle.
    """
    tracy = tracy_planner.robot
    arm = tracy.left_arm
    column_pose = np.eye(4)
    column_pose[:3, 3] = [0.75, 0.25, tracy.table.top_z + 0.25]
    column = tracy_planner.add_obstacle(
        name="column",
        parent=tracy_planner.world.root,
        parent_T_obstacle=column_pose,
        size=(0.12, 0.12, 0.5),
    )
    pose = np.diag([1.0, -1.0, -1.0, 1.0])
    pose[:3, 3] = [0.75, 0.25, tracy.table.top_z + 0.1]
    tracy_planner.move_to_pose(arm=arm, pose=pose, touched=[column])
    hand = set(arm.end_effector.bodies_with_collision)
    detector = tracy_planner.world.collision_manager.collision_detector
    touching = [
        body.name.name
        for body in tracy_planner.arm_bodies(arm=arm)
        if body not in hand
        and detector.check_collision_between_bodies(body_a=body, body_b=column)
        is not None
    ]
    assert touching == []


def test_movable_obstacle_is_where_it_was_last_moved(tracy_planner):
    """
    A movable obstacle moved to a pose stands there in the planner's world.
    """
    tracy = tracy_planner.robot
    first_pose = np.eye(4)
    first_pose[:3, 3] = [0.6, 0.1, tracy.table.top_z + 0.05]
    obstacle = tracy_planner.add_movable_obstacle(
        name="loose box", world_T_obstacle=first_pose, size=(0.05, 0.05, 0.05)
    )
    moved_pose = np.eye(4)
    moved_pose[:3, :3] = Rotation.from_rotvec([0.0, 0.0, 0.7]).as_matrix()
    moved_pose[:3, 3] = [0.65, -0.05, tracy.table.top_z + 0.05]
    tracy_planner.move_obstacle(obstacle=obstacle, world_T_obstacle=moved_pose)
    world = tracy_planner.world
    np.testing.assert_allclose(
        world.compute_forward_kinematics_np(root=world.root, tip=obstacle),
        moved_pose,
        atol=1e-9,
    )


def test_planner_moves_an_arm_to_joint_positions(tracy_planner):
    """
    An arm moved to joint positions ends at them.
    """
    arm = tracy_planner.robot.left_arm
    goal = np.array([connection.position for connection in arm.active_connections])
    goal[-1] += 1.0
    trajectory = tracy_planner.move_to_joint_positions(
        arm=arm, joint_positions=goal, touched=[]
    )
    np.testing.assert_allclose(trajectory.positions[-1], goal, atol=0.01)


# %% Tracy cutting the avocado


def knife_mesh_installed(knife: Any) -> bool:
    """
    :param knife: The knife whose mesh lies in a ROS package.
    :return: Whether that package is installed where its path is looked up.
    """
    package = knife.mesh_address.removeprefix("package://").split("/")[0]
    return any(
        os.path.isdir(os.path.join(prefix, "share", package))
        for prefix in PrefixPathPackageLocator().search_prefixes()
    )


@dataclass(kw_only=True)
class TracyRun:
    """
    One of Tracy's demonstrations, run to its end, with how far each of its hands
    strayed from what it holds after each step, and where its arms were.
    """

    demonstration: Any
    """
    The demonstration, run.
    """

    grip_errors: list[float]
    """
    The largest difference between a hand's pose and the pose holding what it holds,
    after each step and for each hand holding something, as entries of their
    homogeneous transformations.
    """

    hands_holding: list[str]
    """
    The names of the bodies held, for each entry of :attr:`grip_errors`.
    """

    arm_positions: list[list[np.ndarray]]
    """
    The joint positions of each of Tracy's led arms after every 25th step.
    """

    fastest_joint_speeds: list[np.ndarray]
    """
    For each of Tracy's led arms, how fast each of its joints turned at most from one
    step to the next, in radians per second.
    """

    most_arm_moves_in_a_step: int
    """
    The most times one of Tracy's led arms was put in other joint positions within one
    step of the simulation.
    """

    deepest_pad_press: float
    """
    How far the pads of Tracy's left gripper reached into what that hand held at most,
    after every 25th step, in metres; zero if they never reached in.
    """

    hand_offset_at_hold: np.ndarray
    """
    How far the tip of Tracy's left hand is from the middle of the halving's circuit
    along the floor's axes when the hand takes hold of the avocado, in metres.
    """

    deepest_unwanted_reach: float = 0.0
    """
    How far a led body touching the fruit, a link of Tracy's arms, the knife or the
    spoon, reached at most into a piece it was not passing through, after every 25th
    step, in metres; zero if none ever did.
    """


def link_distances(
    *, simulation: Any, link_names: set[str], body_name: str
) -> dict[str, float]:
    """
    :param simulation: A MuJoCo simulation of the fruit with Tracy's links in it.
    :param link_names: Names of some of Tracy's links.
    :param body_name: The name of a body of the simulation.
    :return: How far each of those links' meshes is from the body's colliding geoms at
        the closest, in metres, below zero where it reaches in, by the link's name.
    """
    model, data = simulation.model, simulation.data
    body = simulation.body_id(body_name=body_name)
    targets = [
        geom
        for geom in range(model.ngeom)
        if model.geom_bodyid[geom] == body
        and (model.geom_contype[geom] or model.geom_conaffinity[geom])
    ]
    distances = {}
    for geom in range(model.ngeom):
        link = mujoco.mj_id2name(
            model, mujoco.mjtObj.mjOBJ_BODY, model.geom_bodyid[geom]
        )
        if link not in link_names:
            continue
        for target in targets:
            distance = mujoco.mj_geomDistance(
                model, data, geom, target, 0.01, np.zeros(6)
            )
            distances[link] = min(distances.get(link, distance), distance)
    return distances


def deepest_unwanted_reach(*, demonstration: Any) -> float:
    """
    :param demonstration: One of Tracy's demonstrations in MuJoCo.
    :return: How far the geoms of the led bodies that touch the fruit reach at most into
        the colliding geoms of the pieces they are not passing through, as the bodies
        stand after the last step, in metres; zero if they reach into none.
    """
    simulation = demonstration.simulation
    model, data = simulation.model, simulation.data
    deepest = 0.0
    for body_name, geom_names in simulation.fruit_touching_geoms.items():
        passed = demonstration.passing.get(body_name, frozenset())
        tools = [model.geom(geom_name).id for geom_name in geom_names]
        for piece in demonstration.fruit.pieces:
            if piece.body_name in passed:
                continue
            for tool in tools:
                for geom in simulation.colliding_geoms(body_name=piece.body_name):
                    if np.linalg.norm(data.geom_xpos[tool] - data.geom_xpos[geom]) > (
                        model.geom_rbound[tool] + model.geom_rbound[geom]
                    ):
                        continue
                    distance = mujoco.mj_geomDistance(
                        model, data, tool, geom, 0.0, None
                    )
                    deepest = max(deepest, -distance)
    return deepest


def tracy_demonstration(
    *,
    module_name: str = "demos.tracy_cutting_demo",
    class_name: str = "TracyCuttingDemonstration",
    firmness: float | None = None,
    pit_seed: int = 7,
) -> Any:
    """
    :param module_name: The module of the demonstration.
    :param class_name: The demonstration's class in that module.
    :param firmness: How firm the avocado is, in newtons; None for the seed's.
    :param pit_seed: The seed of the avocado.
    :return: Tracy's demonstration with the avocado of the seed in MuJoCo, headless,
        without a world of the pieces.
    """
    if not Tracy.is_description_installed():
        pytest.skip("Tracy's description is not installed")
    demo = importlib.import_module(module_name)
    if not knife_mesh_installed(
        importlib.import_module("demos.tracy_demonstration").MeshKnife()
    ):
        pytest.skip("The ROS package of the knife's mesh is not installed")
    kwargs = {} if firmness is None else {"firmness": firmness}
    return getattr(demo, class_name)(
        headless=True, pit_seed=pit_seed, fruit_world=None, **kwargs
    )


def run_tracy(*, demonstration: Any) -> TracyRun:
    """
    :param demonstration: Tracy's demonstration, not yet run.
    :return: The demonstration run to its end, measured.
    """
    run = TracyRun(
        demonstration=demonstration,
        grip_errors=[],
        hands_holding=[],
        arm_positions=[],
        fastest_joint_speeds=[
            np.zeros(len(arm.joint_positions)) for arm in demonstration.robot.arms
        ],
        most_arm_moves_in_a_step=0,
        deepest_pad_press=0.0,
        hand_offset_at_hold=np.full(2, np.nan),
    )
    step = demonstration.step
    take_hold_of_avocado = demonstration.take_hold_of_avocado
    robot = demonstration.robot
    time_step = demonstration.simulation.time_step
    previous_positions = [arm.joint_positions.copy() for arm in robot.arms]
    move_arm = robot.move_arm
    moves_in_this_step = [0 for _ in robot.arms]

    def move_arm_and_count(
        *, arm: Any, simulation: Any, joint_positions: np.ndarray
    ) -> None:
        if not np.array_equal(joint_positions, arm.joint_positions):
            moves_in_this_step[robot.arms.index(arm)] += 1
        move_arm(arm=arm, simulation=simulation, joint_positions=joint_positions)

    def step_and_measure_the_grips() -> None:
        step()
        run.most_arm_moves_in_a_step = max(
            run.most_arm_moves_in_a_step, *moves_in_this_step
        )
        moves_in_this_step[:] = [0 for _ in robot.arms]
        for number, arm in enumerate(robot.arms):
            speeds = (
                np.abs(arm.joint_positions - previous_positions[number]) / time_step
            )
            np.maximum(
                run.fastest_joint_speeds[number],
                speeds,
                out=run.fastest_joint_speeds[number],
            )
            previous_positions[number] = arm.joint_positions.copy()
        for arm in robot.arms:
            if arm.held is None:
                continue
            body = demonstration.simulation.led_body_pose(body_name=arm.held.body_name)
            holding = body.transformation() @ arm.held.tip_in_body
            run.grip_errors.append(
                float(np.abs(robot.tip_pose(arm=arm) - holding).max())
            )
            run.hands_holding.append(arm.held.body_name)
        if (
            round(demonstration.simulated_time / demonstration.simulation.time_step)
            % 25
            == 0
        ):
            run.arm_positions.append([arm.joint_positions.copy() for arm in robot.arms])
            run.deepest_unwanted_reach = max(
                run.deepest_unwanted_reach,
                deepest_unwanted_reach(demonstration=demonstration),
            )
            holding = demonstration.holding_arm
            if holding.held is not None:
                end_effector = holding.kinematics.arm.end_effector
                distances = link_distances(
                    simulation=demonstration.simulation,
                    link_names={
                        pad.name.name
                        for pad in (end_effector.thumb.tip, end_effector.finger.tip)
                    },
                    body_name=holding.held.body_name,
                )
                run.deepest_pad_press = max(
                    run.deepest_pad_press, -min(distances.values(), default=0.0)
                )

    def take_hold_and_measure_where() -> None:
        take_hold_of_avocado()
        circuit = demonstration.halving.circuit(
            demonstration=demonstration, fruit_pose=demonstration.whole_fruit
        )
        tip = robot.tip_pose(arm=demonstration.holding_arm)[:3, 3]
        run.hand_offset_at_hold = tip[:2] - circuit.centre[:2]

    demonstration.step = step_and_measure_the_grips
    demonstration.take_hold_of_avocado = take_hold_and_measure_where
    robot.move_arm = move_arm_and_count
    demonstration.run()
    return run


@pytest.fixture(scope="module")
def tracy_cutting_run(cutting: ModuleType) -> TracyRun:
    """
    Tracy halving the avocado of seed 7 in MuJoCo, headless, without a world of the
    pieces.
    """
    return run_tracy(demonstration=tracy_demonstration())


@pytest.fixture(scope="module")
def tracy_cutting_run_with_the_avocado_pushed(cutting: ModuleType) -> TracyRun:
    """
    Tracy's run of :func:`tracy_cutting_run`, the avocado pushed 3 cm away from Tracy
    two seconds after it has come to rest, while Tracy's left hand comes down onto it.
    """
    demonstration = tracy_demonstration()
    step = demonstration.step
    pushed = []

    def step_and_push_the_avocado_once() -> None:
        step()
        if pushed or demonstration.simulated_time < demonstration.rest_duration + 2.0:
            return
        piece = demonstration.fruit.pieces[0]
        pose = demonstration.fruit.pose_of(piece=piece)
        demonstration.simulation.put_free_body(
            body_name=piece.body_name,
            pose=cutting.BodyPose(
                position=pose.position + np.array([0.03, 0.0, 0.0]),
                quaternion=pose.quaternion,
                velocity=np.zeros(6),
            ),
        )
        pushed.append(pose)

    demonstration.step = step_and_push_the_avocado_once
    return run_tracy(demonstration=demonstration)


@dataclass(kw_only=True)
class TracyPitRemovalRun:
    """
    Tracy's pit removal, run to its end, with what its opening of the avocado started
    from.
    """

    run: TracyRun
    """
    The run, measured.
    """

    upper_half_name: str
    """
    The name of the body of the half Tracy twists off.
    """

    lower_half_centre: np.ndarray
    """
    Where the centre of mass of the half keeping the pit was as the opening began, in
    the scene, in metres.
    """

    pit_centres: list[np.ndarray]
    """
    Where the pit's centre of mass was after each step from when it came free of the
    flesh until Tracy let go of it, in the scene, in metres.
    """

    emptied_half_corners: np.ndarray
    """
    The corners of the outline of the half the pit came out of, as it came free, in the
    scene, in metres.
    """

    upper_half_carried_from: np.ndarray
    """
    Where the centre of mass of the half Tracy twists off was when Tracy looked for room
    to set it down, in the scene, in metres.
    """

    upper_half_offset: np.ndarray
    """
    How far Tracy's search for room sent the half it twisted off, in the scene, in
    metres.
    """

    pit_lowest_at_release: float
    """
    The height of the lowest corner of the pit's outline as Tracy let go of it, in the
    scene, in metres.
    """


@pytest.fixture(scope="module")
def tracy_pit_removal_run(cutting: ModuleType) -> TracyPitRemovalRun:
    """
    Tracy halving, opening and taking the pit out of the avocado of seed 7 in MuJoCo,
    headless, without a world of the pieces.
    """
    demonstration = tracy_demonstration(
        module_name="demos.tracy_pit_removal_demo",
        class_name="TracyPitRemovalDemonstration",
    )
    open_avocado = demonstration.open_avocado
    opening = {}

    def open_avocado_and_record_the_halves() -> None:
        lower = demonstration.lower_half()
        opening["upper"] = next(
            piece.body_name
            for piece in demonstration.fruit.pieces
            if piece is not lower
        )
        opening["lower"] = demonstration.simulation.centre_of_mass(
            body_name=lower.body_name
        )
        open_avocado()

    fruit = demonstration.fruit
    separate = fruit.separate
    release = fruit.release
    step = demonstration.step
    pit_centres = []
    freed = {}

    def separate_and_record_the_pit(*, piece: Any, material: Any) -> Any:
        before = set(fruit.pieces)
        freed["pit"] = separate(piece=piece, material=material)
        emptied = next(
            entry
            for entry in fruit.pieces
            if entry not in before and entry is not freed["pit"]
        )
        freed["emptied"] = fruit.pose_of(piece=emptied).to_world(
            points=emptied.outline.vertices
        )
        return freed["pit"]

    def release_and_stop_recording(*, pieces: list[Any]) -> None:
        pit = freed.pop("pit", None)
        if pit is not None:
            freed["lowest"] = (
                fruit.pose_of(piece=pit)
                .to_world(points=pit.outline.vertices)[:, 2]
                .min()
            )
        release(pieces=pieces)

    def step_and_record_the_pit() -> None:
        step()
        if "pit" in freed:
            pit_centres.append(
                demonstration.simulation.centre_of_mass(
                    body_name=freed["pit"].body_name
                )
            )

    room_offset = demonstration.room_offset

    def find_room_and_record_it(*, work: np.ndarray) -> np.ndarray:
        if "offset" not in opening:
            opening["carried_from"] = demonstration.simulation.centre_of_mass(
                body_name=opening["upper"]
            )
            opening["offset"] = room_offset(work=work)
        return opening["offset"]

    demonstration.open_avocado = open_avocado_and_record_the_halves
    demonstration.room_offset = find_room_and_record_it
    fruit.separate = separate_and_record_the_pit
    fruit.release = release_and_stop_recording
    demonstration.step = step_and_record_the_pit
    run = run_tracy(demonstration=demonstration)
    return TracyPitRemovalRun(
        run=run,
        upper_half_name=opening["upper"],
        lower_half_centre=opening["lower"],
        pit_centres=pit_centres,
        emptied_half_corners=freed["emptied"],
        upper_half_carried_from=opening["carried_from"],
        upper_half_offset=opening["offset"],
        pit_lowest_at_release=freed["lowest"],
    )


@dataclass(kw_only=True)
class TracyDicingRun:
    """
    Tracy's dicing, run to its end, with what it diced.
    """

    run: TracyRun
    """
    The run, measured.
    """

    diced_mass: float
    """
    The mass of the half Tracy diced, in kilograms.
    """

    dice: list[Any]
    """
    The pieces the half was diced into.
    """

    parts_left_uncut: list[float]
    """
    For each die and each cut of the dicing, the volume of the smaller of the two parts
    the cut's plane divides the die into where it was cut, in cubic metres.
    """

    blade_points_in_lower_half: int
    """
    How many points of the knife's blade lay inside the convex hull of the lower half,
    which keeps the pit, summed over every step while Tracy diced.
    """

    gripper_approaches: list[np.ndarray]
    """
    The direction the right gripper approaches the knife's handle along, in the scene,
    at each step of a dicing stroke.
    """

    free_dice: int
    """
    How many pieces of the diced half were free to move, summed over every step while
    Tracy diced.
    """

    lower_half_carried_from: np.ndarray
    """
    Where the centre of mass of the lower half was when Tracy looked for room to set it
    down out of the way of the dicing, in the scene, in metres.
    """

    lower_half_offset: np.ndarray
    """
    How far Tracy's search for room sent the lower half, in the scene, in metres.
    """


@pytest.fixture(scope="module")
def tracy_dicing_run(cutting: ModuleType) -> TracyDicingRun:
    """
    Tracy halving, opening and dicing the upper half of the avocado of seed 7 in
    MuJoCo, headless, without a world of the pieces.
    """
    demonstration = tracy_demonstration(
        module_name="demos.tracy_dicing_demo", class_name="TracyDicingDemonstration"
    )
    dice = demonstration.dice
    cut_points = demonstration.cut_points
    cut_along = demonstration.cut_along
    step = demonstration.step
    planes = []
    diced = {"blade points in lower half": 0, "approaches": [], "free dice": 0}
    scene_name = importlib.import_module("demos.studio").SceneName
    knife_name = scene_name.KNIFE
    blade = next(
        shape.surface
        for shape in demonstration.knife.shapes()
        if shape.name == scene_name.BLADE
    )
    blade_points = blade.vertices[:: max(1, len(blade.vertices) // 300)]
    grip = demonstration.knife.grip_pose()

    def cut_along_and_record(
        *, stroke: Any, holds_cut_pieces: bool = False
    ) -> list[Any]:
        diced["stroking"] = True
        made = cut_along(stroke=stroke, holds_cut_pieces=holds_cut_pieces)
        diced["stroking"] = False
        return made

    def step_and_record_the_knife() -> None:
        step()
        if not diced.get("dicing"):
            return
        knife = demonstration.simulation.led_body_pose(body_name=knife_name)
        lower = demonstration.lower_half()
        diced["free dice"] += sum(
            not demonstration.fruit.is_held(piece=piece)
            for piece in demonstration.fruit.pieces
            if piece is not lower
        )
        lower_pose = demonstration.fruit.pose_of(piece=lower)
        hull = lower.outline.convex_hull
        in_lower = (
            knife.to_world(points=blade_points) - lower_pose.position
        ) @ lower_pose.rotation()
        offsets = np.einsum("ij,ij->i", hull.face_normals, hull.triangles[:, 0])
        diced["blade points in lower half"] += int(
            (in_lower @ hull.face_normals.T <= offsets).all(axis=1).sum()
        )
        if diced.get("stroking"):
            diced["approaches"].append((knife.transformation() @ grip)[:3, 2])

    def cut_points_and_record(*, pieces: list[Any], normal: np.ndarray) -> list[Any]:
        points = cut_points(pieces=pieces, normal=normal)
        planes.extend(
            cutting.CuttingPlane(point=point, normal=normal) for point in points
        )
        return points

    room_offset = demonstration.room_offset

    def find_room_and_record_it(*, work: np.ndarray) -> np.ndarray:
        held = demonstration.holding_arm.held.body_name
        if held == demonstration.lower_half().body_name:
            diced["lower from"] = demonstration.simulation.centre_of_mass(
                body_name=held
            )
            diced["lower offset"] = room_offset(work=work)
            return diced["lower offset"]
        return room_offset(work=work)

    demonstration.room_offset = find_room_and_record_it

    def dice_and_record(*, piece: Any) -> list[Any]:
        diced["mass"] = piece.mass_distribution().mass
        diced["dicing"] = True
        diced["dice"] = dice(piece=piece)
        diced["dicing"] = False
        diced["parts"] = [
            min(
                sum(sides)
                for sides in zip(
                    *(
                        (
                            side.volume()
                            for side in part.solid.split_by_plane(
                                tuple(seen.normal), float(seen.normal @ seen.point)
                            )
                        )
                        for part in die.parts
                    )
                )
            )
            for die in diced["dice"]
            for seen in (
                plane.seen_from(pose=demonstration.fruit.pose_of(piece=die))
                for plane in planes
            )
        ]
        return diced["dice"]

    demonstration.cut_points = cut_points_and_record
    demonstration.dice = dice_and_record
    demonstration.cut_along = cut_along_and_record
    demonstration.step = step_and_record_the_knife
    run = run_tracy(demonstration=demonstration)
    return TracyDicingRun(
        run=run,
        diced_mass=diced["mass"],
        dice=diced["dice"],
        parts_left_uncut=diced["parts"],
        blade_points_in_lower_half=diced["blade points in lower half"],
        gripper_approaches=diced["approaches"],
        free_dice=diced["free dice"],
        lower_half_carried_from=diced["lower from"],
        lower_half_offset=diced["lower offset"],
    )


def test_tracy_sets_the_lower_half_down_where_it_found_room_before_dicing(
    tracy_dicing_run,
):
    """
    Before dicing, Tracy sets the lower half down on the board where its search for
    room, away from where the upper half is diced, sent it.
    """
    demonstration = tracy_dicing_run.run.demonstration
    centre = demonstration.simulation.centre_of_mass(
        body_name=demonstration.lower_half().body_name
    )
    np.testing.assert_allclose(
        centre[:2] - tracy_dicing_run.lower_half_carried_from[:2],
        tracy_dicing_run.lower_half_offset[:2],
        atol=0.015,
    )


def test_tracy_cuts_the_half_wherever_its_dicing_crosses_it(tracy_dicing_run):
    """
    No cut of Tracy's dicing crosses a die where it would cut off a piece: on one side
    of each cut's plane, every die keeps less than the fruit cuts off.
    """
    fruit = tracy_dicing_run.run.demonstration.fruit
    assert len(tracy_dicing_run.dice) > 1
    assert max(tracy_dicing_run.parts_left_uncut) < fruit.smallest_piece_volume


def test_tracys_knife_keeps_out_of_the_lower_half_while_dicing(tracy_dicing_run):
    """
    While Tracy dices the upper half, the knife's blade never goes into the lower half,
    which keeps the pit.
    """
    assert tracy_dicing_run.blade_points_in_lower_half == 0


def test_tracy_holds_the_knife_from_its_own_side_while_dicing(tracy_dicing_run):
    """
    At every step of a dicing stroke, Tracy's right gripper approaches the knife's
    handle from Tracy's side or from beside it, never from beyond the knife.
    """
    away_from_tracy = -tracy_dicing_run.run.demonstration.robot.placement[:3, 3]
    away_from_tracy[2] = 0.0
    away_from_tracy /= np.linalg.norm(away_from_tracy)
    assert tracy_dicing_run.gripper_approaches
    assert (
        min(
            approach @ away_from_tracy
            for approach in tracy_dicing_run.gripper_approaches
        )
        >= -1e-9
    )


def test_tracy_holds_each_die_where_it_lies_from_the_step_it_is_cut(tracy_dicing_run):
    """
    While Tracy dices the upper half, every piece of it is held where it lies, from the
    step it is cut off.
    """
    assert tracy_dicing_run.free_dice == 0


def test_dicing_keeps_all_of_the_half(tracy_dicing_run):
    """
    The dice together weigh what the half did.
    """
    assert sum(
        piece.mass_distribution().mass for piece in tracy_dicing_run.dice
    ) == pytest.approx(tracy_dicing_run.diced_mass, rel=1e-3)


@dataclass(kw_only=True)
class TracyScoringRun:
    """
    Tracy's scooping, run to its end, with what its grid in the skin left of the half.
    """

    run: TracyRun
    """
    The run, measured.
    """

    skin_volume: float
    """
    The volume of the skin of the half Tracy scored, in cubic metres.
    """

    scored_mass: float
    """
    The mass of the half Tracy scored, in kilograms.
    """

    pieces: list[Any]
    """
    The pieces the grid left of the half.
    """

    adhesions: list[Any]
    """
    The adhesions between the pieces once the grid was scored.
    """

    skin: Any
    """
    The skin of the scored half, once the dice were taken off it.
    """

    dice: list[Any]
    """
    The dice sticking to the skin before Tracy scoops.
    """

    release_heights: list[float]
    """
    How high above the board the lowest point of the spoon and of the dice on it was
    each time Tracy let dice fall off the spoon, in metres.
    """


@pytest.fixture(scope="module")
def tracy_scooping_run(cutting: ModuleType) -> TracyScoringRun:
    """
    Tracy halving and opening the avocado of seed 7 in MuJoCo, headless, without a
    world of the pieces, taking the pit out, scoring a grid into the lower half and
    scooping it out.
    """
    demonstration = tracy_demonstration(
        module_name="demos.tracy_scooping_demo",
        class_name="TracyScoopingDemonstration",
    )
    dice = demonstration.dice
    scored = {}

    def dice_and_record(*, piece: Any) -> list[Any]:
        scored["skin"] = piece.part_of(
            material=cutting.FruitMaterial.SKIN
        ).solid.volume()
        scored["mass"] = piece.mass_distribution().mass
        scored["pieces"] = dice(piece=piece)
        scored["adhesions"] = list(demonstration.fruit.adhesions)
        return scored["pieces"]

    score_grid = demonstration.score_grid

    def score_grid_and_record(*, piece: Any) -> Any:
        skin = score_grid(piece=piece)
        stuck = {
            adhesion.held
            for adhesion in demonstration.fruit.adhesions
            if adhesion.holder == skin.body_name
        }
        scored["skinned"] = skin
        scored["dice"] = [
            entry for entry in demonstration.fruit.pieces if entry.body_name in stuck
        ]
        return skin

    release = demonstration.fruit.release
    release_heights = []

    def release_and_record(*, pieces: list[Any]) -> None:
        if pieces and {piece.body_name for piece in pieces} <= {
            die.body_name for die in scored.get("dice", [])
        }:
            spoon_name = demonstration.spoon.bowl().body_name
            spoon_points = demonstration.simulation.led_body_pose(
                body_name=spoon_name
            ).to_world(points=demonstration.spoon.surface().vertices)
            lowest = min(
                spoon_points[:, 2].min(),
                *(
                    demonstration.fruit.pose_of(piece=piece)
                    .to_world(points=piece.outline.vertices)[:, 2]
                    .min()
                    for piece in pieces
                ),
            )
            release_heights.append(float(lowest - demonstration.board_size[2]))
        release(pieces=pieces)

    demonstration.dice = dice_and_record
    demonstration.score_grid = score_grid_and_record
    demonstration.fruit.release = release_and_record
    run = run_tracy(demonstration=demonstration)
    return TracyScoringRun(
        run=run,
        skin_volume=scored["skin"],
        scored_mass=scored["mass"],
        pieces=scored["pieces"],
        adhesions=scored["adhesions"],
        skin=scored["skinned"],
        dice=scored["dice"],
        release_heights=release_heights,
    )


def test_tracys_grid_leaves_the_skin_whole(cutting, tracy_scooping_run):
    """
    The grid Tracy scores into the half cuts none of its skin: one piece keeps all of
    it.
    """
    skinned = [
        piece
        for piece in tracy_scooping_run.pieces
        if cutting.FruitMaterial.SKIN in piece.materials()
    ]
    assert len(skinned) == 1
    assert skinned[0].part_of(
        material=cutting.FruitMaterial.SKIN
    ).solid.volume() == pytest.approx(tracy_scooping_run.skin_volume, rel=1e-3)


def test_tracys_grid_cuts_the_flesh_into_dice_stuck_to_the_skin(
    cutting, tracy_scooping_run
):
    """
    The grid cuts the half's flesh into dice, each sticking to the piece with the skin.
    """
    skin = next(
        piece
        for piece in tracy_scooping_run.pieces
        if cutting.FruitMaterial.SKIN in piece.materials()
    )
    dice = [piece for piece in tracy_scooping_run.pieces if piece is not skin]
    assert len(dice) > 1
    assert {
        adhesion.held
        for adhesion in tracy_scooping_run.adhesions
        if adhesion.holder == skin.body_name
    } == {die.body_name for die in dice}


def test_scoring_keeps_all_of_the_half(tracy_scooping_run):
    """
    The pieces the grid leaves weigh together what the half did.
    """
    assert sum(
        piece.mass_distribution().mass for piece in tracy_scooping_run.pieces
    ) == pytest.approx(tracy_scooping_run.scored_mass, rel=1e-3)


def dice_over_the_skin(*, run: TracyScoringRun) -> dict[str, bool]:
    """
    :param run: Tracy's scooping, run to its end.
    :return: For each die, by the name of its body, whether its centre of mass lies
        over the skin's outline.
    """
    demonstration = run.run.demonstration
    corners = demonstration.fruit.pose_of(piece=run.skin).to_world(
        points=run.skin.outline.vertices
    )
    lowest, highest = corners.min(axis=0)[:2], corners.max(axis=0)[:2]
    over = {}
    for die in run.dice:
        centre = demonstration.simulation.centre_of_mass(body_name=die.body_name)[:2]
        over[die.body_name] = bool(np.all((centre >= lowest) & (centre <= highest)))
    return over


def test_tracy_scoops_dice_out_of_the_skin_onto_the_board(tracy_scooping_run):
    """
    Tracy's spoon scoops dice out: each die that came loose of the skin lies beside it,
    lower than the half's cut face.
    """
    demonstration = tracy_scooping_run.run.demonstration
    stuck = {adhesion.held for adhesion in demonstration.fruit.adhesions}
    over_the_skin = dice_over_the_skin(run=tracy_scooping_run)
    corners = demonstration.fruit.pose_of(piece=tracy_scooping_run.skin).to_world(
        points=tracy_scooping_run.skin.outline.vertices
    )
    scooped = [die for die in tracy_scooping_run.dice if die.body_name not in stuck]
    assert scooped
    for die in scooped:
        assert not over_the_skin[die.body_name]
        assert (
            demonstration.simulation.centre_of_mass(body_name=die.body_name)[2]
            < corners[:, 2].max()
        )


def test_tracy_lets_the_scooped_dice_fall_from_just_above_the_board(
    tracy_scooping_run,
):
    """
    Tracy lowers the spoon before it lets the dice on it fall, until the spoon or a die
    is its drop height above the board.
    """
    demonstration = tracy_scooping_run.run.demonstration
    assert tracy_scooping_run.release_heights
    for height in tracy_scooping_run.release_heights:
        assert height == pytest.approx(demonstration.drop_height, abs=0.003)


def test_dice_left_in_the_skin_still_stick_to_it(tracy_scooping_run):
    """
    Each die still over the skin once Tracy has scooped sticks to the skin.
    """
    adhesions = tracy_scooping_run.run.demonstration.fruit.adhesions
    stuck = {
        adhesion.held
        for adhesion in adhesions
        if adhesion.holder == tracy_scooping_run.skin.body_name
    }
    over_the_skin = dice_over_the_skin(run=tracy_scooping_run)
    assert {name for name, over in over_the_skin.items() if over} == stuck


@dataclass(kw_only=True)
class TracyKnifePeelingRun:
    """
    Tracy's peeling with the knife, run to its end, with what each stroke made.
    """

    run: TracyRun
    """
    The run, measured.
    """

    avocado_centre: np.ndarray
    """
    Where the avocado's centre of mass was as Tracy picked it up, in the scene, in
    metres.
    """

    strokes: list[list[set[Any]]]
    """
    The materials of each piece each stroke of the knife made, stroke by stroke.
    """

    links_in_released_avocado: set[str]
    """
    The names of the links of Tracy's left gripper that reached into the avocado after
    every 25th step from when the hand had let go of it and opened.
    """


@pytest.fixture(scope="module")
def tracy_knife_peeling_run(cutting: ModuleType) -> TracyKnifePeelingRun:
    """
    Tracy picking up the avocado of seed 7 and peeling it in the air with the knife in
    MuJoCo, headless, without a world of the pieces.
    """
    demonstration = tracy_demonstration(
        module_name="demos.tracy_knife_peeling_demo",
        class_name="TracyKnifePeelingDemonstration",
    )
    pick_up_avocado = demonstration.pick_up_avocado
    cut_along = demonstration.cut_along
    let_go = demonstration.let_go
    step = demonstration.step
    picked = {}
    strokes = []
    released = {}
    reaching_in = set()
    gripper_links = {
        body.name.name
        for body in demonstration.holding_arm.kinematics.arm.end_effector.bodies
    }

    def pick_up_and_record_where() -> None:
        picked["centre"] = demonstration.simulation.centre_of_mass(
            body_name=demonstration.fruit.pieces[0].body_name
        )
        pick_up_avocado()

    def cut_and_record_the_pieces(*, stroke: Any) -> Any:
        cuts = cut_along(stroke=stroke)
        strokes.append([cut.piece.materials() for cut in cuts])
        return cuts

    def let_go_and_record_what() -> None:
        body_name = demonstration.holding_arm.held.body_name
        let_go()
        released["body"] = body_name

    def step_and_record_the_fingers_in_it() -> None:
        step()
        simulation = demonstration.simulation
        if (
            "body" not in released
            or round(demonstration.simulated_time / simulation.time_step) % 25
        ):
            return
        reaching_in.update(
            link
            for link, distance in link_distances(
                simulation=simulation,
                link_names=gripper_links,
                body_name=released["body"],
            ).items()
            if distance < 0.0
        )

    demonstration.pick_up_avocado = pick_up_and_record_where
    demonstration.cut_along = cut_and_record_the_pieces
    demonstration.let_go = let_go_and_record_what
    demonstration.step = step_and_record_the_fingers_in_it
    run = run_tracy(demonstration=demonstration)
    return TracyKnifePeelingRun(
        run=run,
        avocado_centre=picked["centre"],
        strokes=strokes,
        links_in_released_avocado=reaching_in,
    )


def test_tracy_peels_one_strip_off_with_each_stroke(cutting, tracy_knife_peeling_run):
    """
    Each of Tracy's strokes takes one strip of skin and flesh off and leaves the rest
    of the avocado round the pit whole, once for each strip of the demonstration.
    """
    material = cutting.FruitMaterial
    demonstration = tracy_knife_peeling_run.run.demonstration
    strip = {material.FLESH, material.SKIN}
    assert (
        tracy_knife_peeling_run.strokes
        == [[strip, strip | {material.PIT}]] * demonstration.strip_count
    )


def test_tracy_peels_the_skin_off_from_the_stem_to_the_hand(
    cutting, tracy_knife_peeling_run
):
    """
    Once Tracy has gone round, no skin is left on the avocado along the stretch of its
    long axis its strips run along.
    """
    material = cutting.FruitMaterial
    demonstration = tracy_knife_peeling_run.run.demonstration
    rest = demonstration.fruit.piece_with(material=material.PIT)
    heights = np.linspace(demonstration.strip_end, demonstration.strip_start, 7)[1:]
    skin_left = {
        float(height)
        for height in heights
        if rest.section(
            plane=cutting.CuttingPlane(
                point=np.array([0.0, 0.0, height]), normal=np.array([0.0, 0.0, 1.0])
            ),
            materials={material.SKIN},
        )
        is not None
    }
    assert skin_left == set()


def test_tracys_fingers_keep_out_of_the_avocado_it_has_set_down(
    tracy_knife_peeling_run,
):
    """
    Once Tracy's left hand has let go of the peeled avocado, none of its gripper's
    links reaches into it as the hand leaves.
    """
    assert tracy_knife_peeling_run.links_in_released_avocado == set()


def test_tracy_sets_the_peeled_avocado_down_where_it_lay(
    cutting, tracy_knife_peeling_run
):
    """
    Tracy sets the peeled avocado down on the board where it picked it up.
    """
    demonstration = tracy_knife_peeling_run.run.demonstration
    fruit = demonstration.fruit
    rest = fruit.piece_with(material=cutting.FruitMaterial.PIT)
    centre = demonstration.simulation.centre_of_mass(body_name=rest.body_name)
    lowest = fruit.pose_of(piece=rest).to_world(points=rest.outline.vertices)[:, 2]
    np.testing.assert_allclose(
        centre[:2], tracy_knife_peeling_run.avocado_centre[:2], atol=0.01
    )
    assert lowest.min() == pytest.approx(demonstration.board_size[2], abs=0.003)


def squeezing_demonstration(*, firmness: float) -> Any:
    """
    :param firmness: How firm the avocado is, in newtons.
    :return: Tracy squeezing the avocado of seed 7 of that firmness, not yet run.
    """
    return tracy_demonstration(
        module_name="demos.tracy_squeezing_demo",
        class_name="TracySqueezingDemonstration",
        firmness=firmness,
    )


@pytest.fixture(scope="module")
def tracy_squeezing_run(cutting: ModuleType) -> TracyRun:
    """
    Tracy squeezing a ripe avocado of seed 7, 20 N firm, in MuJoCo, headless, without a
    world of the pieces.
    """
    return run_tracy(demonstration=squeezing_demonstration(firmness=20.0))


@pytest.mark.parametrize("firmness", [120.0, 20.0, 7.0])
def test_tracy_tells_how_ripe_the_avocado_is_by_squeezing_it(cutting, firmness):
    """
    Tracy reads the firmness of an unripe, a ripe and an overripe avocado off a gentle
    squeeze closely enough to tell its stage of ripeness.
    """
    demonstration = squeezing_demonstration(firmness=firmness)
    demonstration.run()
    texture = demonstration.texture
    estimated = demonstration.estimated_firmness()
    assert (
        texture.ripeness(firmness=estimated).stage
        == texture.ripeness(firmness=firmness).stage
    )
    assert estimated == pytest.approx(firmness, rel=0.5)


def test_squeeze_ends_with_the_fingertips_pressing_as_hard_as_asked(
    tracy_squeezing_run,
):
    """
    Tracy's squeeze ends once its fingertips together press the avocado with the
    squeeze's force, before the hand has gone its farthest.
    """
    demonstration = tracy_squeezing_run.demonstration
    readings = demonstration.squeeze_readings
    assert len(readings) > 0
    assert sum(reading.force for reading in readings) >= demonstration.squeeze_force
    assert max(reading.travel for reading in readings) < demonstration.squeeze_limit


@pytest.fixture(scope="module")
def tracy_bruising_run(cutting: ModuleType) -> TracyRun:
    """
    Tracy gripping the overripe avocado of seed 0, whose flesh yields under the most its
    gripper grips with, too hard, halving it and opening it, in MuJoCo, headless,
    without a world of the pieces.
    """
    return run_tracy(
        demonstration=tracy_demonstration(
            module_name="demos.tracy_bruising_demo",
            class_name="TracyBruisingDemonstration",
            pit_seed=0,
        )
    )


def test_tracys_too_hard_grip_shows_brown_on_both_cut_faces(tracy_bruising_run):
    """
    The bruises Tracy's too hard grip leaves on the overripe avocado reach the flesh of
    both halves, so that both show brown where the knife cut through them.
    """
    fruit = tracy_bruising_run.demonstration.fruit
    assert len(fruit.pieces) == 2
    for piece in fruit.pieces:
        assert fruit.bruised_region(piece=piece) is not None


def test_tracys_grip_presses_as_hard_as_its_gripper_grips(tracy_bruising_run):
    """
    Tracy's grip ends once each pad of its left gripper presses the avocado with the
    grip's force.
    """
    demonstration = tracy_bruising_run.demonstration
    end_effector = demonstration.holding_arm.kinematics.arm.end_effector
    for pad in (end_effector.thumb.tip, end_effector.finger.tip):
        assert demonstration.grip_forces[pad.name.name] >= demonstration.grip_force


def tracy_runs() -> pytest.MarkDecorator:
    """
    :return: The parametrization of a test over the fixtures running each of Tracy's
        demonstrations, each giving a :class:`TracyRun`.
    """
    return pytest.mark.parametrize(
        "tracy_run_name",
        [
            "tracy_cutting_run",
            "tracy_pit_removal_run",
            "tracy_dicing_run",
            "tracy_scooping_run",
            "tracy_knife_peeling_run",
            "tracy_squeezing_run",
            "tracy_bruising_run",
        ],
    )


def tracy_run_named(*, request: pytest.FixtureRequest, name: str) -> TracyRun:
    """
    :param request: The request of the test.
    :param name: The name of a fixture of :func:`tracy_runs`.
    :return: The fixture's run.
    """
    value = request.getfixturevalue(name)
    return value if isinstance(value, TracyRun) else value.run


@tracy_runs()
def test_tracy_reaches_into_no_piece_it_is_not_let_through(tracy_run_name, request):
    """
    All through each of Tracy's demonstrations, neither a link of its arms, nor the
    knife, nor the spoon reaches into a piece of the avocado it does not pass through:
    only into what it cuts, holds or scoops, until it has come clear of it again: a
    piece it pushes gives at most 3 mm.
    """
    run = tracy_run_named(request=request, name=tracy_run_name)
    assert run.deepest_unwanted_reach <= 0.003


def test_planner_has_a_body_for_each_piece_where_it_lies(tracy_pit_removal_run):
    """
    Once the avocado is halved, opened and its pit taken out, the planner has a body
    for each of its pieces, standing where the piece lies.
    """
    demonstration = tracy_pit_removal_run.run.demonstration
    demonstration.sync_planner()
    world = demonstration.planner.world
    poses = {
        name: world.compute_forward_kinematics_np(root=world.root, tip=body)
        for name, body in demonstration.planner_pieces.items()
    }
    expected = {
        piece.body_name: demonstration.in_tracys_world(
            transformation=demonstration.fruit.pose_of(piece=piece).transformation()
        )
        for piece in demonstration.fruit.pieces
    }
    assert sorted(poses) == sorted(expected)
    for name, pose in poses.items():
        np.testing.assert_allclose(pose, expected[name], atol=1e-9)


def test_tracy_sets_the_upper_half_down_where_it_found_room(tracy_pit_removal_run):
    """
    Tracy sets the upper half it twisted off down on the board where its search for
    room sent it.
    """
    demonstration = tracy_pit_removal_run.run.demonstration
    upper = demonstration.fruit.piece_named(
        body_name=tracy_pit_removal_run.upper_half_name
    )
    centre = demonstration.simulation.centre_of_mass(body_name=upper.body_name)
    np.testing.assert_allclose(
        centre[:2] - tracy_pit_removal_run.upper_half_carried_from[:2],
        tracy_pit_removal_run.upper_half_offset[:2],
        atol=0.015,
    )


def test_tracy_sets_the_upper_half_down_on_the_board_clear_of_the_lower_one(
    tracy_pit_removal_run,
):
    """
    The upper half Tracy set aside lies inside the board's edge by its edge gap, and
    apart from the lower half by the room's gap.
    """
    demonstration = tracy_pit_removal_run.run.demonstration
    fruit = demonstration.fruit
    upper = demonstration.footprint(
        piece=fruit.piece_named(body_name=tracy_pit_removal_run.upper_half_name)
    )
    emptied = tracy_pit_removal_run.emptied_half_corners
    lower = type(upper)(low=emptied.min(axis=0)[:2], high=emptied.max(axis=0)[:2])
    board = np.array(demonstration.board_size[:2]) / 2
    assert (
        bool(np.all(upper.low >= -board + demonstration.board_edge_gap - 0.005)),
        bool(np.all(upper.high <= board - demonstration.board_edge_gap + 0.005)),
        upper.is_apart_from(other=lower, gap=demonstration.room_gap - 0.005),
    ) == (True, True, True)


def test_pit_tracy_takes_out_never_sinks_into_the_flesh(tracy_pit_removal_run):
    """
    The pit, once free of the flesh, never goes lower than where it came free while it
    is over the half it came out of, so it never passes through the flesh under it.
    """
    centres = np.array(tracy_pit_removal_run.pit_centres)
    corners = tracy_pit_removal_run.emptied_half_corners
    over_the_half = np.all(
        (centres[:, :2] >= corners[:, :2].min(axis=0))
        & (centres[:, :2] <= corners[:, :2].max(axis=0)),
        axis=1,
    )
    assert over_the_half[0]
    assert centres[over_the_half, 2].min() >= centres[0, 2] - 0.001


def test_tracy_lets_go_of_the_pit_just_above_the_board(tracy_pit_removal_run):
    """
    Tracy lets go of the pit when its lowest point is :attr:`drop_height` above the
    board.
    """
    demonstration = tracy_pit_removal_run.run.demonstration
    assert tracy_pit_removal_run.pit_lowest_at_release == pytest.approx(
        demonstration.board_size[2] + demonstration.drop_height, abs=0.001
    )


def test_tracy_lays_the_pit_where_it_belongs(cutting, tracy_pit_removal_run):
    """
    Tracy takes the pit out of the lower half on the knife and lays it on the board at
    its place.
    """
    demonstration = tracy_pit_removal_run.run.demonstration
    fruit = demonstration.fruit
    pit = fruit.piece_with(material=cutting.FruitMaterial.PIT)
    centre = demonstration.simulation.centre_of_mass(body_name=pit.body_name)
    lowest = fruit.pose_of(piece=pit).to_world(points=pit.outline.vertices)[:, 2]
    assert pit.materials() == {cutting.FruitMaterial.PIT}
    np.testing.assert_allclose(centre[:2], demonstration.pit_place[:2], atol=0.01)
    assert lowest.min() == pytest.approx(demonstration.board_size[2], abs=0.003)


def test_tracys_left_hand_holds_the_upper_half_where_it_is_while_it_carries_it(
    tracy_pit_removal_run,
):
    """
    While Tracy's left hand twists the upper half off and carries it aside, the hand
    stays where it closed on the half, within the tolerance of its arm's kinematics.
    """
    run = tracy_pit_removal_run.run
    errors = [
        error
        for error, held in zip(run.grip_errors, run.hands_holding)
        if held == tracy_pit_removal_run.upper_half_name
    ]
    assert len(errors) > 0
    assert max(errors) <= run.demonstration.holding_arm.kinematics.tolerance


def test_nothing_sticks_together_once_tracy_has_taken_the_pit_out(
    tracy_pit_removal_run,
):
    """
    Twisting the upper half off and the knife in the pit breaks every adhesion between
    the pieces.
    """
    assert tracy_pit_removal_run.run.demonstration.fruit.adhesions == []


def test_tracy_halves_the_avocado(tracy_cutting_run):
    """
    Tracy's stroke round the pit leaves the avocado in two halves.
    """
    assert len(tracy_cutting_run.demonstration.fruit.pieces) == 2


def test_tracy_presses_a_pushed_avocado_where_it_then_lies(
    tracy_cutting_run, tracy_cutting_run_with_the_avocado_pushed
):
    """
    An avocado pushed while Tracy's left hand comes down onto it is pressed where it
    then lies, as near its middle as one never pushed.
    """
    pushed = tracy_cutting_run_with_the_avocado_pushed
    assert (
        np.linalg.norm(
            pushed.hand_offset_at_hold - tracy_cutting_run.hand_offset_at_hold
        )
        <= pushed.demonstration.replanning_distance
    )


def test_tracy_halves_a_pushed_avocado(tracy_cutting_run_with_the_avocado_pushed):
    """
    Tracy still halves an avocado pushed while its left hand comes down onto it.
    """
    assert (
        len(tracy_cutting_run_with_the_avocado_pushed.demonstration.fruit.pieces) == 2
    )


def test_tracy_gives_up_on_an_avocado_that_keeps_moving(cutting):
    """
    An avocado pushed again every half second while Tracy's left hand comes down onto
    it stops the run once Tracy has replanned as often as it may.
    """
    demonstration = tracy_demonstration()
    demonstration.replanning_limit = 1
    exceptions = importlib.import_module("demos.exceptions")
    step = demonstration.step
    pushes = []

    def step_and_push_the_avocado_every_half_second() -> None:
        step()
        due = (demonstration.simulated_time - demonstration.rest_duration) // 0.5
        if due <= len(pushes):
            return
        piece = demonstration.fruit.pieces[0]
        pose = demonstration.fruit.pose_of(piece=piece)
        demonstration.simulation.put_free_body(
            body_name=piece.body_name,
            pose=cutting.BodyPose(
                position=pose.position + np.array([0.0, 0.02, 0.0]),
                quaternion=pose.quaternion,
                velocity=np.zeros(6),
            ),
        )
        pushes.append(pose)

    demonstration.step = step_and_push_the_avocado_every_half_second
    with pytest.raises(exceptions.AvocadoKeepsMoving):
        demonstration.run()


@tracy_runs()
def test_tracy_holds_the_knife_by_its_handle_all_through(request, tracy_run_name):
    """
    After every step of the run, Tracy's right gripper holds the knife's handle where
    the knife is, within the tolerance of its arm's kinematics.
    """
    tracy_run = tracy_run_named(request=request, name=tracy_run_name)
    knife_arm = tracy_run.demonstration.knife_arm
    errors = [
        error
        for error, held in zip(tracy_run.grip_errors, tracy_run.hands_holding)
        if held == knife_arm.held.body_name
    ]
    assert len(errors) > 0
    assert max(errors) <= knife_arm.kinematics.tolerance


def test_tracys_left_hand_stays_on_the_avocado_while_it_turns_it(tracy_cutting_run):
    """
    While Tracy's left hand presses the avocado onto the board and turns it under the
    knife, the hand stays where it took hold of the avocado, within the tolerance of its
    arm's kinematics.
    """
    demonstration = tracy_cutting_run.demonstration
    studio = importlib.import_module("demos.studio")
    errors = [
        error
        for error, held in zip(
            tracy_cutting_run.grip_errors, tracy_cutting_run.hands_holding
        )
        if held == studio.SceneName.AVOCADO
    ]
    assert len(errors) > 0
    assert max(errors) <= demonstration.holding_arm.kinematics.tolerance


@tracy_runs()
def test_tracys_arms_keep_apart_all_through(request, tracy_run_name):
    """
    Tracy's two arms never come closer to each other than its planner's least distance
    between them, all through the run.
    """
    tracy_run = tracy_run_named(request=request, name=tracy_run_name)
    demonstration = tracy_run.demonstration
    world = deepcopy(demonstration.knife_arm.kinematics.world)
    tracy = world.get_semantic_annotations_by_type(semantic_annotation_type=Tracy)[0]
    sides = [
        [
            body
            for body in world.get_kinematic_structure_entities_of_branch(
                root=arm.active_connections[0].child
            )
            if isinstance(body, Body) and body.collision.shapes
        ]
        for arm in (tracy.right_arm, tracy.left_arm)
    ]
    least_distance = demonstration.planner.arm_clearance
    checks = {
        CollisionCheck.create_and_validate(
            body_a=right, body_b=left, distance=least_distance
        )
        for right in sides[0]
        for left in sides[1]
    }
    assert len(tracy_run.arm_positions) > 0
    for knife_arm_positions, holding_arm_positions in tracy_run.arm_positions:
        with world.batch_state_changes():
            for arm, positions in (
                (tracy.right_arm, knife_arm_positions),
                (tracy.left_arm, holding_arm_positions),
            ):
                for connection, position in zip(arm.active_connections, positions):
                    connection.position = position
        contacts = world.collision_manager.collision_detector.check_collisions(
            collision_matrix=CollisionMatrix(collision_checks=checks)
        ).contacts
        assert all(contact.distance >= least_distance for contact in contacts)


@pytest.mark.parametrize("width", [0.03, 0.05, 0.07])
def test_tracys_left_gripper_closed_for_a_width_holds_its_pads_that_far_apart(
    cutting, width
):
    """
    Closed to the knuckle position worked out for a width, the meshes of the pads of
    Tracy's left gripper stand that far apart in the simulation.
    """
    demonstration = tracy_demonstration()
    arm = demonstration.holding_arm
    demonstration.robot.close_gripper(
        arm=arm,
        closure=demonstration.closure_for_width(width=width),
        simulation=demonstration.simulation,
    )
    demonstration.step()
    simulation = demonstration.simulation
    model = simulation.model
    end_effector = arm.kinematics.arm.end_effector
    thumb, finger = (
        [
            geom
            for geom in range(model.ngeom)
            if model.geom_bodyid[geom] == simulation.body_id(body_name=pad.name.name)
        ]
        for pad in (end_effector.thumb.tip, end_effector.finger.tip)
    )
    gap = min(
        mujoco.mj_geomDistance(model, simulation.data, one, other, 0.2, np.zeros(6))
        for one in thumb
        for other in finger
    )
    assert gap == pytest.approx(width, abs=0.0002)


def test_tracys_arm_led_into_the_table_stops_the_demonstration(cutting):
    """
    A step with a link of one of Tracy's arms in the table raises instead of leading the
    arm through it.
    """
    demonstration = tracy_demonstration()
    arm = demonstration.holding_arm
    tip = demonstration.robot.tip_pose(arm=arm)
    tip[2, 3] = -0.1
    demonstration.robot.reach(
        arm=arm, simulation=demonstration.simulation, tip_pose=tip
    )
    with pytest.raises(
        importlib.import_module("demos.exceptions").ArmReachesIntoObstacle
    ):
        demonstration.step()


@tracy_runs()
def test_tracys_arms_keep_out_of_the_board_and_the_table_all_through(
    request, tracy_run_name, studio
):
    """
    No link of Tracy's arms, its grippers included, ever reaches into the board or the
    table under it, all through the run; only what its hands hold may.
    """
    tracy_run = tracy_run_named(request=request, name=tracy_run_name)
    world = deepcopy(tracy_run.demonstration.planner.world)
    tracy = world.get_semantic_annotations_by_type(semantic_annotation_type=Tracy)[0]
    surfaces = [world.get_body_by_name(name=studio.SceneName.BOARD), tracy.table.root]
    checks = {
        CollisionCheck.create_and_validate(body_a=link, body_b=surface, distance=0.0)
        for arm in (tracy.right_arm, tracy.left_arm)
        for link in world.get_kinematic_structure_entities_of_branch(
            root=arm.active_connections[0].child
        )
        if isinstance(link, Body)
        and link.collision.shapes
        and link
        not in world.get_kinematic_structure_entities_of_branch(
            root=arm.end_effector.tool_frame
        )
        for surface in surfaces
    }
    assert (
        bodies_reaching_into_each_other(
            tracy_run=tracy_run, world=world, tracy=tracy, checks=checks
        )
        == set()
    )


@tracy_runs()
def test_tracys_knife_keeps_out_of_its_table_all_through(
    request, tracy_run_name, studio
):
    """
    The knife in Tracy's right hand never reaches into Tracy's table under the board,
    all through the run.
    """
    tracy_run = tracy_run_named(request=request, name=tracy_run_name)
    world = deepcopy(tracy_run.demonstration.planner.world)
    tracy = world.get_semantic_annotations_by_type(semantic_annotation_type=Tracy)[0]
    checks = {
        CollisionCheck.create_and_validate(
            body_a=world.get_body_by_name(name=studio.SceneName.KNIFE),
            body_b=tracy.table.root,
            distance=0.0,
        )
    }
    assert (
        bodies_reaching_into_each_other(
            tracy_run=tracy_run, world=world, tracy=tracy, checks=checks
        )
        == set()
    )


def bodies_reaching_into_each_other(
    *, tracy_run: TracyRun, world: World, tracy: Tracy, checks: set[CollisionCheck]
) -> set[tuple[str, str]]:
    """
    :param tracy_run: A run of one of Tracy's demonstrations.
    :param world: A copy of the planner's world of that run.
    :param tracy: Tracy in that world.
    :param checks: Checks between bodies of that world.
    :return: The names of the checked bodies that reached into each other with Tracy's
        arms where they were at some step the run recorded.
    """
    assert len(tracy_run.arm_positions) > 0
    reaching_in = set()
    for knife_arm_positions, holding_arm_positions in tracy_run.arm_positions:
        with world.batch_state_changes():
            for arm, positions in (
                (tracy.right_arm, knife_arm_positions),
                (tracy.left_arm, holding_arm_positions),
            ):
                for connection, position in zip(arm.active_connections, positions):
                    connection.position = position
        contacts = world.collision_manager.collision_detector.check_collisions(
            collision_matrix=CollisionMatrix(collision_checks=checks)
        ).contacts
        reaching_in |= {
            (contact.body_a.name.name, contact.body_b.name.name)
            for contact in contacts
            if contact.distance < 0.0
        }
    return reaching_in


@tracy_runs()
def test_tracys_arms_are_moved_at_most_once_a_step(request, tracy_run_name):
    """
    Within one step of the simulation each of Tracy's arms is put in new joint
    positions at most once, so what is simulated is the one posture the step chose.
    """
    tracy_run = tracy_run_named(request=request, name=tracy_run_name)
    assert tracy_run.most_arm_moves_in_a_step == 1


@tracy_runs()
def test_tracys_pads_press_into_what_they_hold_no_deeper_than_the_grip_squeezes(
    request, tracy_run_name
):
    """
    The pads of Tracy's left gripper reach no deeper into what that hand holds than the
    gripper is closed narrower than it.
    """
    tracy_run = tracy_run_named(request=request, name=tracy_run_name)
    assert tracy_run.deepest_pad_press <= tracy_run.demonstration.grip_squeeze


@pytest.fixture(scope="module")
def tracys_described_joint_speeds() -> dict[str, float]:
    """
    How fast each joint of Tracy may turn as its description gives it, before
    :class:`Tracy` slows its arms down, in radians per second, by the joint's name.
    """
    if not Tracy.is_description_installed():
        pytest.skip("Tracy's description is not installed")
    world = URDFParser.from_file(file_path=Tracy.get_ros_file_path()).create_world()
    return {
        connection.name.name: connection.dof.limits.upper.velocity
        for connection in world.connections
        if isinstance(connection, ActiveConnection1DOF)
    }


@tracy_runs()
def test_tracys_joints_never_turn_faster_than_its_description_allows(
    request, tracy_run_name, tracys_described_joint_speeds
):
    """
    No joint of Tracy's arms ever turns faster from one step to the next than the
    velocity limit its description gives it.
    """
    tracy_run = tracy_run_named(request=request, name=tracy_run_name)
    too_fast = {
        connection.name.name
        for arm, speeds in zip(
            tracy_run.demonstration.robot.arms, tracy_run.fastest_joint_speeds
        )
        for connection, speed in zip(arm.kinematics.arm.active_connections, speeds)
        if speed > tracys_described_joint_speeds[connection.name.name]
    }
    assert too_fast == set()


@tracy_runs()
def test_links_of_tracys_arms_are_where_their_joints_put_them(request, tracy_run_name):
    """
    Each link of each of Tracy's led arms is led to where the arm's joints put it.
    """
    tracy_run = tracy_run_named(request=request, name=tracy_run_name)
    demonstration = tracy_run.demonstration
    robot = demonstration.robot
    for arm in robot.arms:
        for body, pose in zip(
            arm.moved_bodies, robot.link_poses(arm=arm, bodies=arm.moved_bodies)
        ):
            led = demonstration.simulation.led_body_pose(body_name=body.name.name)
            assert led.position == pytest.approx(pose.position, abs=1e-9)
            assert abs(led.quaternion @ pose.quaternion) == pytest.approx(1.0, abs=1e-9)


@pytest.mark.parametrize("pit_seed", [3, 7])
def test_tracys_cut_leaves_most_of_the_pit_below_it(cutting, pit_seed):
    """
    Tracy's level cut round the pit goes above the pit's middle, so the pit stays whole
    in the lower half, cut face up, whatever its seed.
    """
    if not Tracy.is_description_installed():
        pytest.skip("Tracy's description is not installed")
    demo = importlib.import_module("demos.tracy_cutting_demo")
    demonstration = demo.TracyCuttingDemonstration(
        headless=True, pit_seed=pit_seed, fruit_world=None
    )
    fruit = demonstration.fruit
    (whole,) = fruit.pieces
    pose = fruit.pose_of(piece=whole)
    plane = demonstration.halving.plane_in(fruit_pose=pose)
    pit = whole.part_of(material=cutting.FruitMaterial.PIT).solid.transform(
        pose.placement()
    )
    above = pit.trim_by_plane(plane.normal.tolist(), float(plane.point @ plane.normal))
    fruit.close()
    assert plane.normal[2] > 0
    assert above.volume() < pit.volume() / 2


def test_arm_reaches_a_pose_turned_far_from_where_it_starts(knife_strokes):
    """
    Tracy's right arm, starting where it starts, brings the knife's blade edge down
    and turned a quarter from the way it can reach in one leap, low over the board.
    """
    demonstration = tracy_demonstration()
    arm = demonstration.knife_arm
    blade = knife_strokes.BladePose(
        edge=np.array([-0.02, 0.09, 0.02]),
        along_edge=np.array([0.0, 1.0, 0.0]),
        into_blade=np.array([0.0, 0.0, 1.0]),
    )
    tip_pose = demonstration.in_tracys_world(
        transformation=blade.transformation() @ arm.held.tip_in_body
    )
    kinematics = arm.kinematics
    joint_positions = kinematics.joint_positions_reaching(
        tip_pose=tip_pose, start=arm.joint_positions
    )
    demonstration.fruit.close()
    assert (
        np.linalg.norm(
            kinematics.pose_error(tip_pose=tip_pose, joint_positions=joint_positions)
        )
        <= kinematics.tolerance
    )


def test_fingers_of_a_gripper_are_where_its_knuckles_put_them(cutting):
    """
    A led arm's gripper closed to a knuckle position leads its fingers to where that
    position puts them, the arm staying where it is.
    """
    demonstration = tracy_demonstration()
    robot = demonstration.robot
    arm = demonstration.holding_arm
    end_effector = arm.kinematics.arm.end_effector
    robot.close_gripper(arm=arm, closure=0.2, simulation=demonstration.simulation)
    world = robot.world
    fingers = [body for body in arm.moved_bodies if body in robot.gripper_bodies]
    poses = robot.link_poses(arm=arm, bodies=fingers)
    demonstration.fruit.close()
    assert end_effector.knuckle_joint.position == pytest.approx(0.2)
    assert len(fingers) > 0
    for body, pose in zip(fingers, poses):
        expected = robot.placement @ world.compute_forward_kinematics_np(
            root=world.root, tip=body
        )
        np.testing.assert_allclose(pose.transformation(), expected, atol=1e-9)
        led = demonstration.simulation.led_body_pose(body_name=body.name.name)
        np.testing.assert_allclose(led.position, pose.position, atol=1e-9)


def test_tracy_stands_with_its_table_top_under_the_board(tracy_cutting_run):
    """
    The floor lies as far below the board as Tracy's table top stands above the floor.
    """
    demonstration = tracy_cutting_run.demonstration
    assert demonstration.scene.floor_height == pytest.approx(
        -demonstration.robot.robot.table.top_z
    )


def test_avocado_beside_the_board_comes_to_rest_on_tracys_table(cutting):
    """
    What leaves the board falls onto Tracy's table top, not through it to the floor.
    """
    demonstration = tracy_demonstration()
    piece = demonstration.fruit.pieces[0]
    pose = demonstration.fruit.pose_of(piece=piece)
    demonstration.simulation.put_free_body(
        body_name=piece.body_name,
        pose=cutting.BodyPose(
            position=pose.position + np.array([0.0, demonstration.board_size[1], 0.0]),
            quaternion=pose.quaternion,
            velocity=np.zeros(6),
        ),
    )
    demonstration.simulate(duration=demonstration.rest_duration)
    lowest = demonstration.fruit.pose_of(piece=piece).to_world(
        points=piece.outline.vertices
    )[:, 2]
    assert lowest.min() == pytest.approx(
        demonstration.scene.floor_height + demonstration.robot.robot.table.top_z,
        abs=0.003,
    )


def test_knife_mesh_puts_the_middle_of_its_edge_at_the_blade_site(
    tracy_cutting_run,
):
    """
    In the knife's frame, the blade site's, the mesh's cutting edge passes through the
    origin and the blade lies in the plane across which it cuts.
    """
    demonstration = tracy_cutting_run.demonstration
    studio = importlib.import_module("demos.studio")
    (blade,) = [
        shape
        for shape in demonstration.knife.shapes()
        if shape.name == studio.SceneName.BLADE
    ]
    middle = blade.surface.section(plane_origin=[0.0, 0.0, 0.0], plane_normal=[1, 0, 0])
    assert middle.vertices[:, 1].min() == pytest.approx(0.0, abs=1e-4)
    assert middle.vertices[:, 2].mean() == pytest.approx(0.0, abs=5e-4)
