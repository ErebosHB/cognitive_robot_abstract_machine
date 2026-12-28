"""
Coverage for the laboratory devices demo: where it reads the models from, the scene it
sets a device up in, and, in CI, how each published device behaves in MuJoCo.
"""

from __future__ import annotations

import contextlib
import dataclasses
import hashlib
import importlib
import io
import math
import sys
import urllib.request
from dataclasses import dataclass, field
from datetime import timedelta
from pathlib import Path, PurePosixPath
from types import ModuleType, SimpleNamespace

import mujoco
import numpy as np
import pytest
from scipy.spatial.transform import Rotation
from semantic_digital_twin.adapters.multi_sim import (
    ContactCategories,
    GeomVisibilityAndCollisionType,
    MujocoEquality,
    MujocoGeom,
    MujocoSim,
)
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.connections import (
    Connection6DoF,
    ScrewAxisConnection,
)
from semantic_digital_twin.world_description.contact import ContactParameters
from semantic_digital_twin.world_description.world_entity import (
    GravityCompensation,
    PositionServo,
)
from typing_extensions import Iterator

from ..pytest_environment import runs_in_continuous_integration

# %% the demo's package, loaded from its folder


def demo_folder() -> Path:
    """
    :return: The folder of the laboratory devices demo, whose package is imported from
        there.
    """
    return (
        Path(__file__).resolve().parents[2]
        / "coraplex"
        / "demos"
        / "coraplex_laboratory_devices_demo"
    )


def is_demo_module(name: str) -> bool:
    """
    :param name: The name of a loaded module.
    :return: Whether the module is the demo's package or one of its modules.
    """
    return name == "laboratory_devices" or name.startswith("laboratory_devices.")


@pytest.fixture(scope="module")
def laboratory_devices() -> Iterator[ModuleType]:
    """
    The demo's ``laboratory_devices`` package with all its modules, importable only from
    the demo's folder.
    """
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(demo_folder()))
        for name in [name for name in sys.modules if is_demo_module(name)]:
            patch.delitem(sys.modules, name, raising=False)
        package = importlib.import_module("laboratory_devices")
        for module in ("devices", "exceptions", "models", "scene", "inspection"):
            importlib.import_module(f"laboratory_devices.{module}")
        yield package
        for name in [name for name in sys.modules if is_demo_module(name)]:
            sys.modules.pop(name, None)


# %% the devices


def test_a_device_is_named_on_the_command_line_by_its_member(laboratory_devices):
    LaboratoryDevice = laboratory_devices.devices.LaboratoryDevice

    names = [device.command_line_name for device in LaboratoryDevice]

    assert names[:2] == ["bottle_top_dispenser", "laboratory_bottle"]
    assert [
        LaboratoryDevice.from_command_line_name(name=name) for name in names
    ] == list(LaboratoryDevice)


# %% the published models


@dataclass(kw_only=True)
class FakeServer:
    """
    Stands in for the server the models are published on: it answers each address it
    knows with its content and keeps the addresses it was asked for.
    """

    files_by_address: dict[str, bytes]
    """
    The content served at each address.
    """

    requested: list[str] = field(default_factory=list)
    """
    The addresses asked for, in order.
    """

    def urlopen(self, address: str, *, timeout: float) -> io.BytesIO:
        """
        :param address: The address asked for.
        :param timeout: How long the client waits for an answer.
        :return: The content at the address, readable as a response is.
        """
        self.requested.append(address)
        return io.BytesIO(self.files_by_address[address])


def test_a_checksum_line_names_its_file_and_digest_in_either_mode(
    laboratory_devices,
):
    PublishedFile = laboratory_devices.models.PublishedFile

    read_as_text = PublishedFile.from_checksum_line(line="ab12  objects/a b/model.urdf")
    read_as_binary = PublishedFile.from_checksum_line(
        line="ab12 *objects/a b/model.urdf"
    )

    assert read_as_text == PublishedFile(
        path=PurePosixPath("objects/a b/model.urdf"), digest="ab12"
    )
    assert read_as_binary == read_as_text


def test_the_published_digests_list_the_model_and_contents_of_every_device(
    laboratory_devices, tmp_path
):
    """
    The scene of each device reads its URDF and, for a device with a contents holder,
    its ``contents.json`` and the URDF of its loose pieces; all have to be among the
    published files.
    """
    models = laboratory_devices.models.PublishedModels(cache=tmp_path)
    published = {published_file.path for published_file in models.published_files()}

    unlisted = [
        path
        for device in laboratory_devices.devices.LaboratoryDevice
        for path in [
            models.laboratory_folder / device.model_folder / file_name
            for file_name in [device.model_file_name]
            + (["contents.json"] if device.contents_holder is not None else [])
            + (
                [device.loose_piece_file_name]
                if device.loose_piece_file_name is not None
                else []
            )
        ]
        if path not in published
    ]

    assert unlisted == []


