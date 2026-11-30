"""
Coverage for handing the solid avocado over to reinforcement learning: the force laws as
pure functions match the demos' own, and the package the generator writes loads and
behaves as described.
"""

from __future__ import annotations

import importlib
import importlib.util
import os
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import mujoco
import numpy as np
import pytest
from typing_extensions import Iterator

from .test_avocado_cutting import (
    SpoonWay,
    cutting,
    firm_as,
    floating_fruit,
    mujoco_simulation,
    knife,
    pole,
    resistance,
    ripe_fruit,
    ripe_held_fruit,
    slanted_plane,
    spoon,
    texture,
)

# %% the force laws as pure functions


@pytest.fixture
def avocado_physics(cutting: ModuleType) -> ModuleType:
    """
    The ``avocado_physics`` module of the avocado demos, imported while :func:`cutting`
    makes their folder importable.
    """
    return importlib.import_module("avocado_physics")


def test_property_laws_follow_firmness_as_the_texture_does(texture, avocado_physics):
    """
    Softening, ripeness, firmness and each property's value follow firmness as the
    texture over ripening does, beyond its range too.
    """
    defaults = texture.AvocadoTexture()
    laws = [
        value
        for value in vars(defaults).values()
        if isinstance(value, texture.TextureProperty)
    ]
    for firmness in np.geomspace(
        1.5 * defaults.hard_firmness, defaults.overripe_firmness / 1.5, 11
    ):
        softening = avocado_physics.softening(
            firmness=firmness,
            hard_firmness=defaults.hard_firmness,
            overripe_firmness=defaults.overripe_firmness,
        )
        assert softening == pytest.approx(defaults.softening(firmness=firmness))
        ripeness = avocado_physics.ripeness(
            firmness=firmness, boundary_firmness=defaults.boundary_firmness
        )
        assert ripeness == pytest.approx(
            defaults.ripeness(firmness=firmness).value.lower, rel=1e-6
        )
        assert avocado_physics.firmness(
            ripeness=ripeness, boundary_firmness=defaults.boundary_firmness
        ) == pytest.approx(defaults.firmness(ripeness=float(ripeness)))
        for law in laws:
            assert avocado_physics.property_value(
                when_hard=law.when_hard,
                when_overripe=law.when_overripe,
                softening=softening,
            ) == pytest.approx(law.value_at(softening=float(softening)))


def test_one_fruit_draws_its_properties_as_the_texture_does(texture, avocado_physics):
    """
    A fruit of random ripeness has the firmness :func:`sample_firmness` draws from its
    seed's stream, and each property the law's value varied by :func:`vary` with draws
    from the seed's other stream, in the order the texture draws them.
    """
    defaults = texture.AvocadoTexture()
    fruit = texture.FruitTexture.random(texture=defaults, seed=11)
    assert fruit.firmness == pytest.approx(
        avocado_physics.sample_firmness(
            rng=texture.DrawnQuantity.FIRMNESS.generator(seed=11),
            hard_firmness=defaults.hard_firmness,
            overripe_firmness=defaults.overripe_firmness,
        )
    )
    rng = texture.DrawnQuantity.VARIATION.generator(seed=11)
    softening = defaults.softening(firmness=fruit.firmness)
    for name in (
        "elastic_modulus",
        "bruising_pressure",
        "flesh_cutting_resistance",
        "skin_cutting_resistance",
        "scooping_resistance",
        "peel_strength",
        "release_torque",
    ):
        law = getattr(defaults, name)
        assert getattr(fruit, name) == pytest.approx(
            avocado_physics.vary(
                value=law.value_at(softening=softening),
                relative_spread=law.relative_spread,
                rng=rng,
            )
        )


