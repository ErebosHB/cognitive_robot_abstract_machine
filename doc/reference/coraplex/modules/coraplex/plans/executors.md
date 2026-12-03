[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.plans.executors`

- **Source:** [`coraplex/src/coraplex/plans/executors.py`](../../../../../../coraplex/src/coraplex/plans/executors.py) (680 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 6 classes, 0 top-level functions, 33 total functions/methods (33 active, 0 test-only, 0 unreferenced)

## Overview

Implements the core plan execution hierarchy (`PlanExecutor`, `SimulatedPlanExecutor`, `KinematicallySimulatedPlanExecutor`, `PhysicallySimulatedPlanExecutor`, and `RealRobotPlanExecutor`) alongside `PlanOutcome`. Executors attach `UnderspecifiedChildChooser`, prepend robot- and execution-mode-specific `PlanTransformation` adaptations into `PlanRewriting`, inject optional GiskardPy external/self collision avoidance, wire `EndMotion` and `StillProgressing` stall monitors during `prepare`/`compile`, and translate runtime motion/QP/grounding exceptions into typed `PlanFailure` outcomes. This module is one of the primary cross-package APIs consumed by `experiments` and live-session runners to compile, execute, and inspect robot plans.

> **Module docstring:** The executors that run a plan's statechart, and the outcome a run ends with.

## Contents

- **Classes:** [`PlanOutcome`](#class-planoutcome) (3 methods), [`PlanExecutor`](#class-planexecutor) (15 methods), [`SimulatedPlanExecutor`](#class-simulatedplanexecutor) (8 methods), [`KinematicallySimulatedPlanExecutor`](#class-kinematicallysimulatedplanexecutor) (1 methods), [`PhysicallySimulatedPlanExecutor`](#class-physicallysimulatedplanexecutor) (3 methods), [`RealRobotPlanExecutor`](#class-realrobotplanexecutor) (3 methods)

## Classes

### Class `PlanOutcome`

**Source:** [`coraplex/src/coraplex/plans/executors.py:L88-L120`](../../../../../../coraplex/src/coraplex/plans/executors.py#L88-L120) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 4 test

How the run of a plan ended.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `failure` | `PlanFailure \| None` | `None` | Why the plan failed; `None` if it succeeded. |

#### `PlanOutcome.succeeded`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L99-L103`](../../../../../../coraplex/src/coraplex/plans/executors.py#L99-L103) (5 LOC)

```python
@property
def succeeded(self) -> bool
```

**Explanation:** Returns `True` when `self.failure is None`, providing a clean boolean check for whether a compiled plan completed without any `PlanFailure`. Used across packages such as `experiments/src/experiments/live_session/session.py` (`StepReport.status`) to classify step execution outcomes after calling `PlanExecutor.attempt`.

**Contract (Docstring):** Whether the plan succeeded.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `experiments/src/experiments/live_session/session.py:64 (StepReport.status)`
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:421 (test_an_attempted_plan_that_succeeds_reports_no_failure)`, `test/coraplex_test/test_plan/test_plan_execution.py:442 (test_an_attempted_plan_that_fails_reports_its_failure_instead_of_raising_it)`

#### `PlanOutcome.raise_if_failed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L105-L110`](../../../../../../coraplex/src/coraplex/plans/executors.py#L105-L110) (6 LOC)

```python
def raise_if_failed(self) -> None
```

**Explanation:** Implementation defined in source.

**Returns:** `None`

**Implementation Details:**
- Raises: `PlanFailure` (`failure`, if the plan failed.); `self.failure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:323 (PlanExecutor.execute)`

#### `PlanOutcome.failed_by`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L113-L120`](../../../../../../coraplex/src/coraplex/plans/executors.py#L113-L120) (8 LOC)

```python
@classmethod
def failed_by(cls, *, failure: PlanFailure, cause: BaseException) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `failure`: `PlanFailure` — Why the plan failed.
- `cause`: `BaseException` — The error the failure was made from, kept as its cause.

**Returns:** `Self` — The outcome of a plan that failed.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:357 (PlanExecutor.attempt)`, `coraplex/src/coraplex/plans/executors.py:350 (PlanExecutor.attempt)`, `coraplex/src/coraplex/plans/executors.py:346 (PlanExecutor.attempt)`

### Class `PlanExecutor`

**Source:** [`coraplex/src/coraplex/plans/executors.py:L124-L426`](../../../../../../coraplex/src/coraplex/plans/executors.py#L124-L426) | **Bases:** `Executor`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 24 prod, 14 test

Executes a plan: the top-level nodes of a statechart built in `context`.

The extensions of `context` describe the robot and how the plan is grounded,
such as the `coraplex.plans.context_extensions.RobotAccess` of the robot
performing it. A `coraplex.plans.context_extensions.StatementGrounding` and a
`coraplex.plans.plan_transformation.PlanRewriting` with default values are
added unless one is there; the executor replaces the latter with one offering every
node to `robot_adaptations` and `plan_adaptations` first. A context
serves one executor. `compile` adds what a plan runs with: the collision
avoidance of the robot of `context` if asked for, one
`giskardpy.motion_statechart.graph_node.EndMotion` once every plan node
succeeded or one of them ended without succeeding, and the stall detection.
Underspecified actions are grounded while it runs, see
`coraplex.plans.underspecified.UnderspecifiedChildChooser`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `supplied_context_extensions` | `list[ContextExtension]` | `field(init=False)` | The extensions `context` held when it was given to this executor, before the executor added its own. |
| `ros_node` | `Node \| None` | `field(default=None, kw_only=True)` | The ROS node the plan communicates through, if any. |
| `collision_avoidance` | `bool` | `field(default=False, kw_only=True)` | Whether the robot avoids colliding with its surroundings and with itself. |
| `debug` | `bool` | `field(default=False, kw_only=True)` | Whether every copy of the world a candidate is tried in is published to RViz, which needs `ros_node`. |
| `child_chooser` | `UnderspecifiedChildChooser` | `field(init=False)` | Grounds the underspecified actions of the plan while it runs. |
| `plan_nodes` | `list[StatechartNode]` | `field(default_factory=list, init=False)` | The top-level nodes of the plan compiled last. |
| `robot_adaptations` | `list[PlanTransformation]` | `field(default_factory=lambda: [DriveWithTheDifferentialDrive(), MoveStretchToolCenterPointInAStraightLine(), KeepStretchFromTurningWhileMovingItsTool(), KeepTheTorsoUprightWhileUsingATool()], kw_only=True)` | The plan transformations adapting every plan to the robot performing each of its nodes, however the executor runs it, offered every node before `plan_adaptations`. |
| `plan_adaptations` | `list[PlanTransformation]` | `field(default_factory=list, kw_only=True)` | The plan transformations adapting every plan to how this executor runs it, offered every node before the transformations of the plan's own `coraplex.plans.plan_transformation.PlanRewriting`. |

#### `PlanExecutor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L198-L225`](../../../../../../coraplex/src/coraplex/plans/executors.py#L198-L225) (28 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Validates that `debug` mode has a non-`None` `ros_node` (raising `DebuggingWithoutRosNode` otherwise), snapshots `supplied_context_extensions` before executor mutations, and constructs an `UnderspecifiedChildChooser` backed by `KinematicallySimulatedPlanExecutor` for candidate trials. It registers `ChildChooserAccess` on `self.context` (which guards against sharing one context across executors), prepends `self.adaptations` (`robot_adaptations` followed by `plan_adaptations`) ahead of any existing `PlanRewriting` extension via `copy_with_preceding_transformations`, and delegates to `super().__post_init__` to install default extensions.

**Contract (Docstring):** Extends `cramph.executor.Executor.__post_init__` by giving the context
`child_chooser`, and by putting `adaptations` before the
transformations of the context's own
`coraplex.plans.plan_transformation.PlanRewriting`.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.child_chooser`, `self.supplied_context_extensions`
- Key calls: `super().__post_init__`, `super`, `type`, `rewriting.copy_with_preceding_transformations`, `self.context.get_extension`, `self.context.add_extension`, `ChildChooserAccess`, `UnderspecifiedChildChooser`, `list`, `self.context.extensions.values` (+1 more)
- Raises: `DebuggingWithoutRosNode` (If `debug` is set without a `ros_node`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Executor.__post_init__`
- Overridden by: `coraplex.garmi_franka_grippers.RealGarmiPlanExecutor.__post_init__`, `coraplex.griplink_grippers.RealDAiSyPlanExecutor.__post_init__`, `coraplex.plans.executors.SimulatedPlanExecutor.__post_init__`, `coraplex.plans.executors.PhysicallySimulatedPlanExecutor.__post_init__`
- Intra-package callers: `coraplex/src/coraplex/garmi_franka_grippers.py:181 (RealGarmiPlanExecutor.__post_init__)`, `coraplex/src/coraplex/griplink_grippers.py:57 (RealDAiSyPlanExecutor.__post_init__)`, `coraplex/src/coraplex/plans/executors.py:454 (SimulatedPlanExecutor.__post_init__)`

#### `PlanExecutor.default_context_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L227-L231`](../../../../../../coraplex/src/coraplex/plans/executors.py#L227-L231) (5 LOC)

```python
def default_context_extensions(self) -> list[ContextExtension]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ContextExtension]` — The context extensions `context` holds unless one of the same type was supplied.

**Implementation Details:**
- Key calls: `StatementGrounding`, `PlanRewriting`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Executor.default_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Executor.default_context_extensions`

#### `PlanExecutor.adaptations`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L234-L239`](../../../../../../coraplex/src/coraplex/plans/executors.py#L234-L239) (6 LOC)

```python
@property
def adaptations(self) -> list[PlanTransformation]
```

**Explanation:** Read-only property returning `[*self.robot_adaptations, *self.plan_adaptations]`.

**Returns:** `list[PlanTransformation]` — The transformations this executor rewrites every plan with before the plan's own: `robot_adaptations`, then `plan_adaptations`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:222 (PlanExecutor.__post_init__)`, `coraplex/src/coraplex/plans/executors.py:230 (PlanExecutor.default_context_extensions)`

#### `PlanExecutor.default_executor_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L241-L242`](../../../../../../coraplex/src/coraplex/plans/executors.py#L241-L242) (2 LOC)

```python
def default_executor_extensions(self) -> list[ExecutorExtension]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ExecutorExtension]` — The executor extensions appended to `extensions` unless one of the same type was supplied.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Executor.default_executor_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Executor.default_executor_extensions`
- Overridden by: `coraplex.plans.executors.SimulatedPlanExecutor.default_executor_extensions`

#### `PlanExecutor.prepare`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L244-L268`](../../../../../../coraplex/src/coraplex/plans/executors.py#L244-L268) (25 LOC)

```python
def prepare(self, *, statechart: Statechart) -> None
```

**Explanation:** Validates context ownership via `Executor.compile` and requires at least one top-level node in `statechart` (raising `EmptyStatechartError` if empty), then passes every top-level node through the context's `PlanRewriting.rewrite`. Because transformations can wrap a top-level node inside a new parent, it refreshes `self.plan_nodes` from `statechart.top_level_nodes`, optionally adds `ExternalCollisionAvoidance` and `SelfCollisionAvoidance` nodes for the context's robot when `collision_avoidance` is enabled, and wires termination (`_add_end_of_plan`) and progress monitoring (`_add_stall_detection`).

**Contract (Docstring):** Add what the plan in `statechart` runs with, and rewrite it with the plan
transformations, without compiling it.

**Parameters:**
- `statechart`: `Statechart` — The statechart holding the plan, built in `context`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.plan_nodes`
- Key calls: `self._add_stall_detection`, `self._add_end_of_plan`, `self.context.require_extension`, `statechart.add_node`, `ExternalCollisionAvoidance`, `SelfCollisionAvoidance`, `list`, `rewriting.rewrite`, `EmptyStatechartError`, `Executor.compile`
- Raises: `EmptyStatechartError` (If `statechart` holds no node.); `StatechartOfDifferentContextError` (If `statechart` was not built in `context`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:312 (PlanExecutor.compile)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:988 (test_a_trial_puts_a_differentially_driven_base_at_its_goal)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1015 (test_a_trial_moves_the_tool_center_point_the_way_the_robot_does)`, `test/coraplex_test/test_plan/test_plan_transformations.py:125 (rewritten)`, `test/coraplex_test/test_plan/test_plan_transformations.py:141 (prepared_plan_nodes)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:135 (prepared)`

#### `PlanExecutor._add_end_of_plan`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L270-L282`](../../../../../../coraplex/src/coraplex/plans/executors.py#L270-L282) (13 LOC)

```python
def _add_end_of_plan(self, *, statechart: Statechart) -> None
```

**Explanation:** End the statechart once every plan node succeeded, or one of them ended without
succeeding, so the plan no longer can.

**Parameters:**
- `statechart`: `Statechart` — The statechart the plan was added to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `statechart.add_node`, `logic_or`, `EndMotion.when_all_true`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:267 (PlanExecutor.prepare)`

#### `PlanExecutor._add_stall_detection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L284-L303`](../../../../../../coraplex/src/coraplex/plans/executors.py#L284-L303) (20 LOC)

```python
def _add_stall_detection(self, *, statechart: Statechart) -> None
```

**Explanation:** Cancel the statechart once a plan node stops approaching its goal.

Only the motions a plan node holds when it is compiled are watched; an action a
statement node chooses later is watched by its own stall monitor. A plan node
holding no motion yet is not watched at all, since it would read as stalled from
its first tick.

**Parameters:**
- `statechart`: `Statechart` — The statechart the plan was added to, which expanded it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `any`, `isinstance`, `StillProgressing`, `statechart.add_node`, `still_progressing.cancel_motion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:268 (PlanExecutor.prepare)`

#### `PlanExecutor.compile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L305-L313`](../../../../../../coraplex/src/coraplex/plans/executors.py#L305-L313) (9 LOC)

```python
def compile(self, *, statechart: Statechart) -> None
```

**Explanation:** Prepare the plan in `statechart`, see `prepare`, and compile it, so that
`execute` can run it.

**Parameters:**
- `statechart`: `Statechart` — The statechart holding the plan, built in `context`.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().compile`, `super`, `self.prepare`
- Raises: `StatechartOfDifferentContextError` (If `statechart` was not built in `context`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Overrides: `cramph.executor.Executor.compile`
- Overridden by: `coraplex.plans.executors.SimulatedPlanExecutor.compile`, `coraplex.plans.executors.RealRobotPlanExecutor.compile`
- Intra-package callers: `coraplex/demos/coraplex_real_tracy/demo.py:225 (<module>)`, `coraplex/src/coraplex/plans/executors.py:480 (SimulatedPlanExecutor.compile)`, `coraplex/src/coraplex/plans/executors.py:658 (RealRobotPlanExecutor.compile)`, `coraplex/src/coraplex/plans/underspecified.py:521 (ActionTrial.succeeds)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:843 (_compiled_trial_executor)`

#### `PlanExecutor.execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L315-L323`](../../../../../../coraplex/src/coraplex/plans/executors.py#L315-L323) (9 LOC)

```python
def execute(self) -> None
```

**Explanation:** Runs the compiled plan by invoking `self.attempt()` and immediately calling `raise_if_failed()` on the returned `PlanOutcome`. This raises `PlanNotCompiled` if `compile` was not called first, or propagates the specific `PlanFailure` subclass on failure; it is the primary blocking execution entry point called by `experiments` (`reliability.py`, `querying.py`, `sage10k_demo.py`) and demos.

**Contract (Docstring):** Run the compiled plan until every plan node succeeded.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.attempt().raise_if_failed`, `self.attempt`
- Raises: `PlanFailure` (The failure `attempt` reports, if the plan did not succeed.); `PlanNotCompiled` (If no plan was compiled.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 5, dynamic: 1, tests: 12)
- Overrides: `cramph.executor.Executor.execute`
- Cross-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:226 (reliability_experiment)`, `experiments/src/experiments/querying.py:267 (build_plan)`, `experiments/src/experiments/sage_10k/sage10k_demo.py:67 (run_demo)`
- Intra-package callers: `coraplex/demos/coraplex_real_tracy/demo.py:226 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:63 (RvizRunner.run)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:245 (run)`, `coraplex/src/coraplex/plans/underspecified.py:522 (ActionTrial.succeeds)`, `coraplex/src/coraplex/training_environments/training_environment.py:156 (TrainingEnvironment.generate_episode)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:222 (perform_in_physics_until_it_fails)`, `test/coraplex_test/test_plan/test_plan_execution.py:237 (test_a_plan_that_stops_approaching_its_goal_is_given_up_on)`, `test/coraplex_test/test_plan/test_plan_execution.py:253 (test_a_plan_given_up_on_keeps_the_stalled_tasks_in_its_stored_history)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:347 (test_a_simulated_stretch_arrives_driving_with_its_differential_drive)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:372 (test_a_simulated_stretch_drives_differentially_to_a_pose_chosen_while_running)` (+7 more)

#### `PlanExecutor.attempt`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L325-L363`](../../../../../../coraplex/src/coraplex/plans/executors.py#L325-L363) (39 LOC)

```python
def attempt(self) -> PlanOutcome
```

**Explanation:** Executes the compiled statechart via `_run()` (raising `PlanNotCompiled` if `self.statechart is None`) and returns a `PlanOutcome` instead of raising recoverable execution failures. It catches GiskardPy/QP exceptions (`NoProgressError`, `CollisionViolatedError`, `InfeasibleException`) and wraps them via `PlanOutcome.failed_by` into `MotionMadeNoProgress`, `MotionViolatedCollisionAvoidance` (enriched with moving DoFs from `self.context.world`), and `MotionWasInfeasible`, passes through direct `PlanFailure` instances, and otherwise inspects terminal node states via `_failure_of_plan()`. Used by live sessions (`robocasa_session.py`) and `execute()`.

**Contract (Docstring):** Run the compiled plan until it ended, and report how.

**Returns:** `PlanOutcome` — The outcome, holding why the plan failed if it did: `MotionMadeNoProgress` when the plan stopped approaching its goal, `MotionViolatedCollisionAvoidance` when it brought bodies closer to each other than collision avoidance allows, `MotionWasInfeasible` when the controller found no motion satisfying every constraint at once, `MotionExceededSimulationTimeLimit` when a simulated plan ran longer than `SimulatedPlanExecutor.simulation_time_limit`, `CandidateLimitReached` or `EmptyUnderspecified` when an underspecified action ran out of actions to try, and `MotionDidNotFinish` otherwise.

**Implementation Details:**
- Key calls: `PlanOutcome`, `self._failure_of_plan`, `self._run`, `PlanOutcome.failed_by`, `MotionMadeNoProgress`, `MotionViolatedCollisionAvoidance.from_violation_in_world`, `MotionWasInfeasible`, `PlanNotCompiled`
- Raises: `PlanNotCompiled` (If no plan was compiled.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:61 (run)`
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:323 (PlanExecutor.execute)`
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:419 (test_an_attempted_plan_that_succeeds_reports_no_failure)`, `test/coraplex_test/test_plan/test_plan_execution.py:440 (test_an_attempted_plan_that_fails_reports_its_failure_instead_of_raising_it)`, `test/coraplex_test/test_plan/test_plan_execution.py:456 (test_an_attempted_plan_that_outlasts_the_simulation_time_limit_reports_it)`

#### `PlanExecutor._run`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L366-L370`](../../../../../../coraplex/src/coraplex/plans/executors.py#L366-L370) (5 LOC)

```python
@abstractmethod
def _run(self) -> None
```

**Explanation:** Run the compiled plan until it ended, leaving every node in the life cycle state
it ended in.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.executors.SimulatedPlanExecutor._run`, `coraplex.plans.executors.RealRobotPlanExecutor._run`
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:344 (PlanExecutor.attempt)`

#### `PlanExecutor.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L372-L376`](../../../../../../coraplex/src/coraplex/plans/executors.py#L372-L376) (5 LOC)

```python
def close(self) -> None
```

**Explanation:** Lifecycle cleanup hook intended to release external resources acquired by an executor once no further plans will be run on it. The base implementation is a no-op, while `RealRobotPlanExecutor.close` overrides it to close and clear its lazy `GiskardClientExecutor` ROS connection; called by session templates such as `robocasa_session.py`.

**Contract (Docstring):** Release what this executor acquired to run its plans, once no further plan is
run with it.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.executors.RealRobotPlanExecutor.close`
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:62 (run)`
- Intra-package callers: `coraplex/demos/coraplex_real_tracy/demo.py:228 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:64 (RvizRunner.run)`

#### `PlanExecutor._plan_failed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L378-L387`](../../../../../../coraplex/src/coraplex/plans/executors.py#L378-L387) (10 LOC)

```python
def _plan_failed(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether a plan node ended without succeeding, so the plan no longer can succeed.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:395 (PlanExecutor._failure_of_plan)`, `coraplex/src/coraplex/plans/executors.py:538 (SimulatedPlanExecutor._is_over)`

#### `PlanExecutor._failure_of_plan`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L389-L410`](../../../../../../coraplex/src/coraplex/plans/executors.py#L389-L410) (22 LOC)

```python
def _failure_of_plan(self) -> PlanFailure | None
```

**Explanation:** Implementation defined in source.

**Returns:** `PlanFailure | None` — Why the plan failed: the `_candidate_shortage` that made it fail if there is one, a `MotionDidNotFinish` naming the nodes that did not succeed otherwise; `None` if the plan did not fail.

**Implementation Details:**
- Key calls: `logger.error`, `motion_did_not_finish.error_message`, `MotionDidNotFinish`, `isinstance`, `self._candidate_shortage`, `self._plan_failed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:363 (PlanExecutor.attempt)`

#### `PlanExecutor._candidate_shortage`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L412-L426`](../../../../../../coraplex/src/coraplex/plans/executors.py#L412-L426) (15 LOC)

```python
def _candidate_shortage(self) -> EmptyUnderspecified | None
```

**Explanation:** Implementation defined in source.

**Returns:** `EmptyUnderspecified | None` — A `CandidateLimitReached` if a statement node tried as many actions as it may, an `EmptyUnderspecified` if one ran out of actions to try, `None` if none did.

**Implementation Details:**
- Key calls: `self.statechart.get_nodes_by_type`, `CandidateLimitReached`, `EmptyUnderspecified`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:397 (PlanExecutor._failure_of_plan)`

### Class `SimulatedPlanExecutor`

**Source:** [`coraplex/src/coraplex/plans/executors.py:L430-L543`](../../../../../../coraplex/src/coraplex/plans/executors.py#L430-L543) | **Bases:** `PlanExecutor`, `StatechartExecutor`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Ticks the plan's statechart in a simulated world, driving the robot's motions with
the `giskardpy.motion_control.MotionControl` among its `extensions`,
which is added with the controller of `create_qp_controller_config` unless one
is given.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulation_time_per_action` | `timedelta` | `field(default=timedelta(seconds=40), kw_only=True)` | The simulated time every action of the plan adds to `simulation_time_limit`. |
| `simulation_time_limit` | `timedelta` | `field(init=False)` | The simulated time after which the plan is given up on, however it is progressing:  `simulation_time_per_action` for every action in the statechart, and at least once. Counted again whenever nodes join the statechart. |

#### `SimulatedPlanExecutor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L453-L455`](../../../../../../coraplex/src/coraplex/plans/executors.py#L453-L455) (3 LOC)

```python
def __post_init__(self) -> None
```

**Explanation (Inherited from `coraplex.plans.executors.PlanExecutor.__post_init__`):** Extends `cramph.executor.Executor.__post_init__` by giving the context
`child_chooser`, and by putting `adaptations` before the
transformations of the context's own
`coraplex.plans.plan_transformation.PlanRewriting`.

Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.simulation_time_limit`
- Key calls: `super().__post_init__`, `super`
- Raises: `DebuggingWithoutRosNode` (If `debug` is set without a `ros_node`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.executors.PlanExecutor.__post_init__`, `cramph.executor.Executor.__post_init__`, `cramph.executor.StatechartExecutor.__post_init__`
- Overridden by: `coraplex.plans.executors.PhysicallySimulatedPlanExecutor.__post_init__`
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:610 (PhysicallySimulatedPlanExecutor.__post_init__)`

#### `SimulatedPlanExecutor.default_executor_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L457-L466`](../../../../../../coraplex/src/coraplex/plans/executors.py#L457-L466) (10 LOC)

```python
def default_executor_extensions(self) -> list[ExecutorExtension]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ExecutorExtension]` — The ROS node access, the motion control driving the simulated robot, and the recording of where each run found what it moves.

**Implementation Details:**
- Key calls: `RosNodeAccess`, `MotionControl`, `self.create_qp_controller_config`, `RunStartPositionRecording`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Executor.default_executor_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.executors.PlanExecutor.default_executor_extensions`, `cramph.executor.Executor.default_executor_extensions`, `cramph.executor.StatechartExecutor.default_executor_extensions`

#### `SimulatedPlanExecutor.create_qp_controller_config`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L469-L473`](../../../../../../coraplex/src/coraplex/plans/executors.py#L469-L473) (5 LOC)

```python
@abstractmethod
def create_qp_controller_config(self) -> QPControllerConfig
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `QPControllerConfig` — A new configuration of the controller driving the robot's motions, suited to how the world is simulated.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.executors.KinematicallySimulatedPlanExecutor.create_qp_controller_config`, `coraplex.plans.executors.PhysicallySimulatedPlanExecutor.create_qp_controller_config`
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:464 (SimulatedPlanExecutor.default_executor_extensions)`

#### `SimulatedPlanExecutor.compile`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L475-L481`](../../../../../../coraplex/src/coraplex/plans/executors.py#L475-L481) (7 LOC)

```python
def compile(self, *, statechart: Statechart) -> None
```

**Explanation:** Extends `PlanExecutor.compile` by running preparation and statechart compilation via `super().compile(statechart=statechart)` and then calling `_count_simulation_time_limit()` to scale `self.simulation_time_limit` to `simulation_time_per_action * max(1, action_count)`. This ensures simulated plans get a dynamic upper time bound proportional to the number of `Action` nodes present in the chart and is invoked cross-package across `experiments` and live-session runners.

**Contract (Docstring):** Differs from `PlanExecutor.compile` in also counting
`simulation_time_limit`.

**Parameters:**
- `statechart`: `Statechart` — The statechart holding the plan, built in `context`.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._count_simulation_time_limit`, `super().compile`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 3, dynamic: 0, tests: 3)
- Overrides: `coraplex.plans.executors.PlanExecutor.compile`, `cramph.executor.Executor.compile`, `cramph.executor.StatechartExecutor.compile`
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:60 (run)`, `experiments/src/experiments/ormatic_experiments/reliability.py:225 (reliability_experiment)`, `experiments/src/experiments/querying.py:266 (build_plan)`, `experiments/src/experiments/sage_10k/sage10k_demo.py:66 (run_demo)`
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:58 (RvizRunner.run)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:242 (run)`, `coraplex/src/coraplex/training_environments/training_environment.py:155 (TrainingEnvironment.generate_episode)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:220 (perform_in_physics_until_it_fails)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:774 (stretch_reaching_milk_from)`, `test/plan_running.py:188 (perform_in_physics)`

#### `SimulatedPlanExecutor.after_recompile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L483-L489`](../../../../../../coraplex/src/coraplex/plans/executors.py#L483-L489) (7 LOC)

```python
def after_recompile(self) -> None
```

**Explanation:** Differs from `cramph.executor.StatechartExecutor.after_recompile` in also
counting `simulation_time_limit` again, since nodes joined.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._count_simulation_time_limit`, `super().after_recompile`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.StatechartExecutor.after_recompile, cramph.compiler.RecompileCallback.after_recompile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.executor.StatechartExecutor.after_recompile`, `cramph.compiler.RecompileCallback.after_recompile`
- Test references: `test/coraplex_test/test_optional_visualization.py:134 (test_a_recompile_does_not_restart_the_visualization)`

#### `SimulatedPlanExecutor._count_simulation_time_limit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L491-L496`](../../../../../../coraplex/src/coraplex/plans/executors.py#L491-L496) (6 LOC)

```python
def _count_simulation_time_limit(self) -> None
```

**Explanation:** Set `simulation_time_limit` from the actions the statechart holds now.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.simulation_time_limit`
- Key calls: `max`, `len`, `self.statechart.get_nodes_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:481 (SimulatedPlanExecutor.compile)`, `coraplex/src/coraplex/plans/executors.py:489 (SimulatedPlanExecutor.after_recompile)`

#### `SimulatedPlanExecutor._run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L498-L529`](../../../../../../coraplex/src/coraplex/plans/executors.py#L498-L529) (32 LOC)

```python
def _run(self) -> None
```

**Explanation:** Drives the main simulation tick loop while `not self._is_over()`: on each iteration it checks `timedelta(seconds=self.time) >= self.simulation_time_limit` (raising `MotionExceededSimulationTimeLimit` if exceeded), calls `self.tick()`, and waits via `self.pacer.sleep()`. Once the loop finishes, it zeroes velocity, acceleration, and jerk on `self.context.world` through `MotionControl.set_velocity_acceleration_jerk_to_zero`, notifies state change, and waits for `self.pacer.wait_for_standstill()`; in a `finally` block it unconditionally zeroes derivatives again and calls `self.finish_run()`.

**Contract (Docstring):** Tick the statechart until it or the plan ended, waiting for `pacer` after
every tick and, once it ended, until the world caught up with the last command.

The statechart's own stall monitor decides when a plan is hopeless;
`simulation_time_limit` only cuts off a plan that keeps creeping for
longer than the actions it holds are given.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._is_over`, `timedelta`, `MotionExceededSimulationTimeLimit`, `self.tick`, `self.pacer.sleep`, `MotionControl.set_velocity_acceleration_jerk_to_zero`, `self.context.world.notify_state_change`, `self.pacer.wait_for_standstill`, `self.finish_run`
- Raises: `MotionExceededSimulationTimeLimit` (When the plan runs for longer than `simulation_time_limit`.); `NoProgressError` (When the plan stops approaching its goal.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.executors.PlanExecutor._run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.executors.PlanExecutor._run`

#### `SimulatedPlanExecutor._is_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L531-L543`](../../../../../../coraplex/src/coraplex/plans/executors.py#L531-L543) (13 LOC)

```python
def _is_over(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the statechart ended, every plan node succeeded or the plan failed.

**Implementation Details:**
- Key calls: `self.statechart.is_ended`, `self._plan_failed`, `all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:512 (SimulatedPlanExecutor._run)`

### Class `KinematicallySimulatedPlanExecutor`

**Source:** [`coraplex/src/coraplex/plans/executors.py:L547-L562`](../../../../../../coraplex/src/coraplex/plans/executors.py#L547-L562) | **Bases:** `SimulatedPlanExecutor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 39 prod, 37 test

Ticks the plan's statechart in a world whose state follows every command exactly,
with no physics in between.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plan_adaptations` | `list[PlanTransformation]` | `field(default_factory=lambda: [WriteTheOdometryInsteadOfCommandingAPose(), KeepStretchInFrontOfTheContainerItCloses()], kw_only=True)` |  |

#### `KinematicallySimulatedPlanExecutor.create_qp_controller_config`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L561-L562`](../../../../../../coraplex/src/coraplex/plans/executors.py#L561-L562) (2 LOC)

```python
def create_qp_controller_config(self) -> QPControllerConfig
```

**Explanation:** Implementation defined in source.

**Returns:** `QPControllerConfig` — A new configuration of the controller driving the robot's motions, suited to how the world is simulated.

**Implementation Details:**
- Key calls: `QPControllerConfig.create_with_fast_simulation_defaults`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.executors.SimulatedPlanExecutor.create_qp_controller_config) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.executors.SimulatedPlanExecutor.create_qp_controller_config`

### Class `PhysicallySimulatedPlanExecutor`

**Source:** [`coraplex/src/coraplex/plans/executors.py:L566-L626`](../../../../../../coraplex/src/coraplex/plans/executors.py#L566-L626) | **Bases:** `SimulatedPlanExecutor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 11 test

Ticks the plan's statechart against a physically simulated world, whose servos take
every command as their set point while the physics advances one control period
between two ticks.

An object is held by friction alone, so a grasp that misses drops it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulation` | `MujocoSim` | `field(kw_only=True)` | The physically simulated world the plan is performed in; it has to be started with `semantic_digital_twin.adapters.multi_sim.MujocoSim.start_stepped_simulation` already. |
| `pacer` | `SteppedSimulationPacer` | `field(init=False)` | Steps `simulation` one control period after every tick. |
| `plan_adaptations` | `list[PlanTransformation]` | `field(default_factory=lambda: [LetContactCarryTheBodies()], kw_only=True)` | The plan transformations adapting every plan to being performed in physics.  Unless one is given, a `coraplex.robot_plans.plan_transformations.CloseFingersToObjectWidth` is put first that squeezes by the `semantic_digital_twin.robots.robot_part_mixins.HasTwoFingers.squeeze` of the robot's two-finger grippers. |

#### `PhysicallySimulatedPlanExecutor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L600-L610`](../../../../../../coraplex/src/coraplex/plans/executors.py#L600-L610) (11 LOC)

```python
def __post_init__(self) -> None
```

**Explanation (Inherited from `coraplex.plans.executors.PlanExecutor.__post_init__`):** Extends `cramph.executor.Executor.__post_init__` by giving the context
`child_chooser`, and by putting `adaptations` before the
transformations of the context's own
`coraplex.plans.plan_transformation.PlanRewriting`.

Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.pacer`, `self.plan_adaptations`
- Key calls: `super().__post_init__`, `super`, `any`, `isinstance`, `CloseFingersToObjectWidth`, `self._squeeze_of_the_grippers`, `SteppedSimulationPacer`
- Raises: `DebuggingWithoutRosNode` (If `debug` is set without a `ros_node`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.executors.SimulatedPlanExecutor.__post_init__, coraplex.plans.executors.PlanExecutor.__post_init__, cramph.executor.Executor.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.executors.SimulatedPlanExecutor.__post_init__`, `coraplex.plans.executors.PlanExecutor.__post_init__`, `cramph.executor.Executor.__post_init__`, `cramph.executor.StatechartExecutor.__post_init__`

#### `PhysicallySimulatedPlanExecutor._squeeze_of_the_grippers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L612-L623`](../../../../../../coraplex/src/coraplex/plans/executors.py#L612-L623) (12 LOC)

```python
def _squeeze_of_the_grippers(self) -> float
```

**Explanation:** Implementation defined in source.

**Returns:** `float` — The squeeze the two-finger grippers of the robot in `context` name, or the default one where it has none.

**Implementation Details:**
- Key calls: `isinstance`, `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:607 (PhysicallySimulatedPlanExecutor.__post_init__)`

#### `PhysicallySimulatedPlanExecutor.create_qp_controller_config`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L625-L626`](../../../../../../coraplex/src/coraplex/plans/executors.py#L625-L626) (2 LOC)

```python
def create_qp_controller_config(self) -> QPControllerConfig
```

**Explanation:** Implementation defined in source.

**Returns:** `QPControllerConfig` — A new configuration of the controller driving the robot's motions, suited to how the world is simulated.

**Implementation Details:**
- Key calls: `QPControllerConfig.create_with_physical_simulation_defaults`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.executors.SimulatedPlanExecutor.create_qp_controller_config) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.executors.SimulatedPlanExecutor.create_qp_controller_config`

### Class `RealRobotPlanExecutor`

**Source:** [`coraplex/src/coraplex/plans/executors.py:L630-L680`](../../../../../../coraplex/src/coraplex/plans/executors.py#L630-L680) | **Bases:** `PlanExecutor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 16 test

Sends the plan's statechart to Giskard, grounding every underspecified action
Giskard reaches against the world as it is then.

Giskard compiles the statechart once it receives it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_giskard` | `GiskardClientExecutor \| None` | `field(default=None, init=False, repr=False)` | The connection to Giskard every plan is sent through, None until the first plan runs. |
| `plan_adaptations` | `list[PlanTransformation]` | `field(default_factory=lambda: [DriveRobotiqGrippersThroughTheirActionServers(), CloseFingersToObjectWidth(), DetectWithRoboKudo()], kw_only=True)` |  |

#### `RealRobotPlanExecutor.compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L653-L659`](../../../../../../coraplex/src/coraplex/plans/executors.py#L653-L659) (7 LOC)

```python
def compile(self, *, statechart: Statechart) -> None
```

**Explanation:** Does what `PlanExecutor.compile` does, then tells every extension that the
statechart is compiled.

**Parameters:**
- `statechart`: `Statechart` — The statechart holding the plan, built in `context`.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._notify_compiled`, `super().compile`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.executors.PlanExecutor.compile, cramph.executor.Executor.compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `coraplex.plans.executors.PlanExecutor.compile`, `cramph.executor.Executor.compile`
- Test references: `test/coraplex_test/test_optional_visualization.py:162 (test_a_plan_run_on_the_real_robot_is_shown_once_compiled)`, `test/experiments_test/real_stretch_demo_test/test_carry_process_boundary.py:65 (test_a_carry_runs_against_a_controller_in_another_process)`, `test/experiments_test/real_stretch_demo_test/test_collision_avoidance_process_boundary.py:42 (test_a_plan_avoiding_collisions_runs_against_a_controller_in_another_process)`

#### `RealRobotPlanExecutor._run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L661-L674`](../../../../../../coraplex/src/coraplex/plans/executors.py#L661-L674) (14 LOC)

```python
def _run(self) -> None
```

**Explanation:** Send the statechart to Giskard and wait until it ended there, then tell every
extension that the run stopped.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._giskard`
- Key calls: `self._giskard.compile`, `self._giskard.execute`, `self.finish_run`, `GiskardClientExecutor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.executors.PlanExecutor._run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.executors.PlanExecutor._run`

#### `RealRobotPlanExecutor.close`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/executors.py:L676-L680`](../../../../../../coraplex/src/coraplex/plans/executors.py#L676-L680) (5 LOC)

```python
def close(self) -> None
```

**Explanation (Inherited from `coraplex.plans.executors.PlanExecutor.close`):** Release what this executor acquired to run its plans, once no further plan is
run with it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._giskard`
- Key calls: `self._giskard.close`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.executors.PlanExecutor.close) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `coraplex.plans.executors.PlanExecutor.close`
- Test references: `test/experiments_test/real_stretch_demo_test/test_carry_process_boundary.py:67 (test_a_carry_runs_against_a_controller_in_another_process)`, `test/experiments_test/real_stretch_demo_test/test_collision_avoidance_process_boundary.py:44 (test_a_plan_avoiding_collisions_runs_against_a_controller_in_another_process)`
