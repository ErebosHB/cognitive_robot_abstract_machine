"""
Tests that the avocado package loads, holds still, comes apart and takes on ripeness as
its README says.

They need mujoco, numpy and pytest only, and run in the package's folder; the MJX and
MuJoCo Warp tests run where those are installed.
"""

from __future__ import annotations

import json
from collections.abc import Iterator

import mujoco
import numpy as np
import pytest

avocado_physics = pytest.importorskip(
    "avocado_physics", reason="the tests run in a package the generator wrote"
)
randomize = pytest.importorskip(
    "randomize", reason="the tests run in a package the generator wrote"
)

# %% helpers


@pytest.fixture
def mujoco_warnings() -> Iterator[list[str]]:
    """
    :return: The warnings MuJoCo gives while the test runs.
    """
    collected = []
    mujoco.set_mju_user_warning(collected.append)
    yield collected
    mujoco.set_mju_user_warning(None)


@pytest.fixture
def table() -> randomize.RipenessTable:
    """
    :return: The package's ripeness table.
    """
    return randomize.ripeness_table()


@pytest.fixture
def planes() -> randomize.SplitPlanes:
    """
    :return: The planes the pre-split avocado comes apart along.
    """
    return randomize.split_planes()


def loaded(*, path: str) -> mujoco.MjModel:
    """
    :param path: A model of the package, relative to its folder.
    :return: The model, compiled.
    """
    return mujoco.MjModel.from_xml_path(str(randomize.package_folder() / path))


def at_rest(*, model: mujoco.MjModel) -> mujoco.MjData:
    """
    :param model: A scene of the package.
    :return: Its state at the keyframe that lets the avocado go lying on its side.
    """
    data = mujoco.MjData(model)
    mujoco.mj_resetDataKeyframe(model, data, model.key("resting").id)
    mujoco.mj_forward(model, data)
    return data


def simulate(*, model: mujoco.MjModel, data: mujoco.MjData, duration: float) -> None:
    """
    :param model: A model.
    :param data: Its state, which moves on.
    :param duration: How long to simulate, in seconds.
    """
    end = data.time + duration
    while data.time < end:
        mujoco.mj_step(model, data)


def variant_count() -> int:
    """
    :return: The number of the package's pit variants.
    """
    return len(
        list((randomize.package_folder() / randomize.PackagePath.VARIANTS).iterdir())
    )


def stage_models() -> list[str]:
    """
    :return: The model of each stage of ripeness, relative to the package's folder.
    """
    return [
        f"{randomize.PackagePath.STAGES}/{stage}.xml"
        for stage in randomize.ripeness_table().ripeness.stages
    ]


# %% loading


@pytest.mark.parametrize(
    "path",
    [
        randomize.PackagePath.WHOLE_MODEL,
        randomize.PackagePath.WHOLE_SCENE,
        randomize.PackagePath.SEGMENTED_MODEL,
        randomize.PackagePath.SEGMENTED_SCENE,
        *stage_models(),
    ],
)
def test_model_loads_without_warnings(path: str, mujoco_warnings: list[str]) -> None:
    """
    Every model compiles and takes a step without a warning from MuJoCo.
    """
    model = loaded(path=path)
    mujoco.mj_step(model, mujoco.MjData(model))
    assert mujoco_warnings == []


def test_ripeness_table_follows_its_schema() -> None:
    """
    The ripeness table is valid against its schema.
    """
    jsonschema = pytest.importorskip("jsonschema")
    folder = randomize.package_folder()
    jsonschema.validate(
        json.loads((folder / randomize.PackagePath.RIPENESS_TABLE).read_text()),
        json.loads((folder / randomize.PackagePath.SCHEMA).read_text()),
    )


# %% the whole avocado


def test_whole_avocado_rests_on_the_floor(mujoco_warnings: list[str]) -> None:
    """
    The whole avocado let go on its side settles on the floor within 5 s, stable.
    """
    model = loaded(path=randomize.PackagePath.WHOLE_SCENE)
    data = at_rest(model=model)
    body = randomize.ModelName.BODY
    start = data.body(body).xpos.copy()
    simulate(model=model, data=data, duration=5.0)
    assert mujoco_warnings == []
    assert np.linalg.norm(data.body(body).xpos - start) < 0.01
    assert np.abs(data.qvel).max() < 0.05