def test_contacts_give_as_the_fruit_sets_them(cutting, texture, knife, avocado_physics):
    """
    The fruit's convex shapes collide with the ``solref`` of :func:`contact_solref` for
    the whole fruit's mass and firmness, and the ``solimp`` of :func:`contact_solimp`.
    """
    fruit_texture = texture.FruitTexture(
        texture=texture.AvocadoTexture(), firmness=15.0, seed=3
    )
    fruit = floating_fruit(cutting, knife, [], fruit_texture=fruit_texture)
    simulation = fruit.simulation
    model = simulation.model
    solref = avocado_physics.contact_solref(
        mass=fruit.pieces[0].mass_distribution().mass,
        firmness=fruit_texture.firmness,
        press_depth=fruit_texture.texture.press_depth,
        impedance=simulation.contact_impedance,
        timestep=simulation.time_step,
        fastest_contact_steps=simulation.fastest_contact_steps,
    )
    solimp = avocado_physics.contact_solimp(
        press_depth=fruit_texture.texture.press_depth,
        impedance=simulation.contact_impedance,
        crushed_impedance=simulation.crushed_impedance,
    )
    collision = [
        geom_id
        for geom_id in range(model.ngeom)
        if model.geom(geom_id).name.startswith(f"{fruit.body_name}_collision")
    ]
    assert collision
    for geom_id in collision:
        assert model.geom_solref[geom_id] == pytest.approx(solref)
        assert model.geom_solimp[geom_id] == pytest.approx(solimp)


def test_bruise_pressure_is_the_fruits_contact_pressure(texture, avocado_physics):
    """
    A press has the contact pressure of :func:`bruise_pressure`, and bruises the flesh
    as :func:`is_bruise` says, for the fruit's elastic modulus and yield stress.
    """
    fruit = texture.FruitTexture(texture=texture.AvocadoTexture(), firmness=9.0, seed=2)
    for force in (0.5, 5.0, 40.0):
        pressure = avocado_physics.bruise_pressure(
            force=force,
            radius=0.03,
            elastic_modulus=fruit.elastic_modulus,
            poisson_ratio=fruit.texture.poisson_ratio,
        )
        assert fruit.contact_pressure(force=force, radius=0.03) == pytest.approx(
            pressure
        )
        assert avocado_physics.is_bruise(
            pressure=pressure, bruising_pressure=fruit.bruising_pressure
        ) == (pressure > fruit.bruising_pressure)


def test_bruise_pressure_is_zero_without_force(avocado_physics):
    """
    A contact that presses with no force has no pressure, not an undefined one.
    """
    assert (
        avocado_physics.bruise_pressure(force=0.0, radius=0.03, elastic_modulus=1e6)
        == 0.0
    )


def test_cutting_force_is_what_the_knife_meets(
    cutting, resistance, texture, knife, pole, avocado_physics
):
    """
    A knife pushed and drawn through a held fruit meets the :func:`cutting_force` of the
    edge it has in the skin and the flesh at that speed.
    """
    fruit = firm_as(texture, floating_fruit(cutting, knife, [pole]), 30.0)
    blade = cutting.KnifeBlade(site_name=knife.site_name, edge_length=knife.edge_length)
    pushing = resistance.CuttingResistance(
        fruit=fruit, tool_body="knife", blade=blade, pushes_pieces=False
    )
    model, data = fruit.simulation.model, fruit.simulation.data
    mocap_id = model.body_mocapid[
        mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "knife")
    ]
    data.mocap_pos[mocap_id] = [0.0, 0.0, 0.09]
    data.mocap_quat[mocap_id] = [1.0, 0.0, 0.0, 0.0]
    mujoco.mj_forward(model, data)
    velocity = np.array([0.01, -0.05, 0.0])
    piece = fruit.pieces[0]
    [push] = pushing.push_back(
        velocities={"knife": velocity, piece.body_name: np.zeros(3)}
    )
    frame = fruit.simulation.site_frame(site_name=blade.site_name)
    along_edge, cutting_direction = frame.axes[:, 0], -frame.axes[:, 1]
    offsets = np.arange(
        -blade.edge_length / 2, blade.edge_length / 2, pushing.edge_spacing
    )
    inside = fruit.materials_along(
        piece=piece,
        plane=blade.plane(simulation=fruit.simulation),
        points=frame.position + offsets[:, None] * along_edge,
    )
    assert np.linalg.norm(push.force) == pytest.approx(
        avocado_physics.cutting_force(
            edge_in_skin=np.count_nonzero(inside[cutting.FruitMaterial.SKIN])
            * pushing.edge_spacing,
            edge_in_flesh=np.count_nonzero(inside[cutting.FruitMaterial.FLESH])
            * pushing.edge_spacing,
            push_speed=velocity @ cutting_direction,
            draw_speed=velocity @ along_edge,
            skin_cutting_resistance=fruit.texture.skin_cutting_resistance,
            flesh_cutting_resistance=fruit.texture.flesh_cutting_resistance,
            slicing_relief=fruit.texture.texture.slicing_relief,
            resting_speed=pushing.resting_speed,
        )
    )