def test_a_published_file_is_downloaded_once_into_the_folder_of_its_commit(
    laboratory_devices, tmp_path, monkeypatch
):
    content = b"<robot name='cup'/>"
    path = PurePosixPath("objects/laboratory/sample_cup/model.urdf")
    server = FakeServer(files_by_address={f"https://example.org/abc/{path}": content})
    monkeypatch.setattr(urllib.request, "urlopen", server.urlopen)
    models = laboratory_devices.models.PublishedModels(
        repository_address="https://example.org", commit="abc", cache=tmp_path
    )
    published_file = laboratory_devices.models.PublishedFile(
        path=path, digest=hashlib.sha256(content).hexdigest()
    )

    models.fetch(published_file=published_file)
    models.fetch(published_file=published_file)

    assert server.requested == [f"https://example.org/abc/{path}"]
    assert (tmp_path / "abc" / path).read_bytes() == content


def test_a_downloaded_file_unlike_the_published_one_is_refused_and_not_kept(
    laboratory_devices, tmp_path, monkeypatch
):
    path = PurePosixPath("objects/laboratory/sample_cup/model.urdf")
    server = FakeServer(files_by_address={f"https://example.org/abc/{path}": b"other"})
    monkeypatch.setattr(urllib.request, "urlopen", server.urlopen)
    models = laboratory_devices.models.PublishedModels(
        repository_address="https://example.org",
        commit="abc",
        cache=tmp_path / "cache",
    )
    published_digest = hashlib.sha256(b"published").hexdigest()

    with pytest.raises(
        laboratory_devices.exceptions.PublishedModelFileCorrupted
    ) as refusal:
        models.fetch(
            published_file=laboratory_devices.models.PublishedFile(
                path=path, digest=published_digest
            )
        )

    assert (refusal.value.path, refusal.value.expected_digest) == (
        str(path),
        published_digest,
    )
    assert refusal.value.actual_digest == hashlib.sha256(b"other").hexdigest()
    assert not (tmp_path / "cache").exists()


def test_a_device_is_read_from_the_folder_its_own_published_files_are_kept_in(
    laboratory_devices, tmp_path, monkeypatch
):
    files = {
        "objects/laboratory/sample_cup/model.urdf": b"cup",
        "objects/laboratory/sample_cup/assets/cup.glb": b"mesh",
        "objects/laboratory/bench_meter/model.urdf": b"meter",
    }
    digest_file = tmp_path / "SHA256SUMS"
    digest_file.write_text(
        "".join(
            f"{hashlib.sha256(content).hexdigest()}  {path}\n"
            for path, content in files.items()
        )
    )
    server = FakeServer(
        files_by_address={
            f"https://example.org/abc/{path}": content
            for path, content in files.items()
        }
    )
    monkeypatch.setattr(urllib.request, "urlopen", server.urlopen)
    models = laboratory_devices.models.PublishedModels(
        repository_address="https://example.org",
        commit="abc",
        digest_file=digest_file,
        cache=tmp_path / "cache",
    )

    folder = models.device_folder(
        device=laboratory_devices.devices.LaboratoryDevice.SAMPLE_CUP
    )

    assert (
        folder == tmp_path / "cache" / "abc" / "objects" / "laboratory" / "sample_cup"
    )
    assert sorted(
        path.relative_to(folder).as_posix()
        for path in folder.rglob("*")
        if path.is_file()
    ) == ["assets/cup.glb", "model.urdf"]
    assert server.requested == [
        "https://example.org/abc/objects/laboratory/sample_cup/model.urdf",
        "https://example.org/abc/objects/laboratory/sample_cup/assets/cup.glb",
    ]


# %% the scene of a device


def box_link(*, name: str, size: str) -> str:
    """
    :param name: The name of the link.
    :param size: The size of its box, in metres, as a URDF writes it.
    :return: A URDF link of 10 g whose collision is a box.
    """
    return (
        f'<link name="{name}"><inertial><mass value="0.01"/>'
        '<inertia ixx="1e-6" iyy="1e-6" izz="1e-6" ixy="0" ixz="0" iyz="0"/>'
        f'</inertial><collision><geometry><box size="{size}"/></geometry>'
        "</collision></link>"
    )


def moving_joint(
    *,
    name: str,
    kind: str,
    parent: str,
    child: str,
    origin: str,
    axis: str,
    mimicked: str | None = None,
) -> str:
    """
    :param mimicked: The joint this joint follows one to one, if any.
    :return: A URDF joint of the given kind, limited to the range from 0 to 1.
    """
    mimic = "" if mimicked is None else f'<mimic joint="{mimicked}"/>'
    return (
        f'<joint name="{name}" type="{kind}"><parent link="{parent}"/>'
        f'<child link="{child}"/><origin xyz="{origin}"/><axis xyz="{axis}"/>'
        f'<limit lower="0" upper="1" effort="1" velocity="1"/>{mimic}</joint>'
    )


def floating_joint(*, name: str, parent: str, child: str, origin: str) -> str:
    """
    :return: A URDF joint that leaves its child loose, starting at the given origin.
    """
    return (
        f'<joint name="{name}" type="floating"><parent link="{parent}"/>'
        f'<child link="{child}"/><origin xyz="{origin}"/></joint>'
    )


