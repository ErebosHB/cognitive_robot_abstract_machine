[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.context`

- **Source:** [`cramph/src/cramph/context.py`](../../../../../cramph/src/cramph/context.py) (210 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 2 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Defines `StatechartContext` and the `ContextExtension` base class that carry shared execution state across every node in a `Statechart`. Holds the `semantic_digital_twin` `World`, optional fixed `tick_duration`, optional `Framework` ownership scope, symbolic `tick_variable` and `FloatVariableData` storage, and a typed extension registry (`add_extension`, `ensure_extension`, `get_extension`, `require_extension`, `with_extensions`) with lifecycle `cleanup()`. Cross-package frameworks (`giskardpy`, `coraplex`, `robokudo`, `segmind`) attach domain services such as QP solvers, collision scenes, perception pipelines, and child choosers as `ContextExtension` subclasses.

> **Module docstring:** The context the nodes of a statechart are built and ticked in, and the extensions
frameworks add to it.

## Contents

- **Classes:** [`ContextExtension`](#class-contextextension) (1 methods), [`StatechartContext`](#class-statechartcontext) (9 methods)

## Classes

### Class `ContextExtension`

**Source:** [`cramph/src/cramph/context.py:L29-L44`](../../../../../cramph/src/cramph/context.py#L29-L44) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

Data or a service that the nodes of a statechart read from their
`StatechartContext`, on top of what every statechart has.

A node names the extensions it reads in
`cramph.node.StatechartNode.required_context_extensions`, and those it reads
only while it expands in
`cramph.node.CompositeNode.context_extensions_required_to_expand`.

#### `ContextExtension.cleanup`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/context.py:L40-L44`](../../../../../cramph/src/cramph/context.py#L40-L44) (5 LOC)

```python
def cleanup(self) -> None
```

**Explanation:** Releases what the extension acquired while the statechart was running.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overridden by: `cramph.composites.ChildChooserAccess.cleanup`, `giskardpy.motion_statechart.context.MotionControlContext.cleanup`
- Polymorphic/dynamic production references: `cramph/src/cramph/composites.py:1063 (ChildChooserAccess.cleanup)`, `cramph/src/cramph/context.py:210 (StatechartContext.cleanup)`, `cramph/src/cramph/statechart.py:1044 (Statechart.cleanup_nodes)`

### Class `StatechartContext`

**Source:** [`cramph/src/cramph/context.py:L54-L210`](../../../../../cramph/src/cramph/context.py#L54-L210) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

Context handed to every node of a statechart while it is built and ticked.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world in which the statechart is executed. |
| `tick_duration` | `float \| None` | `None` | How many seconds one tick stands for, None if ticks do not stand for a fixed time. |
| `framework` | `Framework \| None` | `None` | The framework the statecharts of this context run in, None if they run every node in this process.  A framework it names changes the children only of the composite nodes it owns, see `cramph.node.CompositeNode.structure_owner`. |
| `tick_variable` | `FloatVariable` | `field(init=False)` | Auxiliary variable counting the ticks, can be used by nodes to implement time- dependent actions. |
| `float_variable_data` | `FloatVariableData` | `field(default_factory=FloatVariableData)` | Data structure used to store auxiliary variables. |
| `extensions` | `dict[type[ContextExtension], ContextExtension]` | `field(default_factory=dict, repr=False, init=False)` | The extensions of this context, each under its own type.  Executor extensions add the context extensions they need when an executor is created, see `cramph.executor.ExecutorExtension.extend_context`. |

#### `StatechartContext.with_extensions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/context.py:L100-L114`](../../../../../cramph/src/cramph/context.py#L100-L114) (15 LOC)

```python
@classmethod
def with_extensions(cls, *, world: World, extensions: list[ContextExtension]) -> Self
```

**Explanation:** Convenience factory classmethod that creates a `StatechartContext(world=world)` and registers every `ContextExtension` in `extensions` via `add_extension`, raising `DuplicateContextExtensionError` if two extensions share the exact same type. Widely used across `coraplex` demos, live sessions, and tests to assemble contexts in one call.

**Parameters:**
- `world`: `World` — The world in which the statechart is executed.
- `extensions`: `list[ContextExtension]` — The extensions the new context holds.

**Returns:** `Self` — A new context in `world` holding `extensions`, see `add_extension`.

**Implementation Details:**
- Key calls: `context.add_extension`, `cls`
- Raises: `DuplicateContextExtensionError` (If two of `extensions` are of the same type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (17 sites) (cross-pkg: 17, intra-pkg: 0, dynamic: 0, tests: 16)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:53 (run)`, `coraplex/demos/coraplex_real_tracy/demo.py:162 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py:87 (MujocoRunner.run)`, `coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:99 (RealRunner.run)`, `coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:53 (RvizRunner.run)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:236 (run)` (+11 more)
- Test references: `test/coraplex_test/conftest.py:326 (physically_simulated_executor)`, `test/coraplex_test/test_dataclasses/test_context_extensions.py:29 (test_debug_requires_a_ros_node)`, `test/coraplex_test/test_optional_visualization.py:298 (test_a_debugging_action_trial_is_shown_apart_from_the_world_it_copies)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:215 (perform_in_physics_until_it_fails)`, `test/coraplex_test/test_plan/test_garmi_franka_grippers.py:45 (real_garmi_executor)` (+11 more)

#### `StatechartContext.set_tick_duration`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/context.py:L116-L129`](../../../../../cramph/src/cramph/context.py#L116-L129) (14 LOC)

```python
def set_tick_duration(self, *, tick_duration: float) -> None
```

**Explanation:** Configures `self.tick_duration` (seconds per tick) once known by an executor or simulator. Raises `ConflictingTickDurationError` if a different non-`None` duration was already set, guaranteeing consistent time semantics across all nodes and extensions sharing the context.

**Contract (Docstring):** Sets how many seconds one tick stands for.

**Parameters:**
- `tick_duration`: `float` — How many seconds one tick stands for.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.tick_duration`
- Key calls: `ConflictingTickDurationError`
- Raises: `ConflictingTickDurationError` (If the context already knows a different tick duration.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:75 (MotionControl.extend_context)`
- Test references: `test/cramph_test/test_statechart/test_context.py:204 (test_a_context_without_a_tick_duration_takes_the_one_set)`, `test/cramph_test/test_statechart/test_context.py:214 (test_setting_the_tick_duration_a_context_already_has_keeps_it)`, `test/cramph_test/test_statechart/test_context.py:225 (test_setting_a_different_tick_duration_is_rejected)`, `test/cramph_test/test_statechart/test_statechart_executor.py:332 (ExtensionSettingTheTickDuration.extend_context)`

#### `StatechartContext.require_tick_duration`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/context.py:L131-L138`](../../../../../cramph/src/cramph/context.py#L131-L138) (8 LOC)

```python
def require_tick_duration(self) -> float
```

**Explanation:** Returns `self.tick_duration` when configured, or raises `TickDurationUnknownError` if `tick_duration` is `None`. Used by time-based monitors (such as `TimeMonitor`), executors, and downstream velocity/trajectory components that require a concrete step period.

**Returns:** `float` — How many seconds one tick stands for.

**Implementation Details:**
- Key calls: `TickDurationUnknownError`
- Raises: `TickDurationUnknownError` (If `tick_duration` is not known.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 6, dynamic: 0, tests: 11)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:290 (DebugExpressionPublishing.after_tick)`
- Intra-package callers: `cramph/src/cramph/executor.py:47 (Pacer.pace_ticks_of)`, `cramph/src/cramph/executor.py:452 (StatechartExecutor.time)`, `cramph/src/cramph/monitors.py:137 (CountSimulationTimeSeconds._reached_target)`, `cramph/src/cramph/node.py:1900 (StatechartNode.start_time)`, `cramph/src/cramph/node.py:1912 (StatechartNode.end_time)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:107 (HistoryGanttChartPlotter.x_width_per_tick)`
- Test references: `test/cramph_test/test_statechart/test_context.py:206 (test_a_context_without_a_tick_duration_takes_the_one_set)`, `test/cramph_test/test_statechart/test_context.py:212 (test_setting_the_tick_duration_a_context_already_has_keeps_it)`, `test/cramph_test/test_statechart/test_context.py:216 (test_setting_the_tick_duration_a_context_already_has_keeps_it)`, `test/cramph_test/test_statechart/test_context.py:222 (test_setting_a_different_tick_duration_is_rejected)`, `test/cramph_test/test_statechart/test_context.py:227 (test_setting_a_different_tick_duration_is_rejected)` (+6 more)

#### `StatechartContext.tick_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/context.py:L141-L146`](../../../../../cramph/src/cramph/context.py#L141-L146) (6 LOC)

```python
@property
def tick_count(self) -> int
```

**Explanation:** Reads and returns the current integer tick counter from `self.float_variable_data.get_value(variable=self.tick_variable)`. Provides both Python code and symbolic expressions with a synchronized tick index starting at 0 before the first tick.

**Returns:** `int` — The number of ticks run since the statechart started, as held by `tick_variable`.

**Implementation Details:**
- Key calls: `int`, `self.float_variable_data.get_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 6, tests: 15)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:533 (ActionTrial.succeeds)`
- Intra-package callers: `cramph/src/cramph/executor.py:459 (StatechartExecutor.tick_count)`, `cramph/src/cramph/statechart.py:892 (Statechart.tick)`, `cramph/src/cramph/statechart.py:1006 (Statechart._end_if_cancelled)`
- Test references: `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:193 (test_x_axis_units_ticks_vs_seconds)`, `test/cramph_test/test_statechart/test_holding_still.py:82 (ChooserNotingTheTick.choose_child)`, `test/cramph_test/test_statechart/test_holding_still.py:151 (test_the_statechart_keeps_ticking_while_the_extensions_come_to_rest)`, `test/cramph_test/test_statechart/test_reported_node_states.py:47 (ObserverRecordingTicks.on_state_change)`, `test/cramph_test/test_statechart/test_reported_node_states.py:88 (ServerAndCopy.report)` (+10 more)

#### `StatechartContext.require_extension`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/context.py:L148-L159`](../../../../../cramph/src/cramph/context.py#L148-L159) (12 LOC)

```python
def require_extension(self, *, extension_type: type[GenericContextExtension]) -> GenericContextExtension
```

**Explanation:** Looks up a `ContextExtension` matching `extension_type` via `get_extension` and raises `MissingContextExtensionError` if none is registered. The primary cross-package dependency-injection accessor used by nodes, executors, and demos across `coraplex`, `giskardpy`, and `cramph`.

**Parameters:**
- `extension_type`: `type[GenericContextExtension]` — The type of the requested extension.

**Returns:** `GenericContextExtension` — The extension `get_extension` finds for `extension_type`.

**Implementation Details:**
- Key calls: `MissingContextExtensionError`, `self.get_extension`
- Raises: `MissingContextExtensionError` (If there is none.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (34 sites) (cross-pkg: 34, intra-pkg: 2, dynamic: 0, tests: 47)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:349 (BulletWorldDemonstration.build_statechart)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:444 (FailureHandlingDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:345 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:202 (MilkTransportDemonstration.build_statechart)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:456 (ShapeSortingPlan.build)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:163 (build_statechart)` (+28 more)
- Intra-package callers: `cramph/src/cramph/composites.py:1227 (CompositeNodeChoosingItsChild.choose_child)`, `cramph/src/cramph/run_start_positions.py:131 (RunStartPositionRecording._record_started_runs)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:617 (_child_chooser_of)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:859 (test_a_trial_publishes_its_copy_while_debugging)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:880 (test_a_trial_publishes_its_copy_apart_from_the_world_it_copies)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:904 (test_a_trial_copy_is_drawn_see_through)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1041 (test_a_trial_stops_publishing_its_copy_once_the_candidate_has_run)` (+42 more)

#### `StatechartContext.get_extension`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/context.py:L161-L180`](../../../../../cramph/src/cramph/context.py#L161-L180) (20 LOC)

```python
def get_extension(self, *, extension_type: type[GenericContextExtension]) -> GenericContextExtension | None
```

**Explanation:** Searches `self.extensions.values()` for any registered extension satisfying `isinstance(extension, extension_type)`, supporting subtype lookup. Returns the sole matching extension, `None` if absent, or raises `AmbiguousContextExtensionError` if multiple registered extensions match the requested base type.

**Parameters:**
- `extension_type`: `type[GenericContextExtension]` — The type of the requested extension.

**Returns:** `GenericContextExtension | None` — The extension that is an instance of `extension_type`, or None if there is none.

**Implementation Details:**
- Key calls: `len`, `AmbiguousContextExtensionError`, `self.extensions.values`, `isinstance`
- Raises: `AmbiguousContextExtensionError` (If several extensions are instances of `extension_type`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 2, dynamic: 1, tests: 6)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:218 (PlanExecutor.__post_init__)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:122 (FailureDiagnoser.from_statechart)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:136 (FailureDiagnoser.from_statechart)`, `coraplex/src/coraplex/plans/plan_transformation.py:355 (RecoveryByInsertion.recover)`, `coraplex/src/coraplex/plans/underspecified.py:125 (CandidateHandOver.prepare_chosen_child)`, `coraplex/src/coraplex/robot_plans/actions/base.py:173 (Action.expand)` (+1 more)
- Intra-package callers: `cramph/src/cramph/context.py:156 (StatechartContext.require_extension)`, `cramph/src/cramph/statechart.py:847 (Statechart.check_context_holds)`
- Test references: `test/cramph_test/test_statechart/test_context.py:62 (test_get_extension_returns_none_when_nothing_is_registered)`, `test/cramph_test/test_statechart/test_context.py:74 (test_get_extension_returns_the_registered_extension)`, `test/cramph_test/test_statechart/test_context.py:133 (test_an_extension_is_found_by_the_type_it_specializes)`, `test/cramph_test/test_statechart/test_context.py:150 (test_an_extension_is_not_found_by_a_type_specializing_it)`, `test/cramph_test/test_statechart/test_context.py:168 (test_two_extensions_specializing_the_requested_type_are_ambiguous)` (+1 more)

#### `StatechartContext.add_extension`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/context.py:L182-L191`](../../../../../cramph/src/cramph/context.py#L182-L191) (10 LOC)

```python
def add_extension(self, *, extension: ContextExtension) -> None
```

**Explanation:** Registers `extension` in `self.extensions` keyed by its exact concrete class `type(extension)`. Raises `DuplicateContextExtensionError` if an instance of that exact type is already registered in the context.

**Parameters:**
- `extension`: `ContextExtension` — The extension to add under its own type.

**Returns:** `None`

**Implementation Details:**
- Key calls: `DuplicateContextExtensionError`, `type`
- Raises: `DuplicateContextExtensionError` (If this context already holds an extension of that very type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 1, tests: 43)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:215 (PlanExecutor.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/giskard.py:298 (Giskard.receive_child_choices)`, `giskardpy/src/giskardpy/motion_control.py:70 (MotionControl.extend_context)`
- Test references: `test/coraplex_test/test_perception.py:793 (build_perception_task)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:180 (_run_repeated_until_decided)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:207 (_run_choosing_node)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:277 (test_a_node_that_is_not_running_is_not_asked)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:298 (test_choosing_keeps_the_state_and_history_of_the_nodes_already_there)` (+38 more)

#### `StatechartContext.ensure_extension`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/context.py:L193-L202`](../../../../../cramph/src/cramph/context.py#L193-L202) (10 LOC)

```python
def ensure_extension(self, *, extension: GenericContextExtension) -> GenericContextExtension
```

**Explanation:** Idempotently registers `extension` under `type(extension)` via `dict.setdefault`, returning either the pre-existing extension of that exact type or the newly stored one. Used by executor extensions and setup hooks that share a default context extension without overwriting a caller-supplied instance.

**Contract (Docstring):** Adds `extension` unless this context already holds one of its very type.

**Parameters:**
- `extension`: `GenericContextExtension` — The extension to add if none of its type is there.

**Returns:** `GenericContextExtension` — The extension of that type this context holds afterwards.

**Implementation Details:**
- Key calls: `self.extensions.setdefault`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/ros_context.py:77 (RosNodeAccess.extend_context)`, `segmind/src/segmind/episode_segmenter.py:41 (EpisodeSegmentation.extend_context)`
- Intra-package callers: `cramph/src/cramph/executor.py:330 (Executor.__post_init__)`, `cramph/src/cramph/run_start_positions.py:93 (RunStartPositionRecording.extend_context)`
- Test references: `test/cramph_test/test_statechart/test_context.py:179 (test_ensuring_an_extension_adds_it_when_none_is_registered)`, `test/cramph_test/test_statechart/test_context.py:193 (test_ensuring_an_extension_keeps_the_registered_one)`

#### `StatechartContext.cleanup`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/context.py:L204-L210`](../../../../../cramph/src/cramph/context.py#L204-L210) (7 LOC)

```python
def cleanup(self) -> None
```

**Explanation:** Releases what the context and its extensions acquired while the statechart was
running.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.extensions.values`, `extension.cleanup`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 7)
- Intra-package callers: `cramph/src/cramph/executor.py:557 (StatechartExecutor.finish_run)`
- Test references: `test/cramph_test/test_statechart/test_context.py:53 (test_cleaning_up_a_context_cleans_up_its_extensions)`, `test/cramph_test/test_statechart/test_statechart.py:693 (test_thread_payload_monitor_cleanup_stops_worker)`, `test/cramph_test/test_statechart/test_statechart.py:718 (test_thread_payload_monitor_surfaces_compute_exception)`, `test/giskardpy_test/motion_control_context.py:127 (SentThroughJSON.hand_over)`, `test/giskardpy_test/test_motion_statechart/test_json_parsing.py:293 (test_an_expanded_differential_drive_goal_reaches_its_pose_after_a_json_round_trip)` (+2 more)
