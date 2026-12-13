"""
Coverage for simulating the solid avocado of the avocado demos in Isaac Sim's PhysX.

Skipped where Isaac Sim is not installed; run it with the Python of an environment that
has Isaac Sim and the workspace's packages.
"""

from __future__ import annotations

import importlib
import sys
from dataclasses import dataclass
from types import ModuleType

import numpy as np
import pytest
import trimesh
from typing_extensions import Any, Iterator

from semantic_digital_twin.robots.tracy import Tracy

from .test_avocado_cutting import DemoPaths, knife_mesh_installed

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
            "demos.tracy_cutting_demo",
            "demos.tracy_demonstration",
            "integrations.isaac_studio",
            "integrations.fruit_prims",
            "integrations.stage_recording",
            "semantic_digital_twin.adapters.usd.parser",
            "semantic_digital_twin.semantic_annotations.usd_semantics",
            "pxr.Kind",
            "pxr.Usd",
            "pxr.UsdGeom",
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


def test_demonstration_built_by_the_isaac_studio_says_it_runs_in_isaac_sim(
    cutting_scene, demo_modules
):
    """
    A demonstration built by the Isaac Sim studio names Isaac Sim as its simulator.
    """
    simulator_name = demo_modules["demos.studio"].SimulatorName
    assert cutting_scene.studio.simulator_name == simulator_name.ISAAC_SIM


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
        for patch in simulation.contact_patches(ignored_bodies=frozenset())
        if board in patch.body_names
    )
    weight = cutting_scene.fruit.pieces[0].mass_distribution().mass * 9.81
    assert pressing == pytest.approx(weight, rel=0.2)


@pytest.fixture
def avocado_over_a_plate_in_isaac(
    demo_modules: dict[str, ModuleType], isaac_app: Any
) -> Any:
    """
    Isaac Sim's simulation of the whole avocado, a cuttable fruit, standing on its base
    5 cm above a level plate, a led tool touching nothing but the fruit, its top at the
    world's origin and the floor half a metre down.
    """
    studio = demo_modules["demos.studio"]
    cutting = demo_modules["fruit.cutting"]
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
        demo_modules["integrations.isaac_studio"]
        .IsaacStudio(app=isaac_app)
        .build(scene=scene)
    )
    cutting.CuttableFruit(simulation=simulation, body_name="avocado", holders=[])
    return simulation


def avocado_base_after_a_second_in_isaac(*, simulation: Any) -> float:
    """
    :param simulation: :func:`avocado_over_a_plate_in_isaac`.
    :return: How high the whole avocado's base is after a second's fall, in metres.
    """
    for _ in range(round(1.0 / simulation.time_step)):
        simulation.step()
    return float(simulation.body_pose(body_name="avocado").position[2])


def test_avocado_comes_to_rest_on_a_tool_that_touches_the_fruit_in_isaac_sim(
    avocado_over_a_plate_in_isaac,
):
    """
    In Isaac Sim, a led tool's shape that touches the fruit holds up a piece falling
    onto it.
    """
    assert avocado_base_after_a_second_in_isaac(
        simulation=avocado_over_a_plate_in_isaac
    ) == pytest.approx(0.0, abs=0.003)


def test_avocado_falls_through_a_tool_isaac_sim_lets_pass_through_it(
    avocado_over_a_plate_in_isaac,
):
    """
    In Isaac Sim, a led tool the simulation lets pass through a piece does not hold it
    up.
    """
    avocado_over_a_plate_in_isaac.let_bodies_pass(
        passing={"plate": frozenset({"avocado"})}
    )
    assert (
        avocado_base_after_a_second_in_isaac(simulation=avocado_over_a_plate_in_isaac)
        < -0.1
    )


def test_avocado_falls_through_a_tool_once_isaac_sim_lets_it_pass_at_rest(
    avocado_over_a_plate_in_isaac,
):
    """
    In Isaac Sim, letting a led tool pass through a piece resting on it, while the
    simulation runs, lets the piece fall.
    """
    simulation = avocado_over_a_plate_in_isaac
    resting = avocado_base_after_a_second_in_isaac(simulation=simulation)
    simulation.let_bodies_pass(passing={"plate": frozenset({"avocado"})})
    assert (
        resting,
        avocado_base_after_a_second_in_isaac(simulation=simulation) < -0.1,
    ) == (pytest.approx(0.0, abs=0.003), True)


def test_avocado_touches_a_tool_again_once_isaac_sim_no_longer_lets_it_through(
    avocado_over_a_plate_in_isaac,
):
    """
    In Isaac Sim, letting a led tool pass through no piece any more, while the piece is
    still falling towards it, makes them touch again.
    """
    simulation = avocado_over_a_plate_in_isaac
    simulation.let_bodies_pass(passing={"plate": frozenset({"avocado"})})
    for _ in range(round(0.05 / simulation.time_step)):
        simulation.step()
    simulation.let_bodies_pass(passing={})
    assert avocado_base_after_a_second_in_isaac(simulation=simulation) == pytest.approx(
        0.0, abs=0.003
    )