@pytest.fixture
def cup_scene(laboratory_devices, tmp_path):
    """
    The scene of the sample cup, read from a checkout whose cup is a stand-in: a body
    with a drawer that slides and a lid that turns, a cover coupled to the lid and a
    loose label on it, and a loose cap 0.1 m above the body's origin that carries a
    turning flap.

    Every part weighs 10 g.
    """
    folder = tmp_path / "objects" / "laboratory" / "sample_cup"
    folder.mkdir(parents=True)
    (folder / "model.urdf").write_text(
        '<?xml version="1.0"?><robot name="cup">'
        + box_link(name="cup_body", size="0.08 0.08 0.1")
        + box_link(name="cup_lid", size="0.08 0.08 0.01")
        + box_link(name="cup_lid_cover", size="0.08 0.01 0.01")
        + box_link(name="cup_drawer", size="0.06 0.06 0.02")
        + box_link(name="cup_label", size="0.03 0.02 0.001")
        + box_link(name="cup_cap", size="0.04 0.04 0.02")
        + box_link(name="cup_cap_flap", size="0.02 0.02 0.005")
        + moving_joint(
            name="cup_lid_joint",
            kind="revolute",
            parent="cup_body",
            child="cup_lid",
            origin="0 0.04 0.1",
            axis="1 0 0",
        )
        + moving_joint(
            name="cup_lid_cover_joint",
            kind="revolute",
            parent="cup_body",
            child="cup_lid_cover",
            origin="0 0.04 0.1",
            axis="1 0 0",
            mimicked="cup_lid_joint",
        )
        + moving_joint(
            name="cup_drawer_joint",
            kind="prismatic",
            parent="cup_body",
            child="cup_drawer",
            origin="0 0 0.02",
            axis="0 1 0",
        )
        + moving_joint(
            name="cup_cap_flap_joint",
            kind="revolute",
            parent="cup_cap",
            child="cup_cap_flap",
            origin="0 0.02 0.01",
            axis="1 0 0",
        )
        + floating_joint(
            name="cup_cap_joint", parent="cup_body", child="cup_cap", origin="0 0 0.1"
        )
        + floating_joint(
            name="cup_label_joint",
            parent="cup_lid",
            child="cup_label",
            origin="0 -0.04 0.006",
        )
        + "</robot>"
    )
    return laboratory_devices.scene.DeviceScene(
        device=laboratory_devices.devices.LaboratoryDevice.SAMPLE_CUP,
        models=laboratory_devices.models.CheckedOutModels(checkout=tmp_path),
    )


def test_a_loose_part_is_a_free_body_welded_to_its_seat_in_the_models_pose(
    cup_scene,
):
    world = cup_scene.build_world()

    welds = {
        equality.name: equality
        for equality in world.simulator_additional_properties
        if isinstance(equality, MujocoEquality)
    }
    weld = welds["cup_cap"]
    cap = world.get_body_by_name(name="cup_cap")

    assert sorted(welds) == ["cup_cap", "cup_label"]
    assert isinstance(cap.parent_connection, Connection6DoF)
    assert cap.parent_connection.parent is world.root
    assert (weld.name_1, weld.name_2) == ("cup_cap", "cup_body")
    assert welds["cup_label"].name_2 == "cup_lid"
    assert weld.data[:11] == pytest.approx(
        [0.0, 0.0, 0.0, 0.0, 0.0, -0.1, 1.0, 0.0, 0.0, 0.0, 1.0]
    )
    assert weld.solver_reference == [0.002, 1.0]


def test_each_joint_is_driven_by_a_servo_named_after_it_as_stiff_as_its_part_needs(
    cup_scene,
):
    """
    The lid's servo turns the lid, the cover coupled to it and the label seated on it,
    30 g in all; the flap's servo is held by the loose cap and turns it with a limited
    torque, the drawer's slides.
    """
    world = cup_scene.build_world()

    gains = {
        servo.name.name: (
            servo.gains.stiffness,
            servo.gains.damping,
            servo.gains.torque_limit,
        )
        for servo in world.actuators
        if isinstance(servo, PositionServo)
    }

    assert sorted(gains) == ["cup_cap_flap_joint", "cup_drawer_joint", "cup_lid_joint"]
    assert gains["cup_lid_joint"] == pytest.approx((12.0, 1.2, math.inf))
    assert gains["cup_drawer_joint"] == pytest.approx((2000.0, 200.0, math.inf))
    assert gains["cup_cap_flap_joint"] == pytest.approx((2.0, 0.2, 0.05))


def test_the_mechanism_is_carried_while_a_loose_part_bears_its_weight(cup_scene):
    world = cup_scene.build_world()

    carried = sorted(
        body.name.name
        for body in world.bodies
        if body.get_simulator_property_of_type(property_type=GravityCompensation)
        is not None
    )

    assert carried == ["cup_body", "cup_drawer", "cup_lid", "cup_lid_cover"]