def test_scooping_force_is_what_the_spoon_meets(
    cutting, resistance, texture, knife, spoon, avocado_physics
):
    """
    A spoon led through the flesh meets the :func:`scooping_force` of its bowl's face
    along its way and the share of flesh in the room it pushes into.
    """
    fruit = firm_as(texture, floating_fruit(cutting, knife, [], spoon), 30.0)
    bowl = cutting.SpoonBowl(
        body_name=spoon.body_name, half_size=spoon.bowl_size, reach=spoon.reach
    )
    scooping = resistance.ScoopingResistance(
        fruit=fruit, tool_body=spoon.body_name, bowl=bowl, pushes_pieces=False
    )
    model, data = fruit.simulation.model, fruit.simulation.data
    way = SpoonWay()
    mocap_id = model.body_mocapid[
        mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, spoon.body_name)
    ]
    data.mocap_pos[mocap_id] = [0.0, way.side, way.height]
    data.mocap_quat[mocap_id] = [1.0, 0.0, 0.0, 0.0]
    mujoco.mj_forward(model, data)
    velocity = np.array([0.03, 0.0, 0.0])
    piece = fruit.pieces[0]
    [push] = scooping.push_back(
        velocities={spoon.body_name: velocity, piece.body_name: np.zeros(3)}
    )
    bowl_pose = fruit.simulation.body_pose(body_name=bowl.body_name)
    speed = float(np.linalg.norm(velocity))
    across = bowl_pose.rotation().T @ (velocity / speed)
    solid = bowl.solid()
    flesh_share = fruit.filling(
        piece=piece,
        bowl=(solid.translate((scooping.lead * across).tolist()) - solid).transform(
            bowl_pose.placement_in(frame=fruit.pose_of(piece=piece))
        ),
        materials=frozenset({cutting.FruitMaterial.FLESH}),
    )
    assert np.linalg.norm(push.force) == pytest.approx(
        avocado_physics.scooping_force(
            bowl_face=avocado_physics.bowl_face_area(
                semi_axes=bowl.half_size, direction=across
            ),
            flesh_share=flesh_share,
            speed=speed,
            scooping_resistance=fruit.texture.scooping_resistance,
            resting_speed=scooping.resting_speed,
        )
    )


def test_pit_sticks_as_strongly_as_pit_adhesion_limits(
    cutting, ripe_fruit, slanted_plane, avocado_physics
):
    """
    The halves cut round the pit stick together with the force and torque of
    :func:`pit_adhesion_limits` for the fruit's release torque and the pit's radius.
    """
    ripe_fruit.cut(plane=slanted_plane)
    [adhesion] = ripe_fruit.adhesions
    pit = ripe_fruit.piece_with(material=cutting.FruitMaterial.PIT).part_of(
        material=cutting.FruitMaterial.PIT
    )
    lowest, highest = cutting.FruitPart.triangle_mesh_of(solid=pit.solid).bounds
    limits = avocado_physics.pit_adhesion_limits(
        release_torque=ripe_fruit.texture.release_torque,
        pit_radius=float(np.min(highest - lowest)) / 2,
    )
    assert (adhesion.break_force, adhesion.break_torque) == pytest.approx(
        (limits.force, limits.torque)
    )