@pytest.mark.parametrize("stage", list(randomize.ripeness_table().ripeness.stages))
def test_each_stage_rests_on_the_floor(stage: str, mujoco_warnings: list[str]) -> None:
    """
    The whole avocado at the middle of each stage of ripeness settles on a floor.
    """
    spec = randomize.whole_avocado_spec(stage=stage)
    spec.worldbody.add_geom(type=mujoco.mjtGeom.mjGEOM_PLANE, size=[1.0, 1.0, 0.05])
    model = spec.compile()
    data = mujoco.MjData(model)
    data.qpos[:] = loaded(path=randomize.PackagePath.WHOLE_SCENE).key("resting").qpos
    simulate(model=model, data=data, duration=5.0)
    assert mujoco_warnings == []
    assert np.abs(data.qvel).max() < 0.05


def test_variants_share_one_topology() -> None:
    """
    Every pit variant compiles to the same bodies, geoms, meshes and sites.
    """
    models = [
        randomize.whole_avocado_spec(variant=variant).compile()
        for variant in range(variant_count())
    ]
    names = {
        tuple(model.geom(geom_id).name for geom_id in range(model.ngeom))
        for model in models
    }
    assert len(names) == 1
    assert len({(model.nbody, model.nmesh, model.nsite) for model in models}) == 1


@pytest.mark.parametrize("variant", range(variant_count()))
def test_variant_weighs_as_an_avocado(variant: int) -> None:
    """
    Every pit variant weighs about as much as a Hass avocado, its parts add up to the
    whole, its centre of mass lies on the way to the stem, and its inertia is physical.
    """
    inertial = randomize.variant_inertial(variant=variant)
    model = loaded(path=randomize.PackagePath.WHOLE_MODEL)
    stem = model.site(randomize.ModelName.STEM_SITE).pos[2]
    moments = np.linalg.eigvalsh(np.asarray(inertial.total.inertia))
    assert 0.2 < inertial.total.mass < 0.33
    assert sum(part.mass for part in inertial.parts.values()) == pytest.approx(
        inertial.total.mass
    )
    assert 0.0 < inertial.total.centre[2] < stem
    assert moments.min() > 0.0
    assert moments[0] + moments[1] >= moments[2]


def test_compiled_variant_weighs_as_its_inertial_file() -> None:
    """
    A variant's compiled model has the mass and centre of mass of its inertial file.
    """
    variant = variant_count() - 1
    model = randomize.whole_avocado_spec(variant=variant).compile()
    total = randomize.variant_inertial(variant=variant).total
    body = model.body(randomize.ModelName.BODY)
    assert body.mass[0] == pytest.approx(total.mass)
    assert body.ipos == pytest.approx(total.centre)


# %% ripeness


def test_contacts_give_as_the_force_law_says(table: randomize.RipenessTable) -> None:
    """
    Setting a firmness gives the convex shapes of skin and flesh the ``solref`` and
    ``solimp`` of :func:`avocado_physics.contact_solref` and ``contact_solimp``.
    """
    model = loaded(path=randomize.PackagePath.WHOLE_MODEL)
    firmness = 15.0
    randomize.apply_ripeness(model, firmness=firmness)
    constants = {name: constant.value for name, constant in table.constants.items()}
    collision = model.geom(
        f"{randomize.collision_geom_prefix(body_name=randomize.ModelName.BODY)}0"
    )
    assert collision.solref == pytest.approx(
        avocado_physics.contact_solref(
            mass=model.body(randomize.ModelName.BODY).mass[0],
            firmness=firmness,
            press_depth=constants[randomize.TableConstant.PRESS_DEPTH],
            impedance=constants[randomize.TableConstant.CONTACT_IMPEDANCE],
            timestep=model.opt.timestep,
            fastest_contact_steps=int(
                constants[randomize.TableConstant.FASTEST_CONTACT_STEPS]
            ),
        )
    )
    assert collision.solimp == pytest.approx(
        avocado_physics.contact_solimp(
            press_depth=constants[randomize.TableConstant.PRESS_DEPTH],
            impedance=constants[randomize.TableConstant.CONTACT_IMPEDANCE],
            crushed_impedance=constants[randomize.TableConstant.CRUSHED_IMPEDANCE],
        )
    )


def test_pit_stays_as_stiff_as_it_was() -> None:
    """
    Ripeness leaves the pit's convex shape as stiff as it was.
    """
    model = loaded(path=randomize.PackagePath.WHOLE_MODEL)
    pit = model.geom(randomize.ModelName.PIT_COLLISION)
    solref = pit.solref.copy()
    randomize.apply_ripeness(model, firmness=8.0)
    assert pit.solref == pytest.approx(solref)