def test_an_assembly_touches_the_floor_and_the_other_assemblies_but_never_itself(
    cup_scene,
):
    """
    The mechanism and the cap with its flap have a category each; the label, a single
    body, shares the category of single loose parts, which touch each other too.
    """
    world = cup_scene.build_world()

    categories = {
        body.name.name: [
            (geom.contact_type, geom.contact_affinity)
            for shape in body.collision.shapes
            for geom in [shape.get_simulator_property_of_type(property_type=MujocoGeom)]
        ]
        for body in world.bodies
        if body.name.name.startswith("cup")
    }

    mechanism = (ContactCategories(2), ContactCategories(1 | 4 | 8))
    cap = (ContactCategories(4), ContactCategories(1 | 2 | 8))
    label = (ContactCategories(8), ContactCategories(1 | 2 | 4 | 8))
    assert categories == {
        "cup_body": [mechanism],
        "cup_lid": [mechanism],
        "cup_lid_cover": [mechanism],
        "cup_drawer": [mechanism],
        "cup_cap": [cap],
        "cup_cap_flap": [cap],
        "cup_label": [label],
    }


@dataclass(kw_only=True)
class ClosedViewer:
    """
    Stands in for MuJoCo's viewer, closed by the time it is asked: it keeps the camera
    it was given.
    """

    cam: mujoco.MjvCamera = field(default_factory=mujoco.MjvCamera)
    """
    The viewer's camera.
    """

    def lock(self) -> contextlib.nullcontext:
        """
        :return: A context that holds nothing, as no other thread draws.
        """
        return contextlib.nullcontext()

    def is_running(self) -> bool:
        """
        :return: That the viewer is closed.
        """
        return False


def test_the_viewer_opens_nearly_level_so_the_mouse_pulls_a_part_straight_up(
    laboratory_devices, cup_scene
):
    viewer = ClosedViewer()
    viewer.cam.elevation = -45.0
    inspection = laboratory_devices.inspection.DeviceInspection(scene=cup_scene)

    inspection._simulate_while_the_viewer_is_open(
        simulation=SimpleNamespace(
            simulator=SimpleNamespace(renderer=viewer),
            synchronizer=SimpleNamespace(sync_rate_hz=math.inf),
        ),
        seated_pieces=[],
    )

    assert viewer.cam.elevation == -10.0


def test_the_viewer_copies_the_poses_back_into_the_world_ten_times_a_second(
    laboratory_devices, cup_scene
):
    synchronizer = SimpleNamespace(sync_rate_hz=math.inf)
    inspection = laboratory_devices.inspection.DeviceInspection(scene=cup_scene)

    inspection._simulate_while_the_viewer_is_open(
        simulation=SimpleNamespace(
            simulator=SimpleNamespace(renderer=ClosedViewer()),
            synchronizer=synchronizer,
        ),
        seated_pieces=[],
    )

    assert synchronizer.sync_rate_hz == 10.0


def test_a_rack_solves_its_constraints_by_conjugate_gradients_other_devices_by_newton(
    laboratory_devices, cup_scene, tip_rack_scene
):
    solvers = [
        laboratory_devices.inspection.DeviceInspection(scene=scene, headless=True)
        .simulation_of(world=scene.build_world())
        .simulator._mj_spec.option.solver
        for scene in (cup_scene, tip_rack_scene)
    ]

    assert solvers == [mujoco.mjtSolver.mjSOL_NEWTON, mujoco.mjtSolver.mjSOL_CG]


def test_the_device_slides_on_itself_more_easily_than_on_the_floor(cup_scene):
    world = cup_scene.build_world()

    frictions = {
        body.name.name: [
            (
                None
                if contact is None
                else (
                    contact.friction.sliding,
                    contact.friction.torsional,
                    contact.friction.rolling,
                )
            )
            for shape in body.collision.shapes
            for contact in [
                shape.get_simulator_property_of_type(property_type=ContactParameters)
            ]
        ]
        for body in world.bodies
        if body.collision.shapes
    }

    assert frictions.pop("floor") == [(1.0, 0.005, 0.0001)]
    assert frictions == {
        name: [(0.3, 0.0, 0.0)]
        for name in [
            "cup_body",
            "cup_lid",
            "cup_lid_cover",
            "cup_drawer",
            "cup_label",
            "cup_cap",
            "cup_cap_flap",
        ]
    }


