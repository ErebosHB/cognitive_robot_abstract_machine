[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.real_stretch_apartment_demo.demo`

- **Source:** [`experiments/src/experiments/real_stretch_apartment_demo/demo.py`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/demo.py) (307 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 1 classes, 1 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

End-to-end mobile manipulation demonstration (`StretchApartmentDemonstration`, `main`) in which a Hello Robot Stretch fetches a `CheezeIt` cereal box from `shelf_layer2` in `ApartmentEnvironment`, places it on `bedside_table.dae`, and returns it to the shelf. Wires `PlanRewriting(transformations=[DetectBeforeGrasp()])` into the `StatechartContext` so real-robot runs query RoboKudo perception (`DetectAction`) before grasping and rewrite the box's 6DoF pose prior, while simulated runs default to `KinematicallySimulatedPlanExecutor`.

> **Module docstring:** Stretch fetches a cereal box from a shelf, places it on a bedside table and puts it
back again.

Running with `coraplex.plans.executors.RealRobotPlanExecutor` drives the actual
robot and fetches the world from the running world server. The default runs the whole plan
in simulation against a world built from the Stretch URDF, so nothing on the network is
needed.

> **Warning:** A real run needs a perception pipeline answering
    `coraplex.perception.ROBOKUDO_QUERY_ACTION_NAME` as well as the world server:
    the plan detects the cereal before grasping it, and raises
    `coraplex.exceptions.PerceptionSourceUnavailable` rather than grasping at the
    pose it was spawned with. Simulated runs read the world model instead and need
    neither.

Start the controller and the pipeline separately, as on the robot. RoboKudo's entry point
takes its arguments with an underscore prefix::

    python3 -m robokudo.scripts.main _ae stretch_demo _headless

That engine localizes whatever stands on the dominant plane in front of the Stretch's
RealSense but does not recognize it, so it reports poses without class labels and the
detection is labelled with what the plan asked for. Two consequences: a second object on the
same shelf layer aborts the run with
`coraplex.exceptions.UnidentifiedDetections` rather than risking the wrong grasp,
and an empty scene fails the detection, which ends the run with
`coraplex.exceptions.MotionDidNotFinish`. Adding a
classifying annotator to that engine removes both without changing this demo.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`StretchApartmentDemonstration`](#class-stretchapartmentdemonstration) (6 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/real_stretch_apartment_demo/demo.py:L286-L301`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/demo.py#L286-L301) (16 LOC)

```python
def main(executor_type: type[PlanExecutor]=KinematicallySimulatedPlanExecutor, repetitions: int=1) -> None
```

**Explanation:** Entry point for the Stretch apartment demonstration, instantiating `StretchApartmentDemonstration(used_robot=Stretch, executor_type=executor_type, repetitions=repetitions).run()`. Defaults to `KinematicallySimulatedPlanExecutor` with 1 repetition when called programmatically (e.g. from `test_demo.py`), while running the module as `__main__` passes `RealRobotPlanExecutor` and `LIVE_DEMONSTRATION_REPETITIONS = 5`.

**Contract (Docstring):** Run the demonstration.

**Parameters:**
- `executor_type`: `type[PlanExecutor]` = `KinematicallySimulatedPlanExecutor` — The executor running the plan, which decides whether it drives the real robot or simulates it.
- `repetitions`: `int` = `1` — How often to transport the cereal there and back again.

**Returns:** `None`

**Implementation Details:**
- Key calls: `StretchApartmentDemonstration(used_robot=Stretch, executor_type=executor_type, repetitions=repetitions).run`, `StretchApartmentDemonstration`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/real_stretch_apartment_demo/demo.py:305 (<module>)`, `experiments/src/experiments/real_stretch_apartment_demo/test_demo.py:12 (main)`

## Classes

### Class `StretchApartmentDemonstration`

**Source:** [`experiments/src/experiments/real_stretch_apartment_demo/demo.py:L103-L283`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/demo.py#L103-L283) | **Bases:** `RobotDemonstration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

Stretch transports a cereal box between a shelf and a bedside table in the apartment.

The plan ends where it started, so it can be repeated against the same scene.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_node_name` | `str` | `'stretch_demo_node'` |  |

#### `StretchApartmentDemonstration.scene_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/real_stretch_apartment_demo/demo.py:L112-L116`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/demo.py#L112-L116) (5 LOC)

```python
def scene_specification(self) -> WorldSpecification
```

**Explanation:** Implementation defined in source.

**Returns:** `WorldSpecification` — The furnished apartment.

**Implementation Details:**
- Key calls: `WorldSpecification`, `ApartmentEnvironment`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.scene_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `coraplex.demonstrations.RobotDemonstration.scene_specification`
- Test references: `test/experiments_test/real_stretch_demo_test/test_real_stretch_demo_process_boundary.py:85 (test_the_scene_counts_as_populated_once_the_cereal_is_spawned)`

#### `StretchApartmentDemonstration.robot_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/real_stretch_apartment_demo/demo.py:L118-L125`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/demo.py#L118-L125) (8 LOC)

```python
def robot_specification(self) -> RobotSpecification
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.robot_specification`):** How a simulated run puts `used_robot` into the scene. A real run takes the
robot from the controller instead.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `RobotSpecification` — The Stretch on its drive, between the shelf and the bedside table.

**Implementation Details:**
- Key calls: `RobotSpecification`, `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.robot_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.robot_specification`

#### `StretchApartmentDemonstration.is_scene_populated`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/real_stretch_apartment_demo/demo.py:L127-L128`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/demo.py#L127-L128) (2 LOC)

```python
def is_scene_populated(self, *, world: World) -> bool
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.is_scene_populated`):** Whether `world` already holds the scene, for instance because the controller
serving it was given the scene by an earlier run, in which case a real run does
not merge it in a second time.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world the controller serves.

