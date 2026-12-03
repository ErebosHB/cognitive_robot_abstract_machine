[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.statechart`

- **Source:** [`cramph/src/cramph/statechart.py`](../../../../../cramph/src/cramph/statechart.py) (1244 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 3 classes, 0 top-level functions, 52 total functions/methods (48 active, 3 test-only, 1 unreferenced)

## Overview

Central `Statechart` graph container and `StatechartModification` transaction context manager. Manages node registration/removal/replacement (`add_node`, `add_nodes`, `remove_node`, `replace`), composite expansion, contiguous `LifeCycleState`/`ObservationState`/`LastObservationState` arrays, `StateHistory` recording, `StructureChangeRecorderInStatechart` change-block capture, transactional failure safety (`is_broken`, `check_not_broken`), incremental JSON serialization (`to_json`, `nodes_from_to_json`, `add_nodes_from_json`, `create_structure_copy`), Graphviz/Gantt/interactive plotting entry points, and the main `tick()` execution step (recompilation check, fixed-point settling, dynamic child choosing, callback dispatch, history recording, and `CancelStatechart` handling).

> **Module docstring:** The statechart: a graph of nodes that is compiled and ticked to run them.

## Contents

- **Classes:** [`StatechartModification`](#class-statechartmodification) (2 methods), [`StatechartJSONKey`](#class-statechartjsonkey) (0 methods), [`Statechart`](#class-statechart) (50 methods)

## Classes

### Class `StatechartModification`

**Source:** [`cramph/src/cramph/statechart.py:L86-L158`](../../../../../cramph/src/cramph/statechart.py#L86-L158) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Batches changes to a statechart, which the outermost of any nested modifications
closes into a `cramph.statechart_changes.StatechartChangeBlock` and a
compiled statechart compiles once. A block that raises after it changed the
structure breaks the statechart, which stays as the block left it, see
`Statechart.check_not_broken`; one that raises before leaves it usable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart` | *(required)* | The statechart being changed. |
| `rewrites_compiled_nodes` | `bool` | `False` | Whether composite nodes the latest compile covered take new children inside this block. |
| `_recorded_change_count_at_start` | `int` | `field(init=False, default=0)` | How often the statechart had recorded a change when this block started. |

#### `StatechartModification.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/statechart.py:L111-L123`](../../../../../cramph/src/cramph/statechart.py#L111-L123) (13 LOC)

```python
def __enter__(self) -> Self
```

**Explanation:** Enters the runtime context manager and returns the managed resource.

**Returns:** `Self` — Returns `self`.

**Implementation Details:**
- Mutates state: `self._recorded_change_count_at_start`
- Key calls: `self.statechart.check_not_broken`
- Raises: `StatechartBrokenByFailedModificationError` (If a block of the statechart raised before.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StatechartModification.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/statechart.py:L125-L158`](../../../../../cramph/src/cramph/statechart.py#L125-L158) (34 LOC)

```python
def __exit__(self, exception_type: type[BaseException] | None, exception: BaseException | None, traceback: TracebackType | None) -> None
```

**Explanation:** Decrements `_open_modifications` (and `_open_rewriting_modifications` when `rewrites_compiled_nodes=True`). If the block exited with an exception after mutating structure (`recorded_change_count != _recorded_change_count_at_start`), marks the statechart broken by storing `_modification_error`; otherwise, once the outermost modification block closes (`_open_modifications == 0`), flushes pending edits via `structure_change_recorder.close_change_block()` and triggers `compiler.compile()` if the statechart was already compiled and changed.

**Contract (Docstring):** Breaks the statechart if the block raised after it changed the structure.
Otherwise the outermost block closes its changes into a block and compiles a
compiled statechart that changed.

**Parameters:**
- `exception_type`: `type[BaseException] | None`
- `exception`: `BaseException | None`
- `traceback`: `TracebackType | None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `compiler.compile`, `statechart.structure_change_recorder.close_change_block`, `statechart.check_not_broken`
- Raises: `StatechartBrokenByFailedModificationError` (If a block nested in this one raised and this one did not.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `StatechartJSONKey`

**Source:** [`cramph/src/cramph/statechart.py:L164-L190`](../../../../../cramph/src/cramph/statechart.py#L164-L190) | **Bases:** `StrEnum` | **Class references:** 8 prod, 8 test

Keys a serialized statechart carries.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Statechart`

**Source:** [`cramph/src/cramph/statechart.py:L197-L1244`](../../../../../cramph/src/cramph/statechart.py#L197-L1244) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

A directed graph of nodes whose life cycle and observation states `tick`
brings up to date, until an `EndStatechart` observes True or a
`CancelStatechart` starts.

.. seealso:: `cramph/doc/statecharts.md` for the states, the transitions between
    them and their precedence, what one tick does and how a statechart is built,
    run and ended.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `StatechartContext` | `field(kw_only=True, repr=False)` | The context the nodes of this statechart are expanded, built and ticked in. |
| `pass_limit` | `int` | `field(default=20, kw_only=True, repr=False)` | The most passes that may change a statechart without nested nodes within one tick, so that even at the limit a statechart of a few hundred nodes settles within a 50 Hz tick. |
| `passes_per_nesting_level` | `int` | `field(default=2, kw_only=True, repr=False)` | The passes added to `pass_limit` for every nesting level: one to pass an outcome on to the parent, and one for a sibling of that parent to react to it. |
| `rx_graph` | `rx.PyDiGraph[StatechartNode]` | `field(default_factory=lambda: rx.PyDAG(multigraph=True), init=False, repr=False)` | The underlying graph of the statechart. |
| `observation_state` | `ObservationState` | `field(init=False)` | Combined representation of the observation state of the statechart, to enable an efficient tick(). |
| `life_cycle_state` | `LifeCycleState` | `field(init=False)` | Combined representation of the life cycle state of the statechart, to enable an efficient tick(). |
| `last_observation_state` | `LastObservationState` | `field(init=False)` | Combined representation of the observation every node took most recently, to enable an efficient tick(). |
| `state_history` | `StateHistory` | `field(default_factory=StateHistory, init=False)` | The history of how the state of the statechart changed over time. |
| `compiler` | `StatechartCompiler` | `field(init=False, repr=False, compare=False)` | Compiles this statechart and keeps track of what changed since it compiled last. |
| `_open_modifications` | `int` | `field(default=0, init=False, repr=False)` | How many `StatechartModification` blocks are open on this statechart. |
| `_open_rewriting_modifications` | `int` | `field(default=0, init=False, repr=False)` | How many of the open `StatechartModification` blocks rewrite compiled nodes. |
| `_requested_resets` | `list[StatechartNode]` | `field(default_factory=list, init=False, repr=False)` | The nodes `request_reset` was called for since the latest settled tick, in order. |
| `_modification_error` | `BaseException \| None` | `field(default=None, init=False, repr=False)` | The error with which a `modify` block broke this statechart, or None while no block raised after it changed the structure. |
| `_nodes` | `list[StatechartNode]` | `field(default_factory=list, init=False, repr=False)` | Cache of all nodes in index order, appended to in `add_node`.  Reading this instead of rebuilding the list from `rx_graph` on every access is what keeps `tick` cheap. |
| `_nodes_by_id` | `dict[str, StatechartNode]` | `field(default_factory=dict, init=False, repr=False)` | The nodes of `_nodes` by their `cramph.node.StatechartNode._node_id`. |
| `_choosing_nodes` | `list[CompositeNodeChoosingItsChild]` | `field(default_factory=list, init=False, repr=False)` | Cache of all `cramph.composites.CompositeNodeChoosingItsChild` nodes, checked every tick in `_let_waiting_nodes_choose_their_child`. |
| `_cancel_nodes` | `list[CancelStatechart]` | `field(default_factory=list, init=False, repr=False)` | Cache of all `CancelStatechart` nodes, checked every tick in `_end_if_cancelled`. |
| `_end_nodes` | `list[EndStatechart]` | `field(default_factory=list, init=False, repr=False)` | Cache of all `EndStatechart` nodes, checked every tick in `is_ended`. |
| `structure_change_recorder` | `StructureChangeRecorderInStatechart` | `field(init=False, repr=False, compare=False)` | Records the changes to the structure of this statechart in blocks. |

#### `Statechart.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/statechart.py:L332-L343`](../../../../../cramph/src/cramph/statechart.py#L332-L343) (12 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Creates the (initially empty) life cycle, observation and last observation
states for this statechart, its compiler and its structure change recorder.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.compiler`, `self.last_observation_state`, `self.life_cycle_state`, `self.observation_state`, `self.structure_change_recorder`
- Key calls: `StructureChangeRecorderInStatechart`, `StatechartCompiler`, `LastObservationState`, `ObservationState`, `LifeCycleState`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_hsr.py:43 (HSRTester.__post_init__)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:83 (PR2Tester.__post_init__)`, `test/giskardpy_test/test_ros2_stuff/test_integration_stretch.py:50 (StretchTester.__post_init__)`

#### `Statechart.create_structure_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L345-L359`](../../../../../cramph/src/cramph/statechart.py#L345-L359) (15 LOC)

```python
def create_structure_copy(self) -> Statechart
```

**Explanation:** Constructs a lightweight `Statechart` copy in `self.context` where every node is replaced by its framework-agnostic `create_structure_counterpart()` (`StructureCopyNode`, `StructureCopyCompositeNode`, `EndStatechart`, or `CancelStatechart`), preserving indices, `_node_id` values, parent-child links, and rewritten transition conditions inside a single `modify()` block. Used for serialization, ROS feedback reporting, and visualization without exposing concrete framework subclasses.

**Contract (Docstring):** Creates a copy of the statechart, where every node is an instance of the base
class of its kind with the id of the node it copies, see
`cramph.node.StatechartNode.create_structure_counterpart`.

This is useful if only the structure of the statechart is needed, for example,
for visualization.

**Returns:** `Statechart` — The structural copy.

**Implementation Details:**
- Key calls: `statechart_copy.modify`, `self._copy_structure_into`, `Statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 19)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:107 (ActionFeedbackPublisher.publish_structure)`
- Test references: `test/cramph_test/test_statechart/test_failure_handling.py:528 (test_a_structure_copy_holds_the_handler_below_a_composite_stand_in)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:255 (test_structure_copy_keeps_plot_specs)`, `test/cramph_test/test_statechart/test_json_parsing.py:127 (test_nested_goals)`, `test/cramph_test/test_statechart/test_json_parsing.py:151 (test_collapsed_goal_survives_json_round_trip)`, `test/cramph_test/test_statechart/test_json_parsing.py:176 (test_structure_copy_keeps_every_condition)` (+14 more)

#### `Statechart._copy_structure_into`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L361-L394`](../../../../../cramph/src/cramph/statechart.py#L361-L394) (34 LOC)

```python
def _copy_structure_into(self, *, statechart_copy: Statechart) -> None
```

**Explanation:** Populates an empty `statechart_copy` in three passes: registers `node.create_structure_counterpart()` for every node in index order, mirrors parent-child memberships for every `CompositeNode`, and copies all six `TransitionCondition` expressions per node with `DerivedConditionVariable.reading_counterparts` redirected to the corresponding copied nodes by index.

**Contract (Docstring):** Registers the structure counterpart of every node of this statechart in
`statechart_copy`, which is empty, with the children and the conditions of the
node it copies.

**Parameters:**
- `statechart_copy`: `Statechart`

**Returns:** `None`

**Implementation Details:**
- Key calls: `statechart_copy.get_node_by_index`, `node_copy.set_condition`, `DerivedConditionVariable.reading_counterparts`, `node.get_condition`, `self.get_nodes_by_type`, `goal_copy.set_children`, `statechart_copy._register_node`, `node.create_structure_counterpart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:358 (Statechart.create_structure_copy)`

#### `Statechart.nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L397-L401`](../../../../../cramph/src/cramph/statechart.py#L397-L401) (5 LOC)

```python
@property
def nodes(self) -> list[StatechartNode]
```

**Explanation:** Returns a shallow copy `list(self._nodes)` of all registered `StatechartNode` instances in contiguous index order, backed by `_nodes` to avoid rebuilding from `rx_graph` on every tick. Widely accessed across `cramph`, `giskardpy`, and `coraplex`.

**Returns:** `list[StatechartNode]` — All nodes of the statechart.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 30, dynamic: 59, tests: 309)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:403 (PlanExecutor._failure_of_plan)`, `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:179 (ChildChoiceMessage.apply_to)`, `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:177 (ChildChoiceMessage.apply_to)`, `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:483 (ChildChoiceClient._messages_answering)`, `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:501 (ChildChoiceClient._messages_answering)`, `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:61 (AbstractInteractionDetector.runs_beside)`
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:239 (CompiledTick.compile)`, `cramph/src/cramph/compiler.py:151 (StatechartCompiler.compile)`, `cramph/src/cramph/compiler.py:207 (StatechartCompiler.add_transitions)`, `cramph/src/cramph/compiler.py:234 (StatechartCompiler._compile_nodes)`, `cramph/src/cramph/compiler.py:241 (StatechartCompiler._compile_nodes)`, `cramph/src/cramph/compiler.py:328 (StatechartCompiler._build_nodes)` (+24 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:185 (test_a_sequential_action_is_the_sequence_of_its_steps)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:209 (test_an_action_has_no_steps_before_it_is_expanded)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:758 (test_fixating_an_object_keeps_the_gripper_where_it_is)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:775 (test_fixating_an_object_holds_the_gripper_against_collision_avoidance)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:796 (_goal_moving_the_tool)` (+304 more)

#### `Statechart.top_level_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L404-L408`](../../../../../cramph/src/cramph/statechart.py#L404-L408) (5 LOC)

```python
@property
def top_level_nodes(self) -> list[StatechartNode]
```

**Explanation:** Filters `self.nodes` to nodes with `node.parent_node is None`, returning all root-level nodes in index order for hierarchical traversal, plotting, and sibling scoping.

**Returns:** `list[StatechartNode]` — All nodes that don't belong to a CompositeNode.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 4, dynamic: 0, tests: 5)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:255 (PlanExecutor.prepare)`, `coraplex/src/coraplex/plans/executors.py:262 (PlanExecutor.prepare)`
- Intra-package callers: `cramph/src/cramph/node.py:1272 (StatechartNode._siblings_including_self)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:325 (HistoryGanttChartPlotter._sort_nodes_by_parents)`, `cramph/src/cramph/plotters/graphviz.py:425 (StatechartGraphviz.to_dot_graph)`, `cramph/src/cramph/statechart.py:1061 (Statechart.layers)`
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:101 (test_compiling_puts_the_plan_and_its_end_in_one_statechart)`, `test/coraplex_test/test_plan/test_plan_statechart.py:399 (test_plans_run_one_after_another_share_one_connection_to_giskard)`, `test/cramph_test/test_statechart/test_control_structure_node.py:378 (test_a_top_level_node_replaced_by_a_node_holding_it_stays_below_that_node)`, `test/cramph_test/test_statechart/test_control_structure_node.py:410 (test_replacing_a_top_level_node_of_a_compiled_statechart_is_rejected)`, `test/experiments_test/daisy_gripper_demo_test/test_demo.py:69 (plan)`

#### `Statechart.edges`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L411-L419`](../../../../../cramph/src/cramph/statechart.py#L411-L419) (9 LOC)

```python
@property
def edges(self) -> list[TransitionCondition]
```

**Explanation:** The edges of the underlying graph.

> **Warning:** This may return duplicate edges if a transition uses multiple nodes.

**Returns:** `list[TransitionCondition]` — The edges of the underlying graph.

**Implementation Details:**
- Key calls: `self.rx_graph.edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 9)
- Intra-package callers: `cramph/src/cramph/statechart.py:426 (Statechart.unique_edges)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:385 (test_tasks_on_different_joints_at_once_are_not_in_conflict)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:640 (test_a_place_depends_on_the_pick_up_that_attached_its_object)`, `test/cramph_test/test_statechart/test_json_parsing.py:275 (test_start_condition)`, `test/cramph_test/test_statechart/test_json_parsing.py:277 (test_start_condition)`, `test/cramph_test/test_statechart/test_json_parsing.py:276 (test_start_condition)` (+4 more)

#### `Statechart.unique_edges`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/statechart.py:L422-L426`](../../../../../cramph/src/cramph/statechart.py#L422-L426) (5 LOC)

```python
@property
def unique_edges(self) -> list[TransitionCondition]
```

**Explanation:** Read-only property returning `list(set(self.edges))`.

**Returns:** `list[TransitionCondition]` — The edges of the statechart, without duplicates.

**Implementation Details:**
- Key calls: `list`, `set`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:345 (test_duplicate_condition)`

#### `Statechart.modify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L428-L441`](../../../../../cramph/src/cramph/statechart.py#L428-L441) (14 LOC)

```python
def modify(self, *, rewrites_compiled_nodes: bool=False) -> StatechartModification
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rewrites_compiled_nodes`: `bool` = `False` — Whether composite nodes the latest compile covered take new children inside the block, however their class decides otherwise.

**Returns:** `StatechartModification` — A block batching changes to this statechart. A compiled statechart compiles again once the outermost block ends, keeping the state and the history of the nodes it already held.

**Implementation Details:**
- Key calls: `StatechartModification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 1, tests: 35)
- Intra-package callers: `cramph/src/cramph/composites.py:1325 (CompositeNodeChoosingItsChild.on_reset)`, `cramph/src/cramph/failure_handling.py:86 (FailureHandlingNode.on_start)`, `cramph/src/cramph/statechart.py:357 (Statechart.create_structure_copy)`, `cramph/src/cramph/statechart.py:505 (Statechart.request_rebuild)`, `cramph/src/cramph/statechart.py:528 (Statechart.add_node)`, `cramph/src/cramph/statechart.py:652 (Statechart._remove_node)` (+5 more)
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:337 (test_the_simulation_time_limit_grows_when_an_action_joins)`, `test/cramph_test/test_statechart/test_control_structure_node.py:544 (test_a_node_rejected_before_a_modification_changed_anything_leaves_the_statechart_usable)`, `test/cramph_test/test_statechart/test_control_structure_node.py:562 (test_a_node_rejected_after_its_modification_changed_the_statechart_breaks_it)`, `test/cramph_test/test_statechart/test_failure_handling.py:607 (test_a_rewriting_modification_lets_a_compiled_sequence_take_a_step)`, `test/cramph_test/test_statechart/test_failure_handling.py:619 (test_a_compiled_sequence_rejects_steps_again_after_a_rewriting_modification)` (+30 more)

#### `Statechart.is_broken`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L444-L449`](../../../../../cramph/src/cramph/statechart.py#L444-L449) (6 LOC)

```python
@property
def is_broken(self) -> bool
```

**Explanation:** Read-only property returning `self._modification_error is not None`.

**Returns:** `bool` — Whether a `modify` block raised after it changed the structure, so the statechart stays as that block left it, half changed.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/reported_statechart.py:108 (ReportedNodeStates.from_statechart)`, `cramph/src/cramph/statechart.py:456 (Statechart.check_not_broken)`

#### `Statechart.check_not_broken`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L451-L460`](../../../../../cramph/src/cramph/statechart.py#L451-L460) (10 LOC)

```python
def check_not_broken(self) -> None
```

**Explanation:** Implementation defined in source.

**Returns:** `None`

**Implementation Details:**
- Key calls: `StatechartBrokenByFailedModificationError`
- Raises: `StatechartBrokenByFailedModificationError` (If the statechart `is_broken`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 4)
- Intra-package callers: `cramph/src/cramph/compiler.py:145 (StatechartCompiler.compile)`, `cramph/src/cramph/statechart.py:116 (StatechartModification.__enter__)`, `cramph/src/cramph/statechart.py:151 (StatechartModification.__exit__)`, `cramph/src/cramph/statechart.py:880 (Statechart.tick)`, `cramph/src/cramph/statechart_changes.py:803 (StructureChangeRecorderInStatechart.close_change_block)`
- Test references: `test/cramph_test/test_statechart/test_control_structure_node.py:567 (test_a_node_rejected_after_its_modification_changed_the_statechart_breaks_it)`, `test/cramph_test/test_statechart/test_node_ownership.py:239 (test_a_refused_change_of_children_leaves_the_statechart_usable)`, `test/cramph_test/test_statechart/test_node_ownership.py:268 (test_a_refused_removal_leaves_the_statechart_usable)`, `test/cramph_test/test_statechart/test_node_ownership.py:284 (test_a_refused_replacement_leaves_the_statechart_usable)`

#### `Statechart.may_rewrite_compiled_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L463-L467`](../../../../../cramph/src/cramph/statechart.py#L463-L467) (5 LOC)

```python
@property
def may_rewrite_compiled_nodes(self) -> bool
```

**Explanation:** Read-only property returning `self._open_rewriting_modifications > 0`.

**Returns:** `bool` — Whether a block of `modify` that rewrites compiled nodes is open.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2871 (CompositeNode._check_accepts_children)`

#### `Statechart.request_reset`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L469-L485`](../../../../../cramph/src/cramph/statechart.py#L469-L485) (17 LOC)

```python
def request_reset(self, *, node: StatechartNode) -> None
```

**Explanation:** Verifies `node._statechart is self` (raising `NotInStatechartError` otherwise), appends `node` idempotently to `_requested_resets`, and records a `ResetRequest` structure change. Causes `CompiledTick.settle()` to reset `node` (and its descendants via parent-forced reset) to `NOT_STARTED` at the start of the next settled tick while keeping prior history intact.

**Contract (Docstring):** Puts `node` and everything below it back to not started at the start of the next
settled tick, so a callback can run a node again without a reset condition.

What `node` reached this tick stays recorded in the history. It starts again on
the tick after the reset at the earliest, if its start condition holds then.

**Parameters:**
- `node`: `StatechartNode` — A node of this statechart.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.structure_change_recorder.record_change`, `ResetRequest`, `self._requested_resets.append`, `NotInStatechartError`
- Raises: `NotInStatechartError` (If `node` does not belong to this statechart.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 15)
- Cross-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:358 (RecoveryByInsertion.recover)`
- Intra-package callers: `cramph/src/cramph/failure_handling.py:210 (RetryFailedNode.recover)`, `cramph/src/cramph/statechart_changes.py:301 (ResetRequest.apply)`
- Test references: `test/cramph_test/test_statechart/test_failure_handling.py:108 (StrategyRetrying.handle_failure)`, `test/cramph_test/test_statechart/test_failure_handling.py:126 (StrategyInsertingBeforeTheFailedStep.handle_failure)`, `test/cramph_test/test_statechart/test_failure_handling.py:207 (test_a_requested_reset_keeps_the_failure_in_the_history)`, `test/cramph_test/test_statechart/test_failure_handling.py:227 (test_a_node_stays_not_started_on_the_tick_its_requested_reset_lands)`, `test/cramph_test/test_statechart/test_failure_handling.py:241 (test_a_requested_reset_runs_on_reset_once)` (+10 more)

#### `Statechart.take_requested_resets`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L487-L494`](../../../../../cramph/src/cramph/statechart.py#L487-L494) (8 LOC)

```python
def take_requested_resets(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — The nodes `request_reset` was called for since this was last called, in order. They count as carried out from then on.

**Implementation Details:**
- Mutates state: `self._requested_resets`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:489 (CompiledTick.settle)`
- Test references: `test/cramph_test/test_statechart/test_statechart_changes.py:372 (test_a_requested_reset_reaches_the_receiver)`

#### `Statechart.request_rebuild`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L496-L511`](../../../../../cramph/src/cramph/statechart.py#L496-L511) (16 LOC)

```python
def request_rebuild(self, *, node: StatechartNode) -> None
```

**Explanation:** Builds `node` again on the next compile, because an expression it builds from
changed, such as the children it reads.

Called outside a `modify` block, the statechart compiles right away.

**Parameters:**
- `node`: `StatechartNode` — A node of this statechart.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.modify`, `self.compiler.nodes_to_rebuild.append`, `self.structure_change_recorder.record_change`, `RebuildRequest`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 3)
- Intra-package callers: `cramph/src/cramph/composites.py:321 (ControlStructureNode._insert_at)`, `cramph/src/cramph/composites.py:1263 (CompositeNodeChoosingItsChild.adopt_chosen_child)`, `cramph/src/cramph/composites.py:1310 (CompositeNodeChoosingItsChild.give_up)`, `cramph/src/cramph/composites.py:1331 (CompositeNodeChoosingItsChild.on_reset)`, `cramph/src/cramph/statechart_changes.py:323 (RebuildRequest.apply)`
- Test references: `test/cramph_test/test_statechart/test_statechart_changes.py:388 (test_a_requested_rebuild_reaches_the_receiver)`, `test/cramph_test/test_statechart/test_statechart_changes.py:439 (test_a_rebuild_requested_before_removing_the_node_in_one_block_reaches_the_receiver)`, `test/cramph_test/test_statechart/test_statechart_changes.py:520 (test_a_structure_copy_of_a_block_leaves_out_the_requests)`

#### `Statechart.add_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L513-L531`](../../../../../cramph/src/cramph/statechart.py#L513-L531) (19 LOC)

```python
def add_node(self, *, node: StatechartNode) -> None
```

**Explanation:** Pre-validates `node` via `_check_can_join(node=node)` (checking composite prerequisites, expansion-only context extensions, and handed children before mutating state), then opens a `self.modify()` block to register the node (`_register_node`) and expand it recursively if it is a `CompositeNode` (`_expand`). Primary statechart construction API across `coraplex`, `giskardpy`, demos, and tests.

**Contract (Docstring):** Adds a node to the statechart, and expands it right away if it is a
`CompositeNode`, which adds its children in turn.

A compiled statechart compiles again once the node joined, or once the outermost
`modify` block around the addition ends.

**Parameters:**
- `node`: `StatechartNode` — The node to add.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.modify`, `self._register_node`, `isinstance`, `self._expand`, `self._check_can_join`
- Raises: `NodesMissingContextExtensionsError` (If `context` lacks an extension `node` requires to expand.); `PrerequisiteNotExpandedError` (If `node` is a composite node that reads a composite node which has not joined this statechart yet.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (40 sites) (cross-pkg: 40, intra-pkg: 2, dynamic: 15, tests: 950)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:59 (run)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:352 (BulletWorldDemonstration.build_statechart)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:494 (FailureHandlingDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:378 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:214 (MilkTransportDemonstration.build_statechart)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:471 (ShapeSortingPlan.build)` (+34 more)
- Intra-package callers: `cramph/src/cramph/node.py:2860 (CompositeNode._add_listed_child_to_statechart)`, `cramph/src/cramph/statechart.py:803 (Statechart.add_nodes)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:164 (_run_until)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:218 (test_an_action_needs_the_robot_performing_it)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:279 (test_an_action_whose_body_its_owner_decides_waits_while_the_body_is_away)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:327 (test_a_parallel_action_waits_while_a_step_is_away)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:580 (test_an_action_keeps_its_collision_allowances_in_force_while_it_runs)` (+945 more)

#### `Statechart._check_can_join`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L533-L561`](../../../../../cramph/src/cramph/statechart.py#L533-L561) (29 LOC)

```python
def _check_can_join(self, *, node: StatechartNode, taken_over: StatechartNode | None=None) -> None
```

**Explanation:** Validates a `CompositeNode` before it mutates the statechart so failures leave the graph intact: ensures every `CompositeNode` in `node.prerequisite_nodes` already belongs to `self` (`PrerequisiteNotExpandedError`), verifies `context` provides `context_extensions_required_to_expand` (`NodesMissingContextExtensionsError`), and runs `node.check_handed_children(taken_over=taken_over)`.

**Contract (Docstring):** Rejects `node` before it changes this statechart, so that a rejected node leaves
it usable; a child created while `node` expands is checked once it joins.

**Parameters:**
- `node`: `StatechartNode` — The node about to join.
- `taken_over`: `StatechartNode | None` = `None` — A child `node` was handed that it takes over before it adopts its children, see `cramph.node.CompositeNode.take_over`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `node.check_handed_children`, `self.check_context_holds`, `isinstance`, `PrerequisiteNotExpandedError`
- Raises: `NodesMissingContextExtensionsError` (If `context` lacks an extension `node` requires to expand.); `PrerequisiteNotExpandedError` (If `node` is a composite node that reads a composite node which has not joined this statechart yet.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:527 (Statechart.add_node)`, `cramph/src/cramph/statechart.py:704 (Statechart.replace)`

#### `Statechart._expand`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L563-L571`](../../../../../cramph/src/cramph/statechart.py#L563-L571) (9 LOC)

```python
def _expand(self, *, node: CompositeNode) -> None
```

**Explanation:** Expands `node` in `context`.

**Parameters:**
- `node`: `CompositeNode` — The composite node that just joined this statechart, checked by `_check_can_join`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `node.expand`, `node.adopt_handed_children`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:531 (Statechart.add_node)`, `cramph/src/cramph/statechart.py:713 (Statechart.replace)`

#### `Statechart._register_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L573-L595`](../../../../../cramph/src/cramph/statechart.py#L573-L595) (23 LOC)

```python
def _register_node(self, *, node: StatechartNode) -> None
```

**Explanation:** Adds a node to the statechart without expanding it, and finalizes its
initialization.

**Parameters:**
- `node`: `StatechartNode` — The node to add.

**Returns:** `None`

**Implementation Details:**
- Key calls: `node._record_structure`, `isinstance`, `self._choosing_nodes.append`, `self._end_nodes.append`, `self._cancel_nodes.append`, `self._nodes.append`, `self.last_observation_state.append_default_value`, `self.observation_state.append_default_value`, `self.life_cycle_state.append_default_value`, `self.rx_graph.add_node` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:369 (Statechart._copy_structure_into)`, `cramph/src/cramph/statechart.py:529 (Statechart.add_node)`, `cramph/src/cramph/statechart.py:706 (Statechart.replace)`, `cramph/src/cramph/statechart.py:1216 (Statechart._register_nodes_from_json)`, `cramph/src/cramph/statechart_changes.py:249 (NodeAddition.apply)`

#### `Statechart.apply_change_block_from_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L597-L617`](../../../../../cramph/src/cramph/statechart.py#L597-L617) (21 LOC)

```python
def apply_change_block_from_json(self, *, data: dict[str, Any], **kwargs: Any) -> None
```

**Explanation:** Makes the changes of a block a statechart holding the same nodes as this one
recorded, see `cramph.statechart_changes.StatechartChangeBlock`.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict of the block.
- `**kwargs`: `Any` — Forwarded to `krrood.adapters.json_serializer.from_json` for every change.

**Returns:** `None`

**Implementation Details:**
- Key calls: `block.apply`, `StatechartChangeBlock.from_json`, `DeserializedNodeTracker.from_statechart(statechart=self).create_kwargs`, `DeserializedNodeTracker.from_statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `cramph/src/cramph/reported_statechart.py:298 (ReportedStatechart.take_over)`
- Test references: `test/cramph_test/test_statechart/test_node_ownership.py:71 (follow)`, `test/cramph_test/test_statechart/test_nodes_ticked_by_other_frameworks.py:275 (test_a_node_another_framework_ticks_joins_through_a_change_block_as_a_stand_in)`, `test/cramph_test/test_statechart/test_nodes_ticked_by_other_frameworks.py:335 (test_a_node_choosing_its_child_joins_through_a_change_block_as_a_stand_in)`, `test/cramph_test/test_statechart/test_statechart_changes.py:111 (replay)`

#### `Statechart.remove_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L619-L638`](../../../../../cramph/src/cramph/statechart.py#L619-L638) (20 LOC)

```python
def remove_node(self, *, node: StatechartNode) -> None
```

**Explanation:** Removes a node and everything below it from the statechart, and from the node it
is a child of.

The nodes that stay keep their order and are numbered anew without gaps.

**Parameters:**
- `node`: `StatechartNode` — The node to remove.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._remove_node`, `parent_node.check_may_change_children`
- Raises: `ChildrenOwnedByAnotherFrameworkError` (If another framework than the one running this statechart owns the children of the parent of `node`, see `cramph.node.CompositeNode.check_may_change_children`.); `NotInStatechartError` (If `node` does not belong to this statechart.); `RemovedNodeStillReferencedError` (If a node that stays refers to a removed node through a condition or as a prerequisite.); `StatechartAlreadyCompiledError` (If the latest compile covers `node`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 24)
- Intra-package callers: `cramph/src/cramph/statechart.py:719 (Statechart.replace)`
- Test references: `test/cramph_test/test_statechart/test_node_lookup_by_id.py:49 (test_the_nodes_kept_by_a_removal_are_found_by_their_id)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:94 (test_a_removed_node_is_not_found_by_its_id)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:106 (test_a_descendant_removed_with_its_composite_is_not_found_by_its_id)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:142 (test_finding_a_removed_node_by_its_id_answers_none)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:168 (test_a_tracker_does_not_find_a_node_removed_from_its_statechart)` (+19 more)

#### `Statechart._remove_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L640-L666`](../../../../../cramph/src/cramph/statechart.py#L640-L666) (27 LOC)

```python
def _remove_node(self, *, node: StatechartNode) -> None
```

**Explanation:** Internal node-removal implementation (bypassing framework ownership checks for owner-originated removals): verifies membership (`NotInStatechartError`), rejects already-compiled nodes (`StatechartAlreadyCompiledError`), checks `_check_not_referenced` across `kept_nodes` (`RemovedNodeStillReferencedError`), records `NodeRemoval`, detaches from `parent_node`, renumbers remaining nodes and state arrays via `_renumber`, prunes `nodes_to_rebuild`, and clears `_statechart`/`index`/`parent_node_index` on `[node, *node.descendants]`.

**Contract (Docstring):** Does what `remove_node` does, without checking who owns the children of
the parent of `node`, for a removal the owner made.

**Parameters:**
- `node`: `StatechartNode`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.modify`, `self.structure_change_recorder.record_change`, `NodeRemoval`, `parent_node._stop_listing_child`, `self._renumber`, `self._check_not_referenced`, `self.compiler.latest_compile_covers`, `StatechartAlreadyCompiledError`, `NotInStatechartError`
- Raises: `NotInStatechartError`; `StatechartAlreadyCompiledError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:638 (Statechart.remove_node)`, `cramph/src/cramph/statechart_changes.py:279 (NodeRemoval.apply)`

#### `Statechart.replace`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L668-L719`](../../../../../cramph/src/cramph/statechart.py#L668-L719) (52 LOC)

```python
def replace(self, *, node: StatechartNode, replacement: StatechartNode | Match) -> None
```

**Explanation:** Replaces a top-level or `ControlStructureNode`-held uncompiled `node` with `replacement` (wrapping `Match` statements via `ControlStructureNode._as_node`), validating ownership and child rules up front. Inside a single `modify()` block, registers `replacement`, substitutes it in `holder`, lets a composite `replacement` that wraps `node` call `take_over(node=node)` (otherwise removes `node` and its subtree), expands `replacement`, and rewires `holder` and its parent. Heavily used by `coraplex` plan transformations and hardware driver adapters.

**Contract (Docstring):** Puts `replacement` where `node` is among the children of the control structure
node holding it, or on the top level. A composite `replacement` holding `node`
keeps it as its child and decides its transitions anew; otherwise `node` leaves
with everything below it.

**Parameters:**
- `node`: `StatechartNode` — A node of this statechart, on the top level or a child of a control structure node.
- `replacement`: `StatechartNode | Match` — The node to put in its place, which belongs to no statechart yet, or a statement of it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.modify`, `self._register_node`, `holder.list_in_place_of`, `replacement.take_over`, `isinstance`, `self._expand`, `holder._wire_children`, `holder.parent_node._succeed_at_its_goal`, `self.remove_node`, `self._check_can_join` (+9 more)
- Raises: `ChildrenOwnedByAnotherFrameworkError` (If another framework than the one running this statechart owns the children of the node holding `node`, see `cramph.node.CompositeNode.check_may_change_children`.); `NotHeldByControlStructureNodeError` (If a node other than a control structure node holds `node`.); `NotInStatechartError` (If `node` does not belong to this statechart.); `StatechartAlreadyCompiledError` (If the latest compile covers `node`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 0, dynamic: 0, tests: 15)
- Cross-package callers: `coraplex/src/coraplex/garmi_franka_grippers.py:138 (DriveGarmiGripperStatesWithTheirFrankaDriver.apply)`, `coraplex/src/coraplex/garmi_franka_grippers.py:158 (CloseGarmiFingersToWidthWithTheirFrankaDriver.apply)`, `coraplex/src/coraplex/plans/plan_transformation.py:166 (SequentialInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:191 (ParallelInsertion._insert)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:501 (CloseFingersToObjectWidth.apply)`, `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:206 (MoveStretchToolCenterPointInAStraightLine.apply)` (+1 more)
- Test references: `test/cramph_test/test_statechart/test_control_structure_node.py:155 (test_a_replaced_step_leaves_the_statechart_and_its_replacement_runs_in_its_place)`, `test/cramph_test/test_statechart/test_control_structure_node.py:174 (test_a_replaced_node_of_a_step_no_longer_decides_when_the_step_succeeds)`, `test/cramph_test/test_statechart/test_control_structure_node.py:281 (test_a_step_replaced_by_a_node_holding_it_stays_in_the_statechart_below_that_node)`, `test/cramph_test/test_statechart/test_control_structure_node.py:309 (test_a_held_step_keeps_its_position_among_the_children_of_its_new_parent)`, `test/cramph_test/test_statechart/test_control_structure_node.py:328 (test_a_held_step_is_no_longer_ended_by_its_former_parent)` (+10 more)

#### `Statechart._check_not_referenced`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L722-L739`](../../../../../cramph/src/cramph/statechart.py#L722-L739) (18 LOC)

```python
@staticmethod
def _check_not_referenced(*, removed_nodes: list[StatechartNode], kept_nodes: list[StatechartNode]) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `removed_nodes`: `list[StatechartNode]`
- `kept_nodes`: `list[StatechartNode]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `list`, `RemovedNodeStillReferencedError`
- Raises: `RemovedNodeStillReferencedError` (If a node of `kept_nodes` refers to a node of `removed_nodes` through a condition or as a prerequisite.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:651 (Statechart._remove_node)`

#### `Statechart._renumber`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L741-L765`](../../../../../cramph/src/cramph/statechart.py#L741-L765) (25 LOC)

```python
def _renumber(self, *, kept_nodes: list[StatechartNode]) -> None
```

**Explanation:** Compacts state arrays (`life_cycle_state`, `observation_state`, `last_observation_state`) to `kept_indices`, remaps every surviving node's `parent_node_index` via `new_index_of`, rebuilds `rx_graph` and node caches through `_number_nodes`, and filters `_requested_resets` to surviving nodes.

**Contract (Docstring):** Keeps only `kept_nodes`, numbering them anew in their current order.

The graph loses its edges, which the next compile adds again.

**Parameters:**
- `kept_nodes`: `list[StatechartNode]` — The nodes that stay, in index order.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._requested_resets`
- Key calls: `self._number_nodes`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:657 (Statechart._remove_node)`

#### `Statechart._number_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L767-L792`](../../../../../cramph/src/cramph/statechart.py#L767-L792) (26 LOC)

```python
def _number_nodes(self, *, nodes: list[StatechartNode]) -> None
```

**Explanation:** Reinitializes `self.rx_graph` as an empty `rx.PyDAG(multigraph=True)`, inserts every node in `nodes` to assign contiguous indices starting at 0, and refreshes the `_nodes`, `_nodes_by_id`, `_cancel_nodes`, `_end_nodes`, and `_choosing_nodes` fast-lookup caches.

**Contract (Docstring):** Holds `nodes` in this order, numbering them from 0, in a graph without edges,
which the next compile adds again.

**Parameters:**
- `nodes`: `list[StatechartNode]` — Every node of this statechart, with the parent indices of the new numbering.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._cancel_nodes`, `self._choosing_nodes`, `self._end_nodes`, `self._nodes`, `self._nodes_by_id`, `self.rx_graph`
- Key calls: `isinstance`, `self.rx_graph.add_node`, `rx.PyDAG`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:760 (Statechart._renumber)`

#### `Statechart.add_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L794-L803`](../../../../../cramph/src/cramph/statechart.py#L794-L803) (10 LOC)

```python
def add_nodes(self, *, nodes: list[StatechartNode]) -> None
```

**Explanation:** Opens a single `self.modify()` block and calls `self.add_node(node=node)` for every node in `nodes`, ensuring batched change-block recording and at most one recompile when adding multiple nodes to an already-compiled statechart.

**Contract (Docstring):** Adds every node in `nodes` to the statechart in one `modify` block, see
`add_node`.

**Parameters:**
- `nodes`: `list[StatechartNode]` — The nodes to add.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.modify`, `self.add_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 193)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:272 (InteractiveMarkerNode.process_feedback)`, `segmind/src/segmind/statecharts/segmind_statechart.py:52 (DetectorStatechartBuilder.build)`
- Test references: `test/cramph_test/test_orm/test_orm.py:100 (cancelled_statechart)`, `test/cramph_test/test_statechart/test_causal_edges.py:100 (test_a_start_condition_reading_another_node_is_a_control_edge)`, `test/cramph_test/test_statechart/test_causal_edges.py:132 (interrupted_by_a_later_node)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:485 (test_a_node_chooses_before_the_nodes_starting_beside_it_act)`, `test/cramph_test/test_statechart/test_failure_handling.py:183 (_compile_with_nodes)` (+188 more)

#### `Statechart.get_node_by_index`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L805-L810`](../../../../../cramph/src/cramph/statechart.py#L805-L810) (6 LOC)

```python
def get_node_by_index(self, *, index: int) -> StatechartNode
```

**Explanation:** Looks up and returns the `StatechartNode` stored at `index` in `self.rx_graph.get_node_data(index)`. Used throughout parent-pointer resolution, JSON deserialization, and structure copying.

**Parameters:**
- `index`: `int` — The `StatechartNode.index` of the node to look up.

**Returns:** `StatechartNode` — The node with the given index.

**Implementation Details:**
- Key calls: `self.rx_graph.get_node_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 10, dynamic: 0, tests: 44)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:185 (ChildChoiceMessage.apply_to)`
- Intra-package callers: `cramph/src/cramph/node.py:1107 (StatechartNode.parent_node)`, `cramph/src/cramph/orm/model.py:99 (NodeStatesAtTick.item_of)`, `cramph/src/cramph/statechart.py:376 (Statechart._copy_structure_into)`, `cramph/src/cramph/statechart.py:372 (Statechart._copy_structure_into)`, `cramph/src/cramph/statechart.py:390 (Statechart._copy_structure_into)`, `cramph/src/cramph/statechart.py:384 (Statechart._copy_structure_into)` (+4 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:674 (test_an_action_is_sent_with_its_collision_allowances)`, `test/coraplex_test/test_plan/test_plan_statechart.py:538 (test_an_expanded_action_is_received_with_the_goal_it_reaches)`, `test/coraplex_test/test_plan/test_plan_statechart.py:539 (test_an_expanded_action_is_received_with_the_goal_it_reaches)`, `test/coraplex_test/test_plan/test_plan_statechart.py:567 (test_an_expanded_action_is_received_with_the_steps_it_runs)`, `test/coraplex_test/test_plan/test_plan_statechart.py:570 (test_an_expanded_action_is_received_with_the_steps_it_runs)` (+39 more)

#### `Statechart.get_node_by_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L812-L821`](../../../../../cramph/src/cramph/statechart.py#L812-L821) (10 LOC)

```python
def get_node_by_id(self, *, node_id: str) -> StatechartNode
```

**Explanation:** Looks up `node_id` via `find_node_by_id` (O(1) dict lookup on `_nodes_by_id`) and returns the matching `StatechartNode`, raising `NodeWithIdNotFoundError(node_id=node_id)` if absent. Used across `cramph` and `giskardpy` ROS bridges.

**Parameters:**
- `node_id`: `str` — The `StatechartNode._node_id` of the node to look up.

**Returns:** `StatechartNode` — The node with the given id.

**Implementation Details:**
- Key calls: `NodeWithIdNotFoundError`, `self.find_node_by_id`
- Raises: `NodeWithIdNotFoundError` (If this statechart holds no node with that id.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 9)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:268 (ChildSentByClient._is_made_after_a_choice_still_to_take)`, `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:399 (ChildChoiceClient.answer)`
- Test references: `test/cramph_test/test_statechart/test_node_lookup_by_id.py:30 (test_an_added_node_is_found_by_its_id)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:39 (test_a_child_joining_with_its_composite_is_found_by_its_id)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:52 (test_the_nodes_kept_by_a_removal_are_found_by_their_id)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:64 (test_the_copy_of_a_node_is_found_by_the_id_of_the_node_it_copies)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:80 (test_a_deserialized_node_is_found_by_the_id_it_was_serialized_with)` (+4 more)

#### `Statechart.find_node_by_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L823-L828`](../../../../../cramph/src/cramph/statechart.py#L823-L828) (6 LOC)

```python
def find_node_by_id(self, *, node_id: str) -> StatechartNode | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_id`: `str` — The `StatechartNode._node_id` of the node to look up.

**Returns:** `StatechartNode | None` — The node with the given id, or None if this statechart holds none.

**Implementation Details:**
- Key calls: `self._nodes_by_id.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/node.py:2566 (DeserializedNodeTracker._find_node_of_statechart)`, `cramph/src/cramph/reported_statechart.py:152 (ReportedNodeStates._indices_in)`, `cramph/src/cramph/statechart.py:818 (Statechart.get_node_by_id)`
- Test references: `test/cramph_test/test_statechart/test_node_lookup_by_id.py:133 (test_finding_a_node_by_its_id_answers_the_node)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:144 (test_finding_a_removed_node_by_its_id_answers_none)`

#### `Statechart.check_context_holds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L830-L854`](../../../../../cramph/src/cramph/statechart.py#L830-L854) (25 LOC)

```python
def check_context_holds(self, *, nodes: list[StatechartNode], required_extensions_of: Callable[[StatechartNode], tuple[type[ContextExtension], ...]]) -> None
```

**Explanation:** Iterates over `nodes` and the extension types returned by `required_extensions_of(node)`, collecting every missing `ContextExtension` type in `self.context` (via `get_extension`) mapped to the nodes requiring it, and raises `NodesMissingContextExtensionsError` if any extensions are missing.

**Parameters:**
- `nodes`: `list[StatechartNode]` — The nodes to check.
- `required_extensions_of`: `Callable[[StatechartNode], tuple[type[ContextExtension], ...]]` — Gives the extension types a node requires.

**Returns:** `None`

**Implementation Details:**
- Key calls: `NodesMissingContextExtensionsError`, `required_extensions_of`, `self.context.get_extension`, `nodes_by_missing_extension.setdefault(extension_type, []).append`, `nodes_by_missing_extension.setdefault`
- Raises: `NodesMissingContextExtensionsError` (If `context` lacks an extension a node in `nodes` requires.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:227 (StatechartCompiler._compile_nodes)`, `cramph/src/cramph/statechart.py:555 (Statechart._check_can_join)`

#### `Statechart.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L856-L898`](../../../../../cramph/src/cramph/statechart.py#L856-L898) (43 LOC)

```python
def tick(self) -> None
```

**Explanation:** Executes one complete synchronous tick cycle: verifies `check_not_broken()`, triggers deferred recompilation via `compiler.compile_if_changed()`, and when no recompile is still waiting to settle, calls `compiled_tick.settle()`, runs `_let_waiting_nodes_choose_their_child()` before callbacks so choices see the pre-callback world, and dispatches every `LifeCycleChange.run_callback()`. Always appends a `StateHistoryItem` snapshot and invokes `_end_if_cancelled()` inside a `finally` block so cancellation exceptions raise even if a history observer fails.

**Contract (Docstring):** Executes a single tick of the statechart in its `context`.

Every node a reset was requested for is reset, see `request_reset`, and
every node is brought to the state it reaches in this tick, see
`cramph.compiled_tick.CompiledTick`, then every node waiting for a child
chooses one, then the life cycle callbacks of every change run and the tick is
recorded. A `CancelStatechart` that started in this
tick ends the statechart only after that, even if a
`cramph.state_history.StateHistoryObserver` of the record failed, see
`_end_if_cancelled`.

If the statechart changed since it compiled last, or the kinematic structure of
the world did, it compiles again before this tick settles once every
`cramph.compiler.RecompileCallback` is at rest, see
`cramph.compiler.StatechartCompiler.compile`; a change made by a
callback of this tick is picked up by the next one. While a change of the
statechart waits for that, no node changes its state, so nothing runs on the
tick compiled before the change.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.state_history.append`, `StateHistoryItem`, `self._end_if_cancelled`, `self.compiler.compiled_tick.settle`, `self._let_waiting_nodes_choose_their_child`, `change.run_callback`, `self.compiler.compile_if_changed`, `self.check_not_broken`
- Raises: `StatechartBrokenByFailedModificationError` (If a `modify` block of this statechart raised.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 180)
- Intra-package callers: `cramph/src/cramph/executor.py:485 (StatechartExecutor.compile)`, `cramph/src/cramph/executor.py:520 (StatechartExecutor.tick)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2605 (allowances_while_reattaching)`, `test/cramph_test/test_statechart/test_holding_still.py:137 (test_a_node_chooses_its_child_only_once_the_extensions_are_at_rest)`, `test/cramph_test/test_statechart/test_holding_still.py:148 (test_the_statechart_keeps_ticking_while_the_extensions_come_to_rest)`, `test/cramph_test/test_statechart/test_holding_still.py:149 (test_the_statechart_keeps_ticking_while_the_extensions_come_to_rest)`, `test/cramph_test/test_statechart/test_monitor_templates.py:246 (tick_compiled)` (+175 more)

#### `Statechart._let_waiting_nodes_choose_their_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L900-L916`](../../../../../cramph/src/cramph/statechart.py#L900-L916) (17 LOC)

```python
def _let_waiting_nodes_choose_their_child(self) -> None
```

**Explanation:** Lets every node waiting for a child choose one, in one `modify` block, so
the statechart compiles at most once for all of them.

Choosing blocks the tick the way compiling does, so it waits until every
`cramph.compiler.RecompileCallback` is at rest, and a choice is made
against a world that holds still.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.compiler.when_held_still`, `self._choose_children_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:886 (Statechart.tick)`

#### `Statechart._choose_children_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L918-L938`](../../../../../cramph/src/cramph/statechart.py#L918-L938) (21 LOC)

```python
def _choose_children_of(self, *, waiting_nodes: list[CompositeNodeChoosingItsChild]) -> None
```

**Explanation:** Let every node of `waiting_nodes` choose its child, compiling once for all.

A choice may hand another node its child, or let the chooser of another node
answer, so the nodes still waiting are asked again until a round chooses
nothing.

**Parameters:**
- `waiting_nodes`: `list[CompositeNodeChoosingItsChild]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.modify`, `node.choose_child`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:915 (Statechart._let_waiting_nodes_choose_their_child)`

#### `Statechart.get_nodes_by_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L940-L947`](../../../../../cramph/src/cramph/statechart.py#L940-L947) (8 LOC)

```python
def get_nodes_by_type(self, *, node_type: type[GenericStatechartNode]) -> list[GenericStatechartNode]
```

**Explanation:** Returns `[node for node in self.nodes if isinstance(node, node_type)]` in index order. Frequently used across `coraplex` executors, demos, and `cramph` internals to query all nodes of a specific class.

**Parameters:**
- `node_type`: `type[GenericStatechartNode]` — The node type to filter for.

**Returns:** `list[GenericStatechartNode]` — All nodes that are an instance of `node_type`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 1, dynamic: 0, tests: 14)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:510 (FailureHandlingDemonstration.print_what_happened)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:509 (FailureHandlingDemonstration.print_what_happened)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:508 (FailureHandlingDemonstration.print_what_happened)`, `coraplex/src/coraplex/plans/executors.py:418 (PlanExecutor._candidate_shortage)`, `coraplex/src/coraplex/plans/executors.py:495 (SimulatedPlanExecutor._count_simulation_time_limit)`, `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:418 (ChildChoiceClient._choose)` (+3 more)
- Intra-package callers: `cramph/src/cramph/statechart.py:371 (Statechart._copy_structure_into)`
- Test references: `test/coraplex_test/test_grasp_choice.py:23 (_reach_of)`, `test/coraplex_test/test_plan/test_plan_execution.py:102 (test_compiling_puts_the_plan_and_its_end_in_one_statechart)`, `test/coraplex_test/test_plan/test_plan_execution.py:201 (test_compiling_watches_the_plan_for_progress)`, `test/coraplex_test/test_plan/test_plan_execution.py:203 (test_compiling_watches_the_plan_for_progress)`, `test/coraplex_test/test_plan/test_plan_execution.py:486 (test_collision_avoidance_is_compiled_for_the_robot_performing_the_plan)` (+9 more)

#### `Statechart.get_preceding_node_by_type`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/statechart.py:L949-L960`](../../../../../cramph/src/cramph/statechart.py#L949-L960) (12 LOC)

```python
def get_preceding_node_by_type(self, *, node: StatechartNode, node_type: type[GenericStatechartNode]) -> GenericStatechartNode | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of this statechart.
- `node_type`: `type[GenericStatechartNode]` — The node type to look for.

**Returns:** `GenericStatechartNode | None` — The closest node of `node_type` that runs before `node`, see `get_preceding_nodes_by_type`, or None if there is none.

**Implementation Details:**
- Key calls: `next`, `iter`, `self.get_preceding_nodes_by_type`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/coraplex_test/test_plan/test_plan_statechart.py:214 (test_a_place_finds_the_grasp_of_the_pick_up_before_it)`, `test/coraplex_test/test_plan/test_plan_statechart.py:242 (test_a_place_below_a_pausing_composite_finds_the_pick_up_before_that)`, `test/cramph_test/test_statechart/test_node_navigation.py:330 (test_the_closest_preceding_node_is_the_last_in_a_left_siblings_subtree)`, `test/cramph_test/test_statechart/test_node_navigation.py:352 (test_a_preceding_node_is_found_left_of_an_ancestor)`, `test/cramph_test/test_statechart/test_node_navigation.py:360 (test_a_left_sibling_itself_precedes_a_node)` (+2 more)

#### `Statechart.get_preceding_nodes_by_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L962-L977`](../../../../../cramph/src/cramph/statechart.py#L962-L977) (16 LOC)

```python
def get_preceding_nodes_by_type(self, *, node: StatechartNode, node_type: type[GenericStatechartNode]) -> list[GenericStatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of this statechart.
- `node_type`: `type[GenericStatechartNode]` — The node type to look for.

**Returns:** `list[GenericStatechartNode]` — Every node of `node_type` that runs before `node`, closest first, searching the nodes left of `node` and of each of its ancestors.

**Implementation Details:**
- Key calls: `reversed`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/statechart.py:959 (Statechart.get_preceding_node_by_type)`
- Test references: `test/cramph_test/test_statechart/test_node_navigation.py:341 (test_the_preceding_nodes_are_listed_closest_first)`

#### `Statechart.is_ended`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L979-L987`](../../../../../cramph/src/cramph/statechart.py#L979-L987) (9 LOC)

```python
def is_ended(self) -> bool
```

**Explanation:** Checks the cached `_end_nodes` list and returns `True` if any `EndStatechart` node currently has `self.observation_state[node] == ObservationStateValue.TRUE`, signaling normal completion to `StatechartExecutor.tick_until_end` and external loops.

**Returns:** `bool` — True if the statechart is done, meaning at least one `EndStatechart` observes True, False otherwise.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 42)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:537 (SimulatedPlanExecutor._is_over)`, `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:88 (ControlLoop.run)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:305 (GiskardClientExecutor._take_over_result)`
- Intra-package callers: `cramph/src/cramph/executor.py:544 (StatechartExecutor.tick_until_end)`
- Test references: `test/cramph_test/test_statechart/test_repeat_until.py:107 (test_repeat_until_succeeds_without_retrying)`, `test/cramph_test/test_statechart/test_settling_within_a_tick.py:171 (TestReactionTimeAcrossNesting.test_the_statechart_ends_on_the_tick_after_a_step_reaches_its_goal)`, `test/cramph_test/test_statechart/test_statechart.py:204 (test_print)`, `test/cramph_test/test_statechart/test_statechart.py:216 (test_print)`, `test/cramph_test/test_statechart/test_statechart.py:228 (test_print)` (+37 more)

#### `Statechart._end_if_cancelled`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L989-L1014`](../../../../../cramph/src/cramph/statechart.py#L989-L1014) (26 LOC)

```python
def _end_if_cancelled(self) -> None
```

**Explanation:** Checks `_cancel_nodes` for the first `CancelStatechart` holding a pending exception (`has_pending_exception`). If found, transitions all other `RUNNING`/`PAUSED` nodes to `INTERRUPTED` via `_interrupt_unfinished_nodes`, runs their `on_end` callbacks, records a final `StateHistoryItem` annotated with `cancelled_by` and `cancellation_error`, and raises the pending exception in a `finally` block.

**Contract (Docstring):** Ends the statechart if a `CancelStatechart` node started in the current
tick: every other node still running or paused is interrupted, which is recorded
as the last snapshot of `state_history`, naming the first such cancel
node and its exception, and then that exception is raised.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.state_history.append`, `StateHistoryItem`, `cancelling_node.raise_pending_exception`, `self._interrupt_unfinished_nodes`, `change.run_callback`, `next`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:898 (Statechart.tick)`

#### `Statechart._interrupt_unfinished_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L1016-L1037`](../../../../../cramph/src/cramph/statechart.py#L1016-L1037) (22 LOC)

```python
def _interrupt_unfinished_nodes(self, *, cancelling_node: CancelStatechart) -> list[LifeCycleChange]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cancelling_node`: `CancelStatechart` — The node cancelling the statechart, which is left as it is.

**Returns:** `list[LifeCycleChange]` — The change of every node but `cancelling_node` that was running or paused and is interrupted now.

**Implementation Details:**
- Key calls: `LifeCycleChange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:1001 (Statechart._end_if_cancelled)`

#### `Statechart.cleanup_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L1039-L1044`](../../../../../cramph/src/cramph/statechart.py#L1039-L1044) (6 LOC)

```python
def cleanup_nodes(self) -> None
```

**Explanation:** Calls `node.cleanup()` on every node in `self.nodes` to tear down worker threads, close EQL candidate generators, and release resources after execution stops. Invoked by `StatechartExecutor.finish_run` and remote executors.

**Contract (Docstring):** Calls `StatechartNode.cleanup` on every node, in `context`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `node.cleanup`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:371 (MotionServer.finish_goal)`
- Intra-package callers: `cramph/src/cramph/executor.py:556 (StatechartExecutor.finish_run)`

#### `Statechart.draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L1046-L1052`](../../../../../cramph/src/cramph/statechart.py#L1046-L1052) (7 LOC)

```python
def draw(self, *, file_name: Path) -> None
```

**Explanation:** Convenience wrapper that constructs `StatechartGraphviz(statechart=self)` and writes a Graphviz PDF snapshot of the statechart's current structure and live states to `file_name`.

**Contract (Docstring):** Uses graphviz to draw the statechart and safe it at `file_name`.

**Parameters:**
- `file_name`: `Path` — Where to save the resulting file.

**Returns:** `None`

**Implementation Details:**
- Key calls: `StatechartGraphviz(statechart=self).to_dot_graph_pdf`, `StatechartGraphviz`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 27)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:73 (MotionStatechartPlotter.plot)`
- Test references: `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:35 (_axes_width_in)`, `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:41 (_rightmost_text_pixel_x)`, `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:127 (test_final_column_placed_right_of_main_axis)`, `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:156 (test_long_labels_not_clipped_on_right)`, `test/cramph_test/test_statechart/test_json_parsing.py:135 (test_nested_goals)` (+22 more)

#### `Statechart.layers`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/statechart.py:L1055-L1065`](../../../../../cramph/src/cramph/statechart.py#L1055-L1065) (11 LOC)

```python
@property
def layers(self) -> list[list[StatechartNode]]
```

**Explanation:** Read-only property returning `layers`.

**Returns:** `list[list[StatechartNode]]` — The nodes layer by layer, from the top-level nodes down to the most deeply nested children, each layer in order.

**Implementation Details:**
- Key calls: `layers.append`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/cramph_test/test_statechart/test_statechart_introspection.py:66 (test_layers_hold_the_nodes_at_each_depth_in_order)`, `test/cramph_test/test_statechart/test_statechart_introspection.py:78 (test_an_empty_statechart_has_no_layers)`

#### `Statechart.visualize`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cramph/src/cramph/statechart.py:L1067-L1085`](../../../../../cramph/src/cramph/statechart.py#L1067-L1085) (19 LOC)

```python
def visualize(self, *, backend: GraphVisualizerBackend=GraphVisualizerBackend.CYTOSCAPE, layout: GraphLayout=GraphLayout.LAYERED) -> GraphVisualizerBase
```

**Explanation:** Open an interactive visualization of the nodes and their children, see
`cramph.plotters.interactive_graph.StatechartGraphVisualizer`.

**Parameters:**
- `backend`: `GraphVisualizerBackend` = `GraphVisualizerBackend.CYTOSCAPE` — The rendering technology to use.
- `layout`: `GraphLayout` = `GraphLayout.LAYERED` — The algorithm used to place the nodes.

**Returns:** `GraphVisualizerBase` — The running visualizer.

**Implementation Details:**
- Key calls: `visualizer.run`, `StatechartGraphVisualizer(statechart=self).create_visualizer`, `StatechartGraphVisualizer`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Statechart.plot_gantt_chart`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L1087-L1104`](../../../../../cramph/src/cramph/statechart.py#L1087-L1104) (18 LOC)

```python
def plot_gantt_chart(self, *, path: Path=Path('ganttchart.pdf'), context: StatechartContext | None=None, second_length_in_cm: float=2.0) -> None
```

**Explanation:** Convenience wrapper that instantiates `HistoryGanttChartPlotter(statechart=self, second_width_in_cm=second_length_in_cm, context=context)` and renders the statechart's execution history Gantt chart to `path`.

**Contract (Docstring):** Renders a Gantt chart of `state_evolution_history` and saves it at `path`.

**Parameters:**
- `path`: `Path` = `Path('ganttchart.pdf')` — Where to save the resulting PDF.
- `context`: `StatechartContext | None` = `None` — If given, the x-axis is scaled to seconds using its `StatechartContext.tick_duration` instead of ticks.
- `second_length_in_cm`: `float` = `2.0` — Width in cm of one second on the x-axis.

**Returns:** `None`

**Implementation Details:**
- Key calls: `HistoryGanttChartPlotter(statechart=self, second_width_in_cm=second_length_in_cm, context=context).plot_gantt_chart`, `HistoryGanttChartPlotter`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:55 (GoalGanttChartPlotter.plot)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:2252 (TestLifeCycleTransitions.test_long_pause)`

#### `Statechart.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L1106-L1117`](../../../../../cramph/src/cramph/statechart.py#L1106-L1117) (12 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Serializes the complete expanded statechart by combining `super().to_json(**kwargs)` with `self.nodes_from_to_json(first_node_index=0, **kwargs)`, writing world entities as ID references so receiving processes resolve them against their own `World`.

**Contract (Docstring):** World entities are written as references, because whoever reads a statechart
resolves them against its own world, which has the same entities.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON representation of this statechart, including all nodes and the transition conditions of every node the document holds.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `self.nodes_from_to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 4, tests: 58)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:107 (ActionFeedbackPublisher.publish_structure)`, `giskardpy/src/giskardpy/middleware/ros2/motion_goal.py:118 (MotionGoal.from_motion_statechart)`
- Intra-package callers: `cramph/src/cramph/orm/model.py:148 (StatechartMapping.from_domain_object)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:669 (test_an_action_is_sent_with_its_collision_allowances)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2394 (test_a_carry_runs_where_the_statechart_was_received)`, `test/coraplex_test/test_perception.py:1073 (test_perception_task_survives_a_chart_round_trip)`, `test/coraplex_test/test_plan/test_plan_statechart.py:533 (test_an_expanded_action_is_received_with_the_goal_it_reaches)`, `test/coraplex_test/test_plan/test_plan_statechart.py:562 (test_an_expanded_action_is_received_with_the_steps_it_runs)` (+53 more)

#### `Statechart.nodes_from_to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L1119-L1161`](../../../../../cramph/src/cramph/statechart.py#L1119-L1161) (43 LOC)

```python
def nodes_from_to_json(self, *, first_node_index: int, stop_node_index: int | None=None, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Serializes the slice `self.nodes[first_node_index:stop_node_index]` with `WorldEntityReferenceWriter` kwargs, outputting `NODES`, all six `CONDITIONS` per node, parent-to-child `CHILDREN` index maps, and `CHOSEN_CHILDREN` maps for `CompositeNodeChoosingItsChild` nodes. Supports both full serialization (`to_json`) and incremental append streaming (`add_nodes_from_json`).

**Contract (Docstring):** World entities are written as references, see `to_json`.

**Parameters:**
- `first_node_index`: `int` — The index of the first node to write.
- `stop_node_index`: `int | None` = `None` — The index of the first node not to write, None to write every node from `first_node_index` on.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The JSON representation of the nodes from `first_node_index` up to `stop_node_index` and of their transition conditions, which `add_nodes_from_json` adds to a statechart holding the nodes before them.

**Implementation Details:**
- Key calls: `to_json`, `condition.to_json`, `isinstance`, `WorldEntityReferenceWriter().create_kwargs`, `WorldEntityReferenceWriter`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 5)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:489 (ChildChoiceClient._messages_answering)`
- Intra-package callers: `cramph/src/cramph/statechart.py:1116 (Statechart.to_json)`
- Test references: `test/cramph_test/test_statechart/test_extending_from_json.py:50 (test_only_the_nodes_from_the_index_on_are_sent)`, `test/cramph_test/test_statechart/test_extending_from_json.py:59 (test_only_the_nodes_before_the_stop_index_are_sent)`, `test/cramph_test/test_statechart/test_extending_from_json.py:69 (test_only_the_conditions_of_the_sent_nodes_are_sent)`, `test/cramph_test/test_statechart/test_extending_from_json.py:96 (test_sent_nodes_join_a_running_statechart_and_read_its_nodes)`, `test/cramph_test/test_statechart/test_node_ownership.py:358 (test_a_framework_adds_the_nodes_the_owner_wrote_below_its_node)`

#### `Statechart._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/statechart.py:L1164-L1183`](../../../../../cramph/src/cramph/statechart.py#L1164-L1183) (20 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], context: StatechartContext, **kwargs: Any) -> Self
```

**Explanation:** Reconstructs a statechart from its JSON representation, as produced by
`to_json`: first all nodes, then the transition conditions of every node
the document holds, then the children of every goal in the order it was written
with. The goals are not expanded again, because they expanded before they were
serialized.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict.
- `context`: `StatechartContext` — The context the deserialized statechart is built and run in.
- `**kwargs`: `Any` — Forwarded to `krrood.adapters.json_serializer.from_json` for every node.

**Returns:** `Self` — The deserialized statechart.

**Implementation Details:**
- Key calls: `statechart.modify`, `statechart._register_nodes_from_json`, `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `Statechart.add_nodes_from_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L1185-L1206`](../../../../../cramph/src/cramph/statechart.py#L1185-L1206) (22 LOC)

```python
def add_nodes_from_json(self, *, data: dict[str, Any], **kwargs: Any) -> None
```

**Explanation:** Appends a slice serialized by `nodes_from_to_json` into an existing statechart inside one `modify()` block by wiring a `DeserializedNodeTracker.from_statechart(statechart=self)` into `_register_nodes_from_json` so newly added conditions and children can reference previously existing nodes without re-expanding any composite.

**Contract (Docstring):** Adds the nodes written by `nodes_from_to_json` of a statechart holding the
same nodes as this one before them, in one `modify` block.

The nodes are not expanded again, because they expanded before they were
written, and their conditions may read the nodes this statechart already holds.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict.
- `**kwargs`: `Any` — Forwarded to `krrood.adapters.json_serializer.from_json` for every node.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.modify`, `self._register_nodes_from_json`, `DeserializedNodeTracker.from_statechart(statechart=self).create_kwargs`, `DeserializedNodeTracker.from_statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:184 (ChildChoiceMessage.apply_to)`
- Test references: `test/cramph_test/test_statechart/test_extending_from_json.py:95 (test_sent_nodes_join_a_running_statechart_and_read_its_nodes)`, `test/cramph_test/test_statechart/test_node_ownership.py:356 (test_a_framework_adds_the_nodes_the_owner_wrote_below_its_node)`

#### `Statechart._register_nodes_from_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart.py:L1208-L1237`](../../../../../cramph/src/cramph/statechart.py#L1208-L1237) (30 LOC)

```python
def _register_nodes_from_json(self, *, data: dict[str, Any], **kwargs: Any) -> None
```

**Explanation:** Deserializes and attaches a JSON node batch in four ordered passes: registers every node via `from_json` + `_register_node`, deserializes and installs every `TransitionCondition` via `_set_transition`, restores ordered children on each parent via `_hold_children_of_owner`, and replays `ChosenChildrenChange` for dynamic child-choosing composites.

**Contract (Docstring):** Registers the written nodes, then their transition conditions, then hands every
goal holding one of them its children in the order it was written with.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `data[StatechartJSONKey.CHOSEN_CHILDREN].items`, `ChosenChildrenChange(node=self.get_node_by_index(index=int(node_index)), children=[self.get_node_by_index(index=child_in`, `ChosenChildrenChange`, `self.get_node_by_index`, `int`, `data[StatechartJSONKey.CHILDREN].items`, `self.get_node_by_index(index=int(parent_index))._hold_children_of_owner`, `TransitionCondition.from_json`, `transition.owner._set_transition`, `from_json` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:1198 (Statechart.add_nodes_from_json)`

#### `Statechart.sanity_check`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/statechart.py:L1239-L1244`](../../../../../cramph/src/cramph/statechart.py#L1239-L1244) (6 LOC)

```python
def sanity_check(self) -> None
```

**Explanation:** Validates structural preconditions before compilation; currently checks `len(self.nodes) == 0` and raises `EmptyStatechartError` when attempting to compile an empty statechart.

**Contract (Docstring):** Executes a sanity check on the statechart to ensure that it is valid.

**Returns:** `None`

**Implementation Details:**
- Key calls: `len`, `EmptyStatechartError`
- Raises: `EmptyStatechartError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:197 (GiskardClientExecutor.execute_async)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:214 (GiskardClientExecutor.execute)`
- Intra-package callers: `cramph/src/cramph/compiler.py:150 (StatechartCompiler.compile)`