@pytest.fixture
def autosampler_scene(laboratory_devices, tmp_path):
    """
    The scene of the gantry autosampler, read from a checkout whose autosampler is a
    stand-in: a base with the front tray 0.05 m above it, and two vials in the tray whose
    caps turn, listed in ``contents.json`` 0.06 m above the base.
    """
    folder = tmp_path / "objects" / "laboratory" / "gantry_autosampler"
    folder.mkdir(parents=True)
    (folder / "model.urdf").write_text(
        '<?xml version="1.0"?><robot name="gantry_autosampler">'
        + box_link(name="gantry_autosampler_base", size="0.3 0.3 0.02")
        + box_link(name="gantry_autosampler_tray_front", size="0.1 0.1 0.01")
        + '<joint name="gantry_autosampler_tray_front_fixed" type="fixed">'
        '<parent link="gantry_autosampler_base"/>'
        '<child link="gantry_autosampler_tray_front"/><origin xyz="0 0 0.05"/></joint>'
        + "</robot>"
    )
    (folder / "vial.urdf").write_text(
        '<?xml version="1.0"?><robot name="gantry_autosampler_vial">'
        + box_link(name="gantry_autosampler_vial_body", size="0.01 0.01 0.03")
        + box_link(name="gantry_autosampler_vial_cap", size="0.012 0.012 0.008")
        + box_link(name="gantry_autosampler_vial_cap_lift", size="0.002 0.002 0.002")
        + moving_joint(
            name="gantry_autosampler_vial_cap_lift_joint",
            kind="prismatic",
            parent="gantry_autosampler_vial_body",
            child="gantry_autosampler_vial_cap_lift",
            origin="0 0 0.03",
            axis="0 0 1",
        )
        + '<joint name="gantry_autosampler_vial_cap_joint" type="continuous">'
        '<parent link="gantry_autosampler_vial_cap_lift"/>'
        '<child link="gantry_autosampler_vial_cap"/><origin xyz="0 0 0"/>'
        '<axis xyz="0 0 1"/><limit effort="1" velocity="1"/></joint>' + "</robot>"
    )
    (folder / "contents.json").write_text(
        '{"piece_urdf": "piece.urdf", "frame": "gantry_autosampler_base",'
        ' "names": ["front_1", "front_2"],'
        ' "poses": [[0.01, 0.02, 0.06, 0, 0, 0, 1], [0.03, 0.02, 0.06, 0, 0, 0, 1]]}'
    )
    return laboratory_devices.scene.DeviceScene(
        device=laboratory_devices.devices.LaboratoryDevice.GANTRY_AUTOSAMPLER,
        models=laboratory_devices.models.CheckedOutModels(checkout=tmp_path),
    )


def test_every_contact_of_the_scene_pushes_its_surfaces_apart_within_2_ms(cup_scene):
    world = cup_scene.build_world()

    time_constants = {
        (
            contact.stiffness.time_constant,
            contact.stiffness.damping_ratio,
        )
        for body in world.bodies
        for shape in body.collision.shapes
        for contact in [
            shape.get_simulator_property_of_type(property_type=ContactParameters)
        ]
    }

    assert time_constants == {(timedelta(milliseconds=2), 1.0)}


def test_a_loose_piece_is_welded_into_its_holder_with_names_of_its_own(
    autosampler_scene,
):
    world = autosampler_scene.build_world()

    welds = {
        equality.name: equality
        for equality in world.simulator_additional_properties
        if isinstance(equality, MujocoEquality)
    }
    servos = sorted(
        servo.name.name for servo in world.actuators if isinstance(servo, PositionServo)
    )
    weld = welds["gantry_autosampler_front_2_vial_body"]

    assert sorted(welds) == [
        "gantry_autosampler_front_1_vial_body",
        "gantry_autosampler_front_2_vial_body",
    ]
    assert weld.name_2 == "gantry_autosampler_tray_front"
    assert weld.data[3:7] == pytest.approx([-0.03, -0.02, -0.01, 1.0])
    assert servos == [
        "gantry_autosampler_front_1_vial_cap_joint",
        "gantry_autosampler_front_1_vial_cap_lift_joint",
        "gantry_autosampler_front_2_vial_cap_joint",
        "gantry_autosampler_front_2_vial_cap_lift_joint",
    ]


def test_a_joint_a_loose_part_carries_slides_as_stiffly_as_the_mass_it_lifts(
    autosampler_scene,
):
    """
    The lift of a vial's cap slides the cap, 10 g, and the lift's own link, 10 g; the
    cap's turn is held by the loose vial.
    """
    world = autosampler_scene.build_world()

    gains = {
        servo.name.name: (servo.gains.stiffness, servo.gains.damping)
        for servo in world.actuators
        if isinstance(servo, PositionServo)
    }

    assert gains["gantry_autosampler_front_1_vial_cap_lift_joint"] == pytest.approx(
        (400.0, 40.0)
    )
    assert gains["gantry_autosampler_front_1_vial_cap_joint"] == pytest.approx(
        (2.0, 0.2)
    )


def test_a_joint_a_loose_part_carries_turns_with_a_limited_torque(autosampler_scene):
    """
    Turning a vial's cap by several turns at once would twist the vial in its weld and
    shove the tray; the cap's lift and the mechanism's joints stay unlimited.
    """
    world = autosampler_scene.build_world()

    limits = {
        servo.name.name: servo.gains.torque_limit
        for servo in world.actuators
        if isinstance(servo, PositionServo)
    }

    assert limits["gantry_autosampler_front_1_vial_cap_joint"] == pytest.approx(0.05)
    assert limits["gantry_autosampler_front_1_vial_cap_lift_joint"] == math.inf


def test_a_servo_counts_each_body_it_moves_with_the_least_mass_mujoco_gives_it(
    autosampler_scene,
):
    """
    MuJoCo gives every body at least the scene's least mass, so the lift of a vial's
    cap, which slides two bodies of 10 g, moves 2 × 50 g when the least mass is 50 g.
    """
    scene = dataclasses.replace(autosampler_scene, minimum_body_mass=0.05)
    world = scene.build_world()

    [servo] = [
        servo
        for servo in world.actuators
        if isinstance(servo, PositionServo)
        and servo.name.name == "gantry_autosampler_front_1_vial_cap_lift_joint"
    ]

    assert servo.gains.stiffness == pytest.approx(2000.0)