def test_skin_shows_the_stage_of_ripeness(table: randomize.RipenessTable) -> None:
    """
    The skin's material shows the painting of the stage of ripeness the firmness lies
    in.
    """
    model = loaded(path=randomize.PackagePath.WHOLE_MODEL)
    skin = model.material(randomize.ModelName.SKIN).id
    for stage, firmness in table.ripeness.stage_middle_firmness.items():
        randomize.apply_ripeness(model, firmness=firmness)
        assert (
            model.mat_texid[skin, mujoco.mjtTextureRole.mjTEXROLE_RGB]
            == model.texture(randomize.skin_texture(stage=stage)).id
        )


@pytest.mark.parametrize("path", [randomize.PackagePath.WHOLE_MODEL, *stage_models()])
def test_model_gives_as_at_the_middle_of_its_stage(
    path: str, table: randomize.RipenessTable
) -> None:
    """
    Each model's contacts give as :func:`randomize.fruit_ripeness` makes them at the
    middle of the stage its skin shows.
    """
    model = loaded(path=path)
    texture = model.mat_texid[
        model.material(randomize.ModelName.SKIN).id,
        mujoco.mjtTextureRole.mjTEXROLE_RGB,
    ]
    [stage] = [
        stage
        for stage in table.ripeness.stages
        if model.texture(randomize.skin_texture(stage=stage)).id == texture
    ]
    ripeness = randomize.fruit_ripeness(
        model, firmness=table.ripeness.stage_middle_firmness[stage]
    )
    for name, solref in ripeness.geom_solref.items():
        assert model.geom(name).solref == pytest.approx(solref, rel=1e-6)


def test_variant_sets_the_whole_avocados_inertia() -> None:
    """
    Setting a variant gives the whole avocado that variant's mass, centre of mass and
    inertia.
    """
    model = loaded(path=randomize.PackagePath.WHOLE_MODEL)
    variant = variant_count() - 1
    randomize.apply_ripeness(model, firmness=50.0, variant=variant)
    total = randomize.variant_inertial(variant=variant).total
    body = model.body(randomize.ModelName.BODY)
    axes = np.zeros(9)
    mujoco.mju_quat2Mat(axes, body.iquat)
    axes = axes.reshape(3, 3)
    assert body.mass[0] == pytest.approx(total.mass)
    assert model.site(randomize.ModelName.CENTRE_SITE).pos == pytest.approx(
        total.centre
    )
    assert axes @ np.diag(body.inertia) @ axes.T == pytest.approx(
        np.asarray(total.inertia), abs=1e-12
    )


def test_batch_matches_one_simulation_at_a_time() -> None:
    """
    Each simulation of a batch gets the fields one model gets for its firmness and
    variant.
    """
    firmness = [8.0, 20.0, 89.0]
    variants = [0, variant_count() - 1, 0]
    batch = randomize.batch_ripeness(
        loaded(path=randomize.PackagePath.WHOLE_MODEL),
        firmness=firmness,
        variants=variants,
    )
    for simulation, (fruit_firmness, variant) in enumerate(zip(firmness, variants)):
        model = loaded(path=randomize.PackagePath.WHOLE_MODEL)
        randomize.apply_ripeness(model, firmness=fruit_firmness, variant=variant)
        assert batch.fields.geom_solref[simulation] == pytest.approx(model.geom_solref)
        assert batch.fields.body_mass[simulation] == pytest.approx(model.body_mass)
        assert batch.fields.mat_texid[simulation].tolist() == model.mat_texid.tolist()


def test_one_seed_draws_one_fruit() -> None:
    """
    The same seed draws the same properties.
    """
    model = loaded(path=randomize.PackagePath.WHOLE_MODEL)
    first, second = (
        randomize.fruit_ripeness(model, firmness=30.0, rng=np.random.default_rng(7))
        for _ in range(2)
    )
    assert first.properties == second.properties


def test_sampled_firmness_lies_between_overripe_and_hard(
    table: randomize.RipenessTable,
) -> None:
    """
    Firmness is drawn log-uniformly between an overripe and a hard avocado's.
    """
    firmness = randomize.sample_firmness(rng=np.random.default_rng(0), size=10000)
    logarithms = np.log([table.firmness.overripe, table.firmness.hard])
    assert firmness.min() >= table.firmness.overripe
    assert firmness.max() <= table.firmness.hard
    assert np.log(firmness).mean() == pytest.approx(logarithms.mean(), abs=0.05)


# %% the pre-split avocado


def test_pieces_weigh_as_much_as_the_whole() -> None:
    """
    The pre-split avocado's pieces weigh as much as the whole avocado, within 0.5 %.
    """
    pieces = loaded(path=randomize.PackagePath.SEGMENTED_MODEL).body_mass.sum()
    whole = loaded(path=randomize.PackagePath.WHOLE_MODEL).body_mass.sum()
    assert pieces == pytest.approx(whole, rel=0.005)


