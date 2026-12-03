[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.daisy_gripper_demo.demo`

- **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py) (236 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 2 classes, 2 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

End-to-end gripper actuation demonstration (`DAiSyGripperDemonstration`, `ExecutionChoice`, `main`, `run_from_command_line`) for the dual-arm DAiSy robot. Cycles left, right, and both grippers in parallel through both preset (`OPEN`/`CLOSE`) and flex (`FLEXOPEN`/`FLEXCLOSE`) `GripperState` configurations with spoken-style announcements and 1-second settling pauses, selectable across kinematic simulation (`KinematicallySimulatedPlanExecutor`), standalone Giskard (`RealRobotPlanExecutor`), or physical griplink hardware (`RealDAiSyPlanExecutor`).

> **Module docstring:** DAiSy opens and closes both grippers, first each one alone, then both at once.

The plan brings the grippers into their preset `OPEN`/`CLOSE` states first and into
the flex `FLEXOPEN`/`FLEXCLOSE` states afterwards, so both kinds of griplink command
are exercised in one run. It touches no objects, so it can be repeated against the same
scene.

The executor decides what a gripper action does: in simulation the fingers follow
the goals in this process, a run against a standalone controller sends the same goals to
a Giskard that moves the joints without hardware, and a run on the real robot sends
`Grip`/`Release` and `Flexgrip`/`Flexrelease` to the griplink servers of the
grippers.

Run it as a script, choosing where it runs with `--execution`::

    python3 -m experiments.daisy_gripper_demo.demo --execution simulated

Runs against a controller need a running DAiSy controller::

    ros2 launch giskardpy_ros giskardpy_daisy_standalone.launch.py

A real run fetches its world from the running controller and needs the griplink driver
of the grippers.

## Contents

- **Top-Level Functions:** [`main`](#main), [`run_from_command_line`](#run_from_command_line)
- **Classes:** [`ExecutionChoice`](#class-executionchoice) (1 methods), [`DAiSyGripperDemonstration`](#class-daisygripperdemonstration) (7 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L207-L216`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L207-L216) (10 LOC)

```python
def main(executor_type: type[PlanExecutor]=KinematicallySimulatedPlanExecutor) -> None
```

**Explanation:** Run the demonstration.

**Parameters:**
- `executor_type`: `type[PlanExecutor]` = `KinematicallySimulatedPlanExecutor` — The executor running the plan, which decides whether it drives the real robot, a standalone controller or the simulation.

**Returns:** `None`

**Implementation Details:**
- Key calls: `DAiSyGripperDemonstration(used_robot=DAiSy, executor_type=executor_type).run`, `DAiSyGripperDemonstration`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/daisy_gripper_demo/demo.py:232 (run_from_command_line)`, `experiments/src/experiments/daisy_gripper_demo/test_demo.py:20 (main)`

### `run_from_command_line`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L219-L232`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L219-L232) (14 LOC)

```python
def run_from_command_line() -> None
```

**Explanation:** CLI entry point (`python3 -m experiments.daisy_gripper_demo.demo --execution {simulated,standalone,real}`) that parses the `--execution` `ExecutionChoice` flag, maps it to its `PlanExecutor` subclass (`KinematicallySimulatedPlanExecutor`, `RealRobotPlanExecutor`, or `RealDAiSyPlanExecutor`), and invokes `main(executor_type=...)`.

**Contract (Docstring):** Parse the `--execution` switch and run the demonstration.

**Returns:** `None`

**Implementation Details:**
- Key calls: `main`, `parser.parse_args`, `parser.add_argument`, `list`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/daisy_gripper_demo/demo.py:236 (<module>)`

## Classes

### Class `ExecutionChoice`

**Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L63-L95`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L63-L95) | **Bases:** `StrEnum` | **Class references:** 3 prod, 2 test

The values of the `--execution` switch, each selecting where the plan runs.

#### `ExecutionChoice.executor_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L85-L95`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L85-L95) (11 LOC)

```python
@property
def executor_type(self) -> type[PlanExecutor]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[PlanExecutor]` — The executor running the plan for this choice.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `experiments/src/experiments/daisy_gripper_demo/demo.py:232 (run_from_command_line)`
- Test references: `test/experiments_test/daisy_gripper_demo_test/test_demo.py:109 (test_every_execution_choice_runs_the_plan_with_its_own_executor)`

### Class `DAiSyGripperDemonstration`

**Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L102-L201`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L102-L201) | **Bases:** `RobotDemonstration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 8 test