@pytest.fixture
def tip_rack_scene(laboratory_devices, tmp_path):
    """
    The scene of the pipette tip rack, read from a checkout whose rack is a stand-in: a
    body with two tips, listed in ``contents.json`` 0.02 m above it.
    """
    folder = tmp_path / "objects" / "laboratory" / "pipette_tip_rack"
    folder.mkdir(parents=True)
    (folder / "model.urdf").write_text(
        '<?xml version="1.0"?><robot name="pipette_tip_rack">'
        + box_link(name="pipette_tip_rack_body", size="0.1 0.1 0.02")
        + "</robot>"
    )
    (folder / "piece.urdf").write_text(
        '<?xml version="1.0"?><robot name="pipette_tip_rack_piece">'
        + box_link(name="pipette_tip_rack_piece", size="0.005 0.005 0.05")
        + "</robot>"
    )
    (folder / "contents.json").write_text(
        '{"piece_urdf": "piece.urdf", "frame": "pipette_tip_rack_body",'
        ' "names": ["A1", "A2"],'
        ' "poses": [[0.0, 0.0, 0.02, 0, 0, 0, 1], [0.01, 0.0, 0.02, 0, 0, 0, 1]]}'
    )
    return laboratory_devices.scene.DeviceScene(
        device=laboratory_devices.devices.LaboratoryDevice.PIPETTE_TIP_RACK,
        models=laboratory_devices.models.CheckedOutModels(checkout=tmp_path),
    )


def test_a_seated_tip_touches_nothing_until_its_weld_is_released(tip_rack_scene):
    """
    The rack is the only assembly, so a released tip takes the category of single loose
    parts and touches the floor, the rack and the other released tips.
    """
    world = tip_rack_scene.build_world()

    seated_pieces = tip_rack_scene.seated_pieces(world=world)
    tip = world.get_body_by_name(name="pipette_tip_rack_A1_piece")

    assert sorted(
        (piece.weld_name, piece.body_names, piece.category, piece.affinity)
        for piece in seated_pieces
    ) == [
        (
            "pipette_tip_rack_A1_piece",
            ["pipette_tip_rack_A1_piece"],
            ContactCategories(4),
            ContactCategories(1 | 2 | 4),
        ),
        (
            "pipette_tip_rack_A2_piece",
            ["pipette_tip_rack_A2_piece"],
            ContactCategories(4),
            ContactCategories(1 | 2 | 4),
        ),
    ]
    assert [
        (geom.contact_type, geom.contact_affinity)
        for shape in tip.collision.shapes
        for geom in [shape.get_simulator_property_of_type(property_type=MujocoGeom)]
    ] == [(ContactCategories.NONE, ContactCategories.NONE)]


def test_a_released_piece_rests_on_its_holder_on_its_collision_shapes(
    laboratory_devices,
):
    """
    A tip held 2 cm above its rack falls once released and rests on the rack with its
    collision box, at 3 cm; its visible sphere, 3.5 cm in radius, touches nothing.
    """
    visible = GeomVisibilityAndCollisionType.ONLY_VISIBLE.value
    collidable = GeomVisibilityAndCollisionType.ONLY_COLLIDABLE.value
    model = mujoco.MjModel.from_xml_string(
        "<mujoco><worldbody>"
        '<body name="rack"><geom type="box" size="0.05 0.05 0.01"/></body>'
        '<body name="tip" pos="0 0 0.05"><freejoint/>'
        '<geom type="box" size="0.005 0.005 0.02" contype="0" conaffinity="0"'
        f' group="{collidable}"/>'
        '<geom type="sphere" size="0.035" contype="0" conaffinity="0"'
        f' group="{visible}"/>'
        "</body></worldbody>"
        '<equality><weld name="tip" body1="tip" body2="rack"/></equality>'
        "</mujoco>"
    )
    data = mujoco.MjData(model)
    piece = laboratory_devices.scene.SeatedPiece(
        weld_name="tip",
        body_names=["tip"],
        category=ContactCategories(4),
        affinity=ContactCategories(1 | 4),
    )
    watch = laboratory_devices.inspection.SeatedPieceWatch(
        model=model, seated_pieces=[piece]
    )

    data.eq_active[0] = 0
    watch.give_released_pieces_their_contacts(data=data)
    for _ in range(500):
        mujoco.mj_step(model, data)

    assert data.body("tip").xpos[2] == pytest.approx(0.03, abs=1e-3)


# %% the published devices in MuJoCo


@pytest.fixture(scope="module")
def published_models(laboratory_devices):
    """
    The models published at the demo's pinned commit, downloaded into the user's cache.
    """
    return laboratory_devices.models.PublishedModels()


