"""
Coverage for simulating the solid avocado of the avocado demos in Isaac Sim's PhysX.

Skipped where Isaac Sim is not installed; run it with the Python of an environment that
has Isaac Sim and the workspace's packages.
"""

from __future__ import annotations

import importlib
import sys
from types import ModuleType

import numpy as np
import pytest
from typing_extensions import Any, Iterator

from .test_avocado_cutting import DemoPaths

isaacsim = pytest.importorskip("isaacsim")

# %% Isaac Sim and the demo's modules


@pytest.fixture(scope="module")
def isaac_app() -> Any:
    """
    Isaac Sim, running headless; it stays up until the process ends, as it can start
    only once per process.
    """
    return isaacsim.SimulationApp({"headless": True})


@pytest.fixture(scope="module")
def demo_modules(isaac_app: Any) -> Iterator[dict[str, ModuleType]]:
    """
    The modules this file uses, by name: the avocado demos', imported from their folder,
    and USD's, as Isaac Sim brings it; all imported once Isaac Sim runs.
    """
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(DemoPaths().demo_directory()))
        names = [
            "fruit.cutting",
            "fruit.fruit_material",
            "demos.demonstrations",
            "demos.studio",
            "integrations.isaac_studio",
            "integrations.fruit_prims",
            "pxr.Kind",
            "pxr.Usd",
            "pxr.UsdShade",
        ]
        yield {name: importlib.import_module(name) for name in names}
        for name in list(sys.modules):
            if name.split(".")[0] in ("fruit", "demos", "integrations"):
                sys.modules.pop(name, None)


def demonstration_in_isaac(
    demo_modules: dict[str, ModuleType], isaac_app: Any, name: str
) -> Any:
    """
    :param demo_modules: The demos' modules.
    :param isaac_app: Isaac Sim.
    :param name: The demonstration's name.
    :return: The demonstration, its scene built in Isaac Sim, with the model's own pit
        and a fixed seed.
    """
    demonstrations = demo_modules["demos.demonstrations"]
    demonstration = demonstrations.Demonstration(name).create(
        headless=True,
        pit_seed=7,
        studio=demo_modules["integrations.isaac_studio"].IsaacStudio(app=isaac_app),
    )
    return demonstration


@pytest.fixture
def cutting_scene(demo_modules: dict[str, ModuleType], isaac_app: Any) -> Any:
    """
    The cutting demonstration, its avocado lying on the board, not run yet.
    """
    return demonstration_in_isaac(demo_modules, isaac_app, "cutting")


# %% the scene


def test_whole_avocado_starts_where_the_scene_puts_it(cutting_scene):
    """
    The whole avocado is one body, where the demonstration places it, weighing what its
    parts weigh.
    """
    fruit = cutting_scene.fruit
    (whole,) = fruit.pieces
    placement = cutting_scene.avocado_placement()
    pose = fruit.pose_of(piece=whole)
    assert pose.position == pytest.approx(placement.position, abs=1e-6)
    assert cutting_scene.simulation.body_mass(
        body_name=whole.body_name
    ) == pytest.approx(whole.mass_distribution().mass)


def test_whole_avocado_presses_the_board_with_its_weight(cutting_scene, demo_modules):
    """
    The avocado at rest on the board presses it, over their contact patches, with its
    weight.
    """
    simulation = cutting_scene.simulation
    cutting_scene.simulate(duration=0.5)
    board = demo_modules["demos.studio"].SceneName.BOARD
    pressing = sum(
        patch.force
        for patch in simulation.contact_patches()
        if board in patch.body_names
    )
    weight = cutting_scene.fruit.pieces[0].mass_distribution().mass * 9.81
    assert pressing == pytest.approx(weight, rel=0.2)


# %% cutting


def test_cut_puts_a_body_for_each_piece_in_place_of_the_whole(
    cutting_scene, demo_modules
):
    """
    A cut takes the whole avocado's body off the stage and puts a body for each piece
    where the whole was.
    """
    cutting = demo_modules["fruit.cutting"]
    fruit = cutting_scene.fruit
    (whole,) = fruit.pieces
    pose = fruit.pose_of(piece=whole)
    made = fruit.cut(
        plane=cutting.CuttingPlane(
            point=pose.to_world(points=np.array([[0.0, 0.0, 0.085]]))[0],
            normal=pose.rotation() @ np.array([0.0, 0.0, 1.0]),
        )
    )
    simulation = cutting_scene.simulation
    assert len(made) == 2
    assert whole.body_name not in simulation.bodies
    for piece in made:
        assert fruit.pose_of(piece=piece).position == pytest.approx(
            pose.position, abs=1e-5
        )


def test_weld_of_the_pit_tears_when_the_pit_is_carried_away(
    cutting_scene, demo_modules
):
    """
    The pit taken out of the avocado sticks to it by a soft weld, which tears once the
    pit is carried away from the flesh.
    """
    cutting = demo_modules["fruit.cutting"]
    material = demo_modules["fruit.fruit_material"].FruitMaterial
    fruit = cutting_scene.fruit
    pit = fruit.separate(piece=fruit.pieces[0], material=material.PIT)
    (adhesion,) = fruit.adhesions
    start = fruit.pose_of(piece=pit)
    broken = []
    for step in range(1, 51):
        cutting_scene.simulation.put_free_body(
            body_name=pit.body_name,
            pose=cutting.BodyPose(
                position=start.position + np.array([0.0, 0.0, 0.0002 * step]),
                quaternion=start.quaternion,
                velocity=np.zeros(6),
            ),
        )
        cutting_scene.simulation.step()
        broken.extend(fruit.break_adhesions())
    assert broken == [adhesion]