def test_planes_name_welds_of_the_model(planes: randomize.SplitPlanes) -> None:
    """
    Every weld the planes name joins the two bodies they say it joins.
    """
    model = loaded(path=randomize.PackagePath.SEGMENTED_MODEL)
    for weld in [
        *(weld for plane in planes.planes for weld in plane.welds),
        *planes.pit_adhesions,
    ]:
        equality = model.equality(weld.name)
        assert [
            model.body(equality.obj1id[0]).name,
            model.body(equality.obj2id[0]).name,
        ] == weld.bodies


def test_edge_lengths_add_up_to_each_section(planes: randomize.SplitPlanes) -> None:
    """
    The edge lengths of each section, summed over the depths of the cut, give its area.
    """
    for plane in planes.planes:
        for section in plane.sections.values():
            assert sum(section.edge_length) * planes.depth_step == pytest.approx(
                section.area, rel=0.05
            )


def test_welded_avocado_rests_in_one_piece(mujoco_warnings: list[str]) -> None:
    """
    The pre-split avocado let go on its side settles within 5 s with its pieces held
    together.
    """
    model = loaded(path=randomize.PackagePath.SEGMENTED_SCENE)
    data = at_rest(model=model)
    start = data.xpos[1:] - data.xpos[1]
    simulate(model=model, data=data, duration=5.0)
    assert mujoco_warnings == []
    assert np.abs((data.xpos[1:] - data.xpos[1]) - start).max() < 0.001


def test_released_halves_come_apart(
    planes: randomize.SplitPlanes, mujoco_warnings: list[str]
) -> None:
    """
    Once the halving plane and the upper half's pit adhesion are released, the upper
    half lifts off while the lower half and the pit stay put.
    """
    model = loaded(path=randomize.PackagePath.SEGMENTED_SCENE)
    data = at_rest(model=model)
    simulate(model=model, data=data, duration=0.5)
    halves = {
        side: [
            model.body(body_id).name
            for body_id in range(model.nbody)
            if model.body(body_id).name.startswith(
                f"{randomize.ModelName.BODY}_{side}_"
            )
        ]
        for side in randomize.Side
    }
    [upper, lower] = sorted(
        halves,
        key=lambda side: -np.mean([data.body(name).xipos[2] for name in halves[side]]),
    )
    planes.planes[0].release(model=model, data=data)
    for weld in planes.pit_adhesions:
        if weld.bodies[1] in halves[upper]:
            data.eq_active[model.equality(weld.name).id] = 0
    lower_start = {name: data.body(name).xpos.copy() for name in halves[lower]}
    upper_start = {name: data.body(name).xpos.copy() for name in halves[upper]}
    for name in halves[upper]:
        data.body(name).xfrc_applied[2] = 1.5 * 9.81 * model.body(name).mass[0]
    simulate(model=model, data=data, duration=0.3)
    assert mujoco_warnings == []
    for name, start in upper_start.items():
        assert data.body(name).xpos[2] - start[2] > 0.01
    for name, start in lower_start.items():
        assert np.linalg.norm(data.body(name).xpos - start) < 0.002


# %% the force laws


def test_force_laws_take_arrays() -> None:
    """
    The force laws work out a value for each element of the arrays they are given.
    """
    count = 4
    speeds = np.linspace(0.0, 0.1, count)
    assert avocado_physics.cutting_force(
        edge_in_skin=np.full(count, 0.002),
        edge_in_flesh=np.full(count, 0.03),
        push_speed=speeds,
        draw_speed=speeds,
        skin_cutting_resistance=1500.0,
        flesh_cutting_resistance=np.full(count, 300.0),
    ).shape == (count,)
    assert avocado_physics.contact_solref(
        mass=np.full(count, 0.25), firmness=np.geomspace(7.0, 200.0, count)
    ).shape == (count, 2)
    assert avocado_physics.bruise_pressure(
        force=speeds * 100, radius=0.03, elastic_modulus=np.full(count, 1e6)
    ).shape == (count,)


# %% batched simulators


def test_whole_avocado_loads_into_mjx() -> None:
    """
    MJX takes the whole avocado.
    """
    mjx = pytest.importorskip("mujoco.mjx")
    mjx.put_model(loaded(path=randomize.PackagePath.WHOLE_MODEL))


@pytest.mark.parametrize(
    "path",
    [randomize.PackagePath.WHOLE_MODEL, randomize.PackagePath.SEGMENTED_MODEL],
)
def test_model_loads_into_mujoco_warp(path: str) -> None:
    """
    MuJoCo Warp takes the whole and the pre-split avocado.
    """
    mujoco_warp = pytest.importorskip("mujoco_warp")
    mujoco_warp.put_model(loaded(path=path))