@dataclass(kw_only=True)
class SimulatedDevice:
    """
    A published device's scene in MuJoCo without a viewer, as a test drives it.
    """

    world: World
    """
    The world of the scene.
    """

    simulation: MujocoSim
    """
    The physics of the world, started.
    """

    def seat_error(self, *, weld: MujocoEquality) -> tuple[float, float]:
        """
        :param weld: The weld of a loose part.
        :return: How far, in metres, and by how much of a turn, in radians, the weld's
            seat is off the pose the weld holds the part in.
        """
        simulator = self.simulation.simulator
        part_position = np.array(
            simulator.get_body_position(body_name=weld.name_1).result
        )
        part_rotation = Rotation.from_quat(
            simulator.get_body_quaternion(body_name=weld.name_1).result,
            scalar_first=True,
        )
        seat_position = np.array(
            simulator.get_body_position(body_name=weld.name_2).result
        )
        seat_rotation = Rotation.from_quat(
            simulator.get_body_quaternion(body_name=weld.name_2).result,
            scalar_first=True,
        )
        held_position = part_position + part_rotation.apply(weld.data[3:6])
        held_rotation = part_rotation * Rotation.from_quat(
            weld.data[6:10], scalar_first=True
        )
        return (
            float(np.linalg.norm(seat_position - held_position)),
            float((held_rotation.inv() * seat_rotation).magnitude()),
        )

    def joint_position(self, *, servo: PositionServo) -> float:
        """
        :param servo: The servo of a joint.
        :return: The position the joint is at.
        """
        return float(
            self.simulation.simulator.get_joint_value(joint_name=servo.name.name).result
        )

    def bodies_touching(self, *, body_name: str) -> set[str]:
        """
        :param body_name: The name of a body.
        :return: The names of the bodies outside its branch that its branch touches.
        """
        return set(
            self.simulation.simulator.get_contact_bodies(
                body_name=body_name, including_children=True
            ).result
        )

    def command(self, *, servos_and_positions: dict[PositionServo, float]) -> None:
        """
        Command servos to positions through the world, as a controller does.

        :param servos_and_positions: The position each servo is to move its joint to.
        """
        for servo, position in servos_and_positions.items():
            [degree_of_freedom] = servo.dofs
            self.world.state[degree_of_freedom.id].position = position
        self.world.notify_state_change()


CARRIED_LIFT = 0.01
"""
How far a joint a loose part carries slides its part, in metres: a vial's cap lifts off
its vial inside the closed drawer of the gantry autosampler, which leaves 16 mm above
it, as it would on the real device.
"""


def commanded_target(*, world: World, servo: PositionServo) -> float:
    """
    :param world: The world of the device.
    :param servo: The servo of a joint.
    :return: :data:`CARRIED_LIFT` for a joint a loose part carries that slides its part
        farther than that, else :func:`halfway_target`.
    """
    halfway = halfway_target(servo=servo)
    joint = joint_of(world=world, servo=servo)
    sliding = np.allclose(joint.screw_axis.rotation_per_unit_position.to_np()[:3], 0.0)
    carried = any(
        isinstance(connection, Connection6DoF)
        and joint.parent
        in world.get_kinematic_structure_entities_of_branch(root=connection.child)
        for connection in world.connections
    )
    if sliding and carried and abs(halfway) > CARRIED_LIFT:
        return math.copysign(CARRIED_LIFT, halfway)
    return halfway


def joint_of(*, world: World, servo: PositionServo) -> ScrewAxisConnection:
    """
    :param servo: The servo of a joint.
    :return: The joint.
    """
    [joint] = [
        connection
        for connection in world.connections
        if isinstance(connection, ScrewAxisConnection)
        and connection.name.name == servo.name.name
    ]
    return joint


def meets_a_seated_part(
    *,
    world: World,
    device: SimulatedDevice,
    servo: PositionServo,
    welds: list[MujocoEquality],
) -> bool:
    """
    :param servo: The servo of a joint.
    :param welds: The welds of the loose parts.
    :return: Whether the part the joint moves touches a loose part held in a seat that
        neither moves with the joint nor carries it, as a pipette's ejector meets its tip.
    """
    joint = joint_of(world=world, servo=servo)
    moved = {
        entity.name.name
        for entity in world.get_kinematic_structure_entities_of_branch(root=joint.child)
    }
    met = device.bodies_touching(body_name=joint.child.name.name)
    return any(
        weld.name_1 in met
        and weld.name_2 not in moved
        and joint.parent
        not in world.get_kinematic_structure_entities_of_branch(
            root=world.get_body_by_name(name=weld.name_1)
        )
        for weld in welds
    )


def halfway_target(*, servo: PositionServo) -> float:
    """
    :param servo: The servo of a joint.
    :return: Half the way to the joint's limit farthest from zero, or half a radian for
        a joint without limits.
    """
    [degree_of_freedom] = servo.dofs
    lower, upper = (
        degree_of_freedom.limits.lower.position,
        degree_of_freedom.limits.upper.position,
    )
    if lower is None or upper is None:
        return 0.5
    return 0.5 * max(lower, upper, key=abs)