def test_hinged_segments_keep_the_ends_of_their_hinge(cutting_scene, demo_modules):
    """
    Segments hinged together report the two ends of the line their hinge turns about.
    """
    cutting = demo_modules["fruit.cutting"]
    fruit = cutting_scene.fruit
    (whole,) = fruit.pieces
    pose = fruit.pose_of(piece=whole)
    axis = pose.rotation() @ np.array([0.0, 0.0, 1.0])
    first, second = fruit.hinge(
        piece=whole,
        planes=[
            cutting.CuttingPlane(
                point=pose.to_world(points=np.array([[0.0, 0.0, 0.06]]))[0],
                normal=axis,
            )
        ],
    )
    ends = fruit.hinge_ends(first=first, second=second)
    assert len(ends) == 2
    for end in ends:
        assert (end - pose.position) @ axis == pytest.approx(0.06, abs=1e-4)


# %% writing the stage


def test_written_stage_holds_the_scene_and_refers_to_its_paintings(
    demo_modules, isaac_app, tmp_path
):
    """
    The stage written after a run holds the board, the knife and every piece, and refers
    to the paintings, written next to it, by their paths relative to it.
    """
    usd, usd_shade = demo_modules["pxr.Usd"], demo_modules["pxr.UsdShade"]
    isaac_studio = demo_modules["integrations.isaac_studio"]
    output = tmp_path / "cutting.usda"
    studio = isaac_studio.IsaacStudio(
        app=isaac_app,
        paintings_folder=tmp_path / "cutting_paintings",
        stage_folder=tmp_path,
    )
    demonstration = (
        demo_modules["demos.demonstrations"]
        .Demonstration("cutting")
        .create(headless=True, pit_seed=7, studio=studio)
    )
    studio.write_stage(path=output, fruit_world=demonstration.fruit_world)
    stage = usd.Stage.Open(str(output))
    names = {prim.GetName() for prim in stage.Traverse()}
    scene_name = demo_modules["demos.studio"].SceneName
    expected = {scene_name.BOARD, scene_name.KNIFE} | {
        piece.body_name for piece in demonstration.fruit.pieces
    }
    assert expected <= names
    files = {
        shader.GetInput("file").Get().path
        for prim in stage.Traverse()
        if (shader := usd_shade.Shader(prim)) and shader.GetInput("file")
    }
    assert files
    for file in files:
        assert file.startswith("./cutting_paintings/")
        assert (tmp_path / file).is_file()


def test_written_stage_labels_each_piece_and_part_as_the_world_annotates_them(
    demo_modules, isaac_app, tmp_path
):
    """
    The stage written once the pit is taken out makes each piece a component and gives
    it and each of its parts the class of its annotation in the world of the pieces.
    """
    usd, kind = demo_modules["pxr.Usd"], demo_modules["pxr.Kind"]
    fruit_prims = demo_modules["integrations.fruit_prims"]
    studio = demo_modules["integrations.isaac_studio"].IsaacStudio(app=isaac_app)
    demonstration = (
        demo_modules["demos.demonstrations"]
        .Demonstration("cutting")
        .create(headless=True, pit_seed=7, studio=studio)
    )
    fruit = demonstration.fruit
    fruit.separate(
        piece=fruit.pieces[0],
        material=demo_modules["fruit.fruit_material"].FruitMaterial.PIT,
    )
    demonstration.update_fruit_world()
    output = tmp_path / "halved.usda"
    studio.write_stage(path=output, fruit_world=demonstration.fruit_world)
    stage = usd.Stage.Open(str(output))
    class_attribute = f"{fruit_prims.SemanticNamespace.SEMANTIC_DIGITAL_TWIN}:" + (
        fruit_prims.SemanticAttributeName.CLASS
    )
    annotations = demonstration.fruit_world.annotations
    assert len(annotations) == len(demonstration.fruit.pieces)
    for piece, annotation in annotations.items():
        path = f"{fruit_prims.StagePath.WORLD}/{piece.body_name}"
        prim = stage.GetPrimAtPath(path)
        assert usd.ModelAPI(prim).GetKind() == kind.Tokens.component
        assert prim.GetAttribute(class_attribute).Get() == type(annotation).__name__
        for part in annotation.parts:
            part_prim = stage.GetPrimAtPath(f"{path}/{part.root.name.name}")
            assert part_prim.GetAttribute(class_attribute).Get() == type(part).__name__


# %% a whole demonstration


def test_cutting_demonstration_halves_the_avocado_and_lays_the_pit_aside(
    demo_modules, isaac_app
):
    """
    The cutting demonstration runs to its end in Isaac Sim: two halves and the pit.
    """
    demonstration = demonstration_in_isaac(demo_modules, isaac_app, "cutting")
    demonstration.run()
    assert len(demonstration.fruit.pieces) == 3