**Returns:** `bool` — Whether `world` holds the scene already.

**Implementation Details:**
- Key calls: `world.is_kinematic_structure_entity_in_world_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.is_scene_populated) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `coraplex.demonstrations.RobotDemonstration.is_scene_populated`
- Test references: `test/experiments_test/real_stretch_demo_test/test_real_stretch_demo_process_boundary.py:86 (test_the_scene_counts_as_populated_once_the_cereal_is_spawned)`, `test/experiments_test/real_stretch_demo_test/test_real_stretch_demo_process_boundary.py:90 (test_the_scene_counts_as_populated_once_the_cereal_is_spawned)`

#### `StretchApartmentDemonstration.populate_scene`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/real_stretch_apartment_demo/demo.py:L130-L145`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/demo.py#L130-L145) (16 LOC)

```python
def populate_scene(self, *, world: World) -> None
```

**Explanation:** Spawn the cereal box on its shelf.

**Parameters:**
- `world`: `World` — The scene, which holds no robot yet.

**Returns:** `None`

**Implementation Details:**
- Key calls: `CheezeIt.get_annotation_specification(CEREAL_NAME, BodySpecification.mesh(CEREAL_NAME, ApartmentEnvironment.mesh_path(CE`, `CheezeIt.get_annotation_specification`, `BodySpecification.mesh`, `ApartmentEnvironment.mesh_path`, `Connection6DoFSpecification`, `world.get_body_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.populate_scene) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `coraplex.demonstrations.RobotDemonstration.populate_scene`
- Test references: `test/experiments_test/real_stretch_demo_test/test_real_stretch_demo_process_boundary.py:88 (test_the_scene_counts_as_populated_once_the_cereal_is_spawned)`

#### `StretchApartmentDemonstration.build_context_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/real_stretch_apartment_demo/demo.py:L147-L156`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/demo.py#L147-L156) (10 LOC)

```python
def build_context_extensions(self, *, world: World) -> list[ContextExtension]
```

**Explanation:** Give the plan the Stretch in `world`, detecting an object before grasping it.

**Parameters:**
- `world`: `World`

**Returns:** `list[ContextExtension]` — Returns `[RobotAccess(robot=world.get_semantic_annotations_by_type(self.used_robot)[0]), PlanRewriting(transformations=[DetectBeforeGrasp()])]`.

**Implementation Details:**
- Key calls: `RobotAccess`, `world.get_semantic_annotations_by_type`, `PlanRewriting`, `DetectBeforeGrasp`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_context_extensions`

#### `StretchApartmentDemonstration.build_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/real_stretch_apartment_demo/demo.py:L158-L283`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/demo.py#L158-L283) (126 LOC)

```python
def build_statechart(self, *, context: StatechartContext) -> Statechart
```

**Explanation:** Builds the full round-trip cereal-transport `Statechart` for the Stretch robot in `ApartmentEnvironment`. Resolves the `CheezeIt` annotation, `shelf_layer2`, and `bedside_table.dae`, then chains a 24-node `Sequence` combining `ParkArmsAction`, `SetGripperAction`, `NavigateAction` (both direct and EQL `StatementNode`), `LookAtAction`, `DetectAction` (with `DetectionTechnique.TYPES`), `PickUpAction`, and `PlaceAction` to carry the box from the shelf to the bedside table and back so the demonstration is idempotently repeatable.

**Contract (Docstring):** Carry the cereal box from its shelf to the bedside table and back again.

**Parameters:**
- `context`: `StatechartContext`

**Returns:** `Statechart`

**Implementation Details:**
- Key calls: `statechart.add_node`, `Statechart`, `Sequence`, `ParkArmsAction`, `SetGripperAction`, `arm.end_effector.default_configuration`, `NavigateAction`, `Pose2D.from_xy_yaw`, `LookAtAction`, `Pose.from_xyz_rpy` (+12 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_statechart`