@pytest.mark.skipif(
    not runs_in_continuous_integration(), reason="MuJoCo tests only run in CI"
)
@pytest.mark.parametrize(
    "device_name",
    [
        "bottle_top_dispenser",
        "laboratory_bottle",
        "adjustable_pipette",
        "pipette_tip_rack",
        "refill_tip_rack",
        "twist_button_pipette",
        "sample_cup",
        "disposable_syringe",
        "syringe_filter",
        "autosampler_syringe",
        "bench_meter",
        "gantry_autosampler",
        "gantry_autosampler_with_syringe",
    ],
)
def test_a_published_device_holds_its_loose_parts_while_its_joints_move(
    laboratory_devices, published_models, device_name
):
    """
    Every loose part rests in its seat, and each joint reaches the position it is
    commanded to while the loose parts stay seated: halfway to its limit, or, if a
    loose part carries it and it slides, :data:`CARRIED_LIFT`. A joint whose part meets
    a seated part on the way stops there, as a pipette's ejector stops at its tip.
    """
    inspection = laboratory_devices.inspection.DeviceInspection(
        scene=laboratory_devices.scene.DeviceScene(
            device=laboratory_devices.devices.LaboratoryDevice.from_command_line_name(
                name=device_name
            ),
            models=published_models,
        ),
        headless=True,
    )
    world = inspection.scene.build_world()
    welds = [
        equality
        for equality in world.simulator_additional_properties
        if isinstance(equality, MujocoEquality)
    ]
    targets = {
        servo: commanded_target(world=world, servo=servo)
        for servo in world.actuators
        if isinstance(servo, PositionServo)
    }
    device = SimulatedDevice(
        world=world, simulation=inspection.simulation_of(world=world)
    )
    device.simulation.start_stepped_simulation()
    device.simulation.synchronizer.sync_rate_hz = inspection.world_sync_rate_hz
    try:
        device.simulation.step_simulation(duration=timedelta(seconds=0.5))
        seat_errors = {
            (weld.name, "resting"): device.seat_error(weld=weld) for weld in welds
        }
        device.command(servos_and_positions=targets)
        device.simulation.step_simulation(duration=timedelta(seconds=1.5))
        seat_errors |= {
            (weld.name, "moved"): device.seat_error(weld=weld) for weld in welds
        }
        missed = {
            servo.name.name: (device.joint_position(servo=servo), target)
            for servo, target in targets.items()
            if abs(device.joint_position(servo=servo) - target)
            > 0.01 * abs(target) + 0.002
            and not meets_a_seated_part(
                world=world, device=device, servo=servo, welds=welds
            )
        }
    finally:
        device.simulation.stop_simulation()

    assert {
        moment: error
        for moment, error in seat_errors.items()
        if error[0] > 0.001 or error[1] > 0.01
    } == {}
    assert missed == {}


@pytest.mark.skipif(
    not runs_in_continuous_integration(), reason="MuJoCo tests only run in CI"
)
@pytest.mark.parametrize("device_name", ["pipette_tip_rack", "refill_tip_rack"])
def test_a_released_tip_dropped_into_its_hole_comes_to_rest_in_its_seat(
    laboratory_devices, published_models, device_name
):
    """
    With the lid open, tip A1, released and let fall 2 cm into its hole, rests on the
    ledge its collar sits on, where its weld held it.
    """
    inspection = laboratory_devices.inspection.DeviceInspection(
        scene=laboratory_devices.scene.DeviceScene(
            device=laboratory_devices.devices.LaboratoryDevice.from_command_line_name(
                name=device_name
            ),
            models=published_models,
        ),
        headless=True,
    )
    world = inspection.scene.build_world()
    tip = f"{device_name}_A1_piece"
    [weld] = [
        equality
        for equality in world.simulator_additional_properties
        if isinstance(equality, MujocoEquality) and equality.name == tip
    ]
    [lid] = [
        servo
        for servo in world.actuators
        if isinstance(servo, PositionServo)
        and servo.name.name == f"{device_name}_lid_joint"
    ]
    device = SimulatedDevice(
        world=world, simulation=inspection.simulation_of(world=world)
    )
    device.simulation.start_stepped_simulation()
    device.simulation.synchronizer.sync_rate_hz = inspection.world_sync_rate_hz
    simulator = device.simulation.simulator
    try:
        device.command(servos_and_positions={lid: lid.dofs[0].limits.upper.position})
        device.simulation.step_simulation(duration=timedelta(seconds=1.5))
        watch = laboratory_devices.inspection.SeatedPieceWatch(
            model=simulator._mj_model,
            seated_pieces=inspection.scene.seated_pieces(world=world),
        )
        simulator._mj_data.eq_active[
            mujoco.mj_name2id(simulator._mj_model, mujoco.mjtObj.mjOBJ_EQUALITY, tip)
        ] = 0
        watch.give_released_pieces_their_contacts(data=simulator._mj_data)
        seat = np.array(simulator.get_body_position(body_name=tip).result)
        simulator.set_body_position(body_name=tip, position=seat + [0.0, 0.0, 0.02])
        device.simulation.step_simulation(duration=timedelta(seconds=1.0))
        distance, _ = device.seat_error(weld=weld)
    finally:
        device.simulation.stop_simulation()

    assert distance < 0.0005