def test_scored_skin_sticks_as_strongly_as_peel_adhesion_limits(
    cutting, ripe_held_fruit, avocado_physics
):
    """
    A strip of skin scored off a held fruit sticks to the flesh with the force and
    torque of :func:`peel_adhesion_limits` for the peel strength and the strip's width.
    """
    skin = cutting.FruitMaterial.SKIN
    made = ripe_held_fruit.cut(
        plane=cutting.CuttingPlane(point=[0.0, 0.0, 0.05], normal=[0.0, 1.0, 0.0]),
        materials=frozenset({skin}),
    )
    strip = next(piece for piece in made if piece.materials() == {skin})
    [adhesion] = ripe_held_fruit.adhesions
    lowest, highest = strip.outline.bounds
    limits = avocado_physics.peel_adhesion_limits(
        peel_strength=ripe_held_fruit.texture.peel_strength,
        strip_width=float(np.sort(highest - lowest)[1]),
    )
    assert (adhesion.break_force, adhesion.break_torque) == pytest.approx(
        (limits.force, limits.torque)
    )


# %% the package the generator writes


@pytest.fixture(scope="module")
def rl_package(cutting: ModuleType, tmp_path_factory: pytest.TempPathFactory) -> Path:
    """
    The folder of a package with two pit variants, written by the generator.
    """
    output = tmp_path_factory.mktemp("avocado_rl_package")
    importlib.import_module("integrations.export_rl_package").RlPackage(
        output=output, variant_count=2
    ).write()
    return output


@pytest.fixture(scope="module")
def package_randomize(rl_package: Path) -> Iterator[ModuleType]:
    """
    The package's own ``randomize`` module, which reads the package's files.
    """
    specification = importlib.util.spec_from_file_location(
        "package_randomize", rl_package / "randomize.py"
    )
    module = importlib.util.module_from_spec(specification)
    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(sys.modules, specification.name, module)
        specification.loader.exec_module(module)
        yield module


def test_package_passes_its_own_tests(rl_package):
    """
    The package's own tests pass in its folder, without this repository's path.
    """
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
        cwd=rl_package,
        capture_output=True,
        text=True,
        env={name: value for name, value in os.environ.items() if name != "PYTHONPATH"},
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_package_gives_as_a_cuttable_fruit_as_firm(
    cutting, texture, rl_package, package_randomize
):
    """
    At 15 N the package's whole avocado collides with the ``solref`` and ``solimp`` a
    cuttable fruit as firm, grown from the same pit, sets.
    """
    scene_name = importlib.import_module("demos.studio").SceneName
    spec = mujoco.MjSpec.from_file(
        str(importlib.import_module("demos.mujoco_studio").SceneFile.SOLID_AVOCADO)
    )
    importlib.import_module("fruit.random_pit").RandomPit().apply_to(
        spec=spec, body_name=scene_name.AVOCADO, seed=0
    )
    fruit = cutting.CuttableFruit(
        simulation=mujoco_simulation(spec),
        body_name=scene_name.AVOCADO,
        texture=texture.FruitTexture(
            texture=texture.AvocadoTexture(), firmness=15.0, seed=0
        ),
    )
    package_model = mujoco.MjModel.from_xml_path(
        str(rl_package / package_randomize.PackagePath.WHOLE_MODEL)
    )
    package_randomize.apply_ripeness(package_model, firmness=15.0)
    expected = fruit.simulation.model.geom(f"{fruit.body_name}_collision_0")
    actual = package_model.geom(
        f"{package_randomize.collision_geom_prefix(body_name=package_randomize.ModelName.BODY)}0"
    )
    assert actual.solref == pytest.approx(expected.solref)
    assert actual.solimp == pytest.approx(expected.solimp)


def test_package_draws_a_fruit_as_the_texture_does(
    texture, rl_package, package_randomize
):
    """
    The package draws a fruit's properties as the demos' texture draws them for the same
    firmness and seed.
    """
    fruit = texture.FruitTexture(
        texture=texture.AvocadoTexture(), firmness=30.0, seed=4
    )
    drawn = package_randomize.fruit_ripeness(
        mujoco.MjModel.from_xml_path(
            str(rl_package / package_randomize.PackagePath.WHOLE_MODEL)
        ),
        firmness=fruit.firmness,
        rng=texture.DrawnQuantity.VARIATION.generator(seed=fruit.seed),
    )
    assert drawn.properties == pytest.approx(
        {name: vars(fruit)[name] for name in drawn.properties}
    )