def test_a_led_tool_tells_the_pieces_it_reaches_into_in_isaac_sim(
    avocado_over_a_plate_in_isaac,
):
    """
    In Isaac Sim, a led tool reaches into the pieces its shapes touching the fruit
    overlap, and into none it keeps clear of.
    """
    names = frozenset({"avocado"})
    simulation = avocado_over_a_plate_in_isaac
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


def test_pieces_carry_on_from_the_pose_and_velocity_of_the_whole(
    cutting_scene, demo_modules
):
    """
    The pieces of a cut start where the whole was, moving as it moved, each weighing
    what it weighs.
    """
    cutting = demo_modules["fruit.cutting"]
    fruit = cutting_scene.fruit
    simulation = cutting_scene.simulation
    (whole,) = fruit.pieces
    resting = fruit.pose_of(piece=whole)
    velocity = np.array([0.1, -0.2, 0.3, 0.5, -0.4, 0.2])
    simulation.put_free_body(
        body_name=whole.body_name,
        pose=cutting.BodyPose(
            position=resting.position + np.array([0.0, 0.0, 0.2]),
            quaternion=resting.quaternion,
            velocity=velocity,
        ),
    )
    before = fruit.pose_of(piece=whole)
    made = fruit.cut(
        plane=cutting.CuttingPlane(
            point=before.to_world(points=np.array([[0.0, 0.0, 0.085]]))[0],
            normal=before.rotation() @ np.array([1.0, 0.3, 0.4]),
        )
    )
    assert len(made) == 2
    for piece in made:
        after = fruit.pose_of(piece=piece)
        assert after.position == pytest.approx(before.position, abs=1e-5)
        assert after.quaternion == pytest.approx(before.quaternion, abs=1e-5)
        assert after.velocity == pytest.approx(velocity, abs=1e-5)
        assert simulation.body_mass(body_name=piece.body_name) == pytest.approx(
            piece.mass_distribution().mass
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


def test_pieces_stuck_together_while_held_stay_stuck_once_let_go(
    cutting_scene, demo_modules
):
    """
    The pit taken out of a held avocado sticks to the held flesh, and once let go it
    hangs on the flesh instead of falling through it.
    """
    material = demo_modules["fruit.fruit_material"].FruitMaterial
    fruit = cutting_scene.fruit
    (whole,) = fruit.pieces
    fruit.hold(pieces=[whole])
    pit = fruit.separate(piece=whole, material=material.PIT)
    start = fruit.pose_of(piece=pit)
    fruit.release(pieces=[pit])
    for _ in range(250):
        cutting_scene.simulation.step()
    assert fruit.pose_of(piece=pit).position == pytest.approx(start.position, abs=2e-3)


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


# %% bruising


def bruises_under_a_press(
    demo_modules: dict[str, ModuleType], isaac_app: Any, force: float
) -> tuple[Any, list[Any]]:
    """
    :param demo_modules: The demos' modules.
    :param isaac_app: Isaac Sim.
    :param force: How hard the avocado is pressed down onto the board, in newtons.
    :return: The cutting demonstration with an overripe avocado that has come to rest on
        the board and then been pressed onto it for 0.2 s, and the bruises it has then.
    """
    demonstration = (
        demo_modules["demos.demonstrations"]
        .Demonstration("cutting")
        .create(
            headless=True,
            pit_seed=7,
            firmness=8.0,
            studio=demo_modules["integrations.isaac_studio"].IsaacStudio(app=isaac_app),
        )
    )
    (whole,) = demonstration.fruit.pieces
    demonstration.simulate(duration=0.2)
    demonstration.simulation.apply_wrench(
        body_name=whole.body_name,
        force=np.array([0.0, 0.0, -force]),
        torque=np.zeros(3),
    )
    demonstration.simulate(duration=0.2)
    return demonstration, demonstration.fruit.bruises


def test_light_press_leaves_an_overripe_avocado_whole(demo_modules, isaac_app):
    """
    An overripe avocado pressed onto the board with 100 N is not bruised.
    """
    _, bruises = bruises_under_a_press(demo_modules, isaac_app, 100.0)
    assert bruises == []


def test_heavy_press_bruises_an_overripe_avocado_where_the_board_pushes_back(
    demo_modules, isaac_app
):
    """
    An overripe avocado pressed onto the board with 800 N is bruised harder than its
    flesh bears, below its centre, where it lies on the board, and stays on the board.
    """
    demonstration, bruises = bruises_under_a_press(demo_modules, isaac_app, 800.0)
    fruit = demonstration.fruit
    pose = fruit.pose_of(piece=fruit.pieces[0])
    assert pose.position[2] > demonstration.board_size[2]
    assert bruises
    assert min(bruise.pressure for bruise in bruises) > fruit.texture.bruising_pressure
    heights = pose.to_world(points=np.array([bruise.point for bruise in bruises]))[:, 2]
    assert heights.max() < pose.position[2]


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


def test_semantic_digital_twin_reads_the_stage_a_cutting_run_leaves(
    demo_modules, isaac_app, tmp_path
):
    """
    The semantic digital twin's USD parser reads the stage written after the cutting
    demonstration into one body per piece, labelled as an avocado piece.
    """
    parser = demo_modules["semantic_digital_twin.adapters.usd.parser"]
    labels = demo_modules["semantic_digital_twin.semantic_annotations.usd_semantics"]
    studio = demo_modules["integrations.isaac_studio"].IsaacStudio(
        app=isaac_app,
        paintings_folder=tmp_path / "cut_paintings",
        stage_folder=tmp_path,
    )
    demonstration = (
        demo_modules["demos.demonstrations"]
        .Demonstration("cutting")
        .create(headless=True, pit_seed=7, studio=studio)
    )
    demonstration.run()
    demonstration.update_fruit_world()
    output = tmp_path / "cut.usda"
    studio.write_stage(path=output, fruit_world=demonstration.fruit_world)
    world = parser.USDComponentParser(
        stage=demo_modules["pxr.Usd"].Stage.Open(str(output)), prefix="read"
    ).create_world()
    labelled = {
        annotation.root.name.name: annotation.labels
        for annotation in world.semantic_annotations
        if isinstance(annotation, labels.USDSemanticLabels)
    }
    assert labelled == {
        str(piece.body_name): ["avocado_piece"] for piece in demonstration.fruit.pieces
    }


# %% recording a run


@dataclass(kw_only=True)
class RecordedCut:
    """
    The cutting demonstration recorded while its avocado is cut in two, and the file the
    recording was written to, opened.
    """

    demonstration: Any
    """
    The demonstration, its recording written.
    """

    whole: Any
    """
    The whole avocado, as it was before the cut.
    """

    stage: Any
    """
    The written recording.
    """


def record_a_cut(demo_modules, isaac_app, tmp_path) -> RecordedCut:
    """
    Record the cutting demonstration's avocado lying still, being cut in two and its
    pieces lying still again, and write the recording.
    """
    cutting = demo_modules["fruit.cutting"]
    studio = demo_modules["integrations.isaac_studio"].IsaacStudio(
        app=isaac_app,
        paintings_folder=tmp_path / "recording_paintings",
        stage_folder=tmp_path,
        records_stage=True,
    )
    demonstration = (
        demo_modules["demos.demonstrations"]
        .Demonstration("cutting")
        .create(headless=True, pit_seed=7, studio=studio)
    )
    fruit, simulation = demonstration.fruit, demonstration.simulation
    for _ in range(60):
        simulation.step()
    (whole,) = fruit.pieces
    pose = fruit.pose_of(piece=whole)
    fruit.cut(
        plane=cutting.CuttingPlane(
            point=pose.to_world(points=np.array([[0.0, 0.0, 0.085]]))[0],
            normal=pose.rotation() @ np.array([0.0, 0.0, 1.0]),
        )
    )
    for _ in range(60):
        simulation.step()
    output = tmp_path / "recording.usda"
    simulation.recording.write(path=output, time=simulation.time)
    return RecordedCut(
        demonstration=demonstration,
        whole=whole,
        stage=demo_modules["pxr.Usd"].Stage.Open(str(output)),
    )


def test_recorded_run_shows_each_piece_only_while_it_existed_and_where_it_was(
    demo_modules, isaac_app, tmp_path
):
    """
    The recording shows the whole avocado until the cut and its two pieces from then on,
    each piece at the end where the simulation left it.
    """
    recorded = record_a_cut(demo_modules, isaac_app, tmp_path)
    stage, fruit = recorded.stage, recorded.demonstration.fruit
    tokens = demo_modules["pxr.UsdGeom"].Tokens
    world = demo_modules["integrations.fruit_prims"].StagePath.WORLD
    start, end = stage.GetStartTimeCode(), stage.GetEndTimeCode()

    def visibility(name: str, time: float) -> str:
        return (
            demo_modules["pxr.UsdGeom"]
            .Imageable(stage.GetPrimAtPath(f"{world}/{name}"))
            .GetVisibilityAttr()
            .Get(time)
        )

    assert [visibility(recorded.whole.body_name, time) for time in (start, end)] == [
        tokens.inherited,
        tokens.invisible,
    ]
    for piece in fruit.pieces:
        assert [visibility(piece.body_name, time) for time in (start, end)] == [
            tokens.invisible,
            tokens.inherited,
        ]
        position = (
            stage.GetPrimAtPath(f"{world}/{piece.body_name}")
            .GetAttribute("xformOp:translate")
            .Get(end)
        )
        assert np.array(position) == pytest.approx(
            fruit.pose_of(piece=piece).position, abs=1e-6
        )
    assert stage.GetTimeCodesPerSecond() == (
        recorded.demonstration.simulation.recording.frames_per_second
    )


def test_recorded_run_holds_no_physics_and_no_colliders(
    demo_modules, isaac_app, tmp_path
):
    """
    Playing the recording back moves nothing by itself: no prim keeps a physics schema,
    and the unseen colliders are left out.
    """
    stage = record_a_cut(demo_modules, isaac_app, tmp_path).stage
    prefixes = tuple(demo_modules["integrations.stage_recording"].PhysicsNamePrefix)
    usd_geom = demo_modules["pxr.UsdGeom"]
    physics = [
        (str(prim.GetPath()), schema)
        for prim in stage.Traverse()
        for schema in prim.GetAppliedSchemas()
        if schema.startswith(prefixes)
    ]
    guides = [
        str(prim.GetPath())
        for prim in stage.Traverse()
        if usd_geom.Imageable(prim).GetPurposeAttr().Get() == usd_geom.Tokens.guide
    ]
    assert physics == []
    assert guides == []


# %% a whole demonstration


@pytest.mark.parametrize(
    "demonstration_name", ["cutting", "peeling", "slicing", "scooping"]
)
def test_demonstration_ends_with_the_pieces_it_ends_with_in_mujoco(
    demo_modules, isaac_app, demonstration_name
):
    """
    Each demonstration runs to its end in Isaac Sim, headless, leaving the avocado in as
    many pieces as the same demonstration, with the same seed, leaves it in MuJoCo.
    """
    demonstrations = demo_modules["demos.demonstrations"]
    in_mujoco = demonstrations.Demonstration(demonstration_name).create(
        headless=True, pit_seed=7
    )
    in_mujoco.run()
    in_isaac = demonstration_in_isaac(demo_modules, isaac_app, demonstration_name)
    in_isaac.run()
    assert len(in_isaac.fruit.pieces) == len(in_mujoco.fruit.pieces)


def test_slicing_with_its_cuts_worked_out_ahead_ends_with_the_same_pieces(
    demo_modules, isaac_app
):
    """
    Slicing in Isaac Sim with each cut worked out in another process while the knife
    goes through ends with the pieces of the same run without, by name, and by volume up
    to the few nanometres the plane a cut was worked out for lies from the blade.
    """
    demonstrations = demo_modules["demos.demonstrations"]
    runs = []
    for prepares_cuts in (False, True):
        demonstration = demonstrations.Demonstration("slicing").create(
            headless=True,
            pit_seed=7,
            studio=demo_modules["integrations.isaac_studio"].IsaacStudio(app=isaac_app),
            prepares_cuts=prepares_cuts,
        )
        demonstration.run()
        runs.append(
            {
                piece.body_name: sum(part.solid.volume() for part in piece.parts)
                for piece in demonstration.fruit.pieces
            }
        )
    plain, prepared = runs
    assert prepared.keys() == plain.keys()
    assert [prepared[name] for name in plain] == pytest.approx(
        list(plain.values()), rel=1e-4
    )


def test_tracy_halves_the_avocado_in_isaac_sim_holding_the_knife_by_its_handle(
    demo_modules, isaac_app
):
    """
    Tracy halves the avocado in Isaac Sim as in MuJoCo, its right gripper on the knife's
    handle at the end, and each link of its arms led to where its joints put it.
    """
    if not Tracy.is_description_installed():
        pytest.skip("Tracy's description is not installed")
    if not knife_mesh_installed(demo_modules["demos.tracy_demonstration"].MeshKnife()):
        pytest.skip("The ROS package of the knife's mesh is not installed")
    demonstration = demonstration_in_isaac(demo_modules, isaac_app, "tracy_cutting")
    demonstration.run()
    assert len(demonstration.fruit.pieces) == 2
    knife_arm = demonstration.knife_arm
    knife = demonstration.simulation.led_body_pose(body_name=knife_arm.held.body_name)
    holding = knife.transformation() @ knife_arm.held.tip_in_body
    robot = demonstration.robot
    assert (
        np.abs(robot.tip_pose(arm=knife_arm) - holding).max()
        <= knife_arm.kinematics.tolerance
    )
    for arm in robot.arms:
        for body, pose in zip(
            arm.moved_bodies, robot.link_poses(arm=arm, bodies=arm.moved_bodies)
        ):
            led = demonstration.simulation.body_pose(body_name=body.name.name)
            assert led.position == pytest.approx(pose.position)