DAiSy opens and closes its grippers through the full preset/flex and alone/together
matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_node_name` | `str` | `'daisy_gripper_demo_node'` |  |
| `pause_after_motion` | `timedelta` | `timedelta(seconds=1)` | How long a run waits after a gripper motion before the next one starts, letting the fingers settle into the state they just reached. |

#### `DAiSyGripperDemonstration.scene_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L116-L120`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L116-L120) (5 LOC)

```python
def scene_specification(self) -> WorldSpecification
```

**Explanation:** Implementation defined in source.

**Returns:** `WorldSpecification` — A world holding nothing, since the gripper motions touch no objects.

**Implementation Details:**
- Key calls: `WorldSpecification`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.scene_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.scene_specification`

#### `DAiSyGripperDemonstration.robot_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L122-L129`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L122-L129) (8 LOC)

```python
def robot_specification(self) -> RobotSpecification
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.robot_specification`):** How a simulated run puts `used_robot` into the scene. A real run takes the
robot from the controller instead.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `RobotSpecification` — The DAiSy at its start position.

**Implementation Details:**
- Key calls: `RobotSpecification`, `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.robot_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.robot_specification`

#### `DAiSyGripperDemonstration.is_scene_populated`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L131-L132`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L131-L132) (2 LOC)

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

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.is_scene_populated) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `coraplex.demonstrations.RobotDemonstration.is_scene_populated`
- Test references: `test/experiments_test/daisy_gripper_demo_test/test_demo.py:102 (test_the_scene_needs_no_population)`

#### `DAiSyGripperDemonstration.build_context_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L134-L142`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L134-L142) (9 LOC)

```python
def build_context_extensions(self, *, world: World) -> list[ContextExtension]
```

**Explanation:** Give the plan the DAiSy in `world`.

**Parameters:**
- `world`: `World`

**Returns:** `list[ContextExtension]` — Returns `[RobotAccess(robot=world.get_semantic_annotations_by_type(self.used_robot)[0])]`.

**Implementation Details:**
- Key calls: `RobotAccess`, `world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_context_extensions`
- Test references: `test/experiments_test/daisy_gripper_demo_test/test_demo.py:67 (plan)`

#### `DAiSyGripperDemonstration.build_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L144-L171`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L144-L171) (28 LOC)

```python
def build_statechart(self, *, context: StatechartContext) -> Statechart
```

**Explanation:** Constructs the DAiSy gripper-exercise `Statechart` for `context`. Extracts the `DAiSy` robot via `RobotAccess`, starts with `ParkArmsAction(arms=daisy.all_arms)`, and appends step groups (`create_steps_moving`: `Print` announcement, single `SetGripperAction` or dual `Parallel`, and `CountSimulationTimeSeconds`) cycling left gripper, right gripper, and both grippers together through `(OPEN, CLOSE)` and then `(FLEXOPEN, FLEXCLOSE)`.

**Contract (Docstring):** Open and close both grippers: each one alone, then both together, with the
preset states first and the flex states afterwards.

**Parameters:**
- `context`: `StatechartContext`

**Returns:** `Statechart`

**Implementation Details:**
- Key calls: `statechart.add_node`, `Sequence`, `Statechart`, `steps.extend`, `self.create_steps_moving`, `ParkArmsAction`, `context.require_extension`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_statechart`
- Test references: `test/experiments_test/daisy_gripper_demo_test/test_demo.py:69 (plan)`

#### `DAiSyGripperDemonstration.create_steps_moving`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L173-L191`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L173-L191) (19 LOC)

```python
def create_steps_moving(self, subject: str, grippers: list[EndEffector], state: GripperState) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `subject`: `str` — How the announcement names `grippers`.
- `grippers`: `list[EndEffector]` — The grippers to move together.
- `state`: `GripperState` — The state to bring each of them into.

**Returns:** `list[StatechartNode]` — New steps announcing the motion, moving `grippers` into the default configuration of `state`, and waiting `pause_after_motion` after it.

**Implementation Details:**
- Key calls: `Print`, `self.announcement`, `len`, `Parallel`, `CountSimulationTimeSeconds`, `self.pause_after_motion.total_seconds`, `SetGripperAction`, `gripper.default_configuration`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/daisy_gripper_demo/demo.py:165 (DAiSyGripperDemonstration.build_statechart)`, `experiments/src/experiments/daisy_gripper_demo/demo.py:162 (DAiSyGripperDemonstration.build_statechart)`

#### `DAiSyGripperDemonstration.announcement`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/demo.py:L194-L201`](../../../../../../experiments/src/experiments/daisy_gripper_demo/demo.py#L194-L201) (8 LOC)

```python
@staticmethod
def announcement(subject: str, state: GripperState) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `subject`: `str` — How the announcement names the grippers the motion moves.
- `state`: `GripperState` — The state the announced motion brings them into.

**Returns:** `str` — What the motion does, such as `Flex-closing both grippers.`.

**Implementation Details:**
- Key calls: `present_participle(verb).capitalize`, `present_participle`, `state.name.lower().replace`, `state.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/daisy_gripper_demo/demo.py:188 (DAiSyGripperDemonstration.create_steps_moving)`
