[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.compiler`

- **Source:** [`cramph/src/cramph/compiler.py`](../../../../../cramph/src/cramph/compiler.py) (392 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 2 classes, 0 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

Manages initial compilation and safe runtime recompilation of a `Statechart` via `StatechartCompiler` and the `RecompileCallback` coordination protocol. Validates composite children, required `StatechartContext` extensions, and condition scoping rules (`ConditionScopeError`), builds node artifacts in topological dependency order with cycle detection (`CyclicNodeDependencyError`), refreshes `rx_graph` transition edges, and creates/compiles `CompiledTick`. Detects both structural statechart edits and kinematic world `ModelRevision` changes, deferring blocking recompilation via `when_held_still` until all registered `RecompileCallback` instances report they are at rest.

> **Module docstring:** Compiling a statechart, and the callbacks told whenever it compiles again.

## Contents

- **Classes:** [`RecompileCallback`](#class-recompilecallback) (2 methods), [`StatechartCompiler`](#class-statechartcompiler) (17 methods)

## Classes

### Class `RecompileCallback`

**Source:** [`cramph/src/cramph/compiler.py:L26-L48`](../../../../../cramph/src/cramph/compiler.py#L26-L48) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Something told whenever a statechart that already compiled compiles again, because
nodes joined it or the kinematic structure of its world changed.

#### `RecompileCallback.before_recompile`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L33-L42`](../../../../../cramph/src/cramph/compiler.py#L33-L42) (10 LOC)

```python
@abstractmethod
def before_recompile(self) -> bool
```

**Explanation:** Start holding still, because the statechart is about to compile again or a node
is about to choose its child, either of which blocks its tick until it is done.

The statechart keeps ticking, asking again every tick, until every callback
answers that it is at rest; only then does it block its tick.

**Returns:** `bool` — Whether what this callback drives is at rest.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `cramph.executor.StatechartExecutor.before_recompile`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiler.py:279 (StatechartCompiler._hold_still)`, `cramph/src/cramph/executor.py:497 (StatechartExecutor.before_recompile)`

#### `RecompileCallback.after_recompile`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L45-L48`](../../../../../cramph/src/cramph/compiler.py#L45-L48) (4 LOC)

```python
@abstractmethod
def after_recompile(self) -> None
```

**Explanation:** React to the statechart having compiled again.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overridden by: `coraplex.plans.executors.SimulatedPlanExecutor.after_recompile`, `cramph.executor.StatechartExecutor.after_recompile`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiler.py:154 (StatechartCompiler.compile)`, `cramph/src/cramph/executor.py:510 (StatechartExecutor.after_recompile)`
- Test references: `test/coraplex_test/test_optional_visualization.py:134 (test_a_recompile_does_not_restart_the_visualization)`

### Class `StatechartCompiler`

**Source:** [`cramph/src/cramph/compiler.py:L55-L392`](../../../../../cramph/src/cramph/compiler.py#L55-L392) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 0 test

Compiles a statechart: completes and builds its nodes, derives the edges of its
graph from their conditions and compiles its tick, and keeps track of what changed
since the latest compile.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart` | `field(repr=False)` | The statechart this compiler compiles. |
| `compiled_tick` | `CompiledTick \| None` | `field(default=None, init=False, repr=False)` | Updates every node of `statechart` once per tick, created by `compile`. |
| `changed_since_compile` | `bool` | `field(default=False, init=False)` | Whether nodes joined or were dropped since the latest compile. |
| `nodes_to_rebuild` | `list[StatechartNode]` | `field(default_factory=list, init=False, repr=False)` | Nodes the latest compile covered whose expressions changed since, so the next compile builds them again. |
| `_recompile_callbacks` | `list[RecompileCallback]` | `field(default_factory=list, init=False, repr=False)` | Told whenever `statechart` compiles again after it had compiled. |
| `_held_still` | `bool` | `field(default=False, init=False, repr=False)` | Whether every `RecompileCallback` answered that it is at rest, for the step blocking the tick that runs right now. |
| `_compiled_node_count` | `int` | `field(default=0, init=False, repr=False)` | How many of the nodes, counted in index order, the latest compile covered. |
| `_compiled_world_revision` | `ModelRevision \| None` | `field(default=None, init=False, repr=False)` | The kinematic structure of the world the nodes were last built against. |

#### `StatechartCompiler.is_compiled`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L111-L115`](../../../../../cramph/src/cramph/compiler.py#L111-L115) (5 LOC)

```python
@property
def is_compiled(self) -> bool
```

**Explanation:** Read-only property returning `self.compiled_tick is not None`.

**Returns:** `bool` — Whether `compile` ran.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 5)
- Intra-package callers: `cramph/src/cramph/compiler.py:146 (StatechartCompiler.compile)`, `cramph/src/cramph/statechart.py:156 (StatechartModification.__exit__)`, `cramph/src/cramph/statechart.py:647 (Statechart._remove_node)`, `cramph/src/cramph/statechart.py:694 (Statechart.replace)`
- Test references: `test/coraplex_test/test_plan/test_plan_statechart.py:323 (test_a_sent_plan_compiles_without_what_its_actions_read_to_expand)`, `test/cramph_test/test_statechart/test_expansion_on_add.py:160 (test_a_compiled_statechart_takes_new_nodes)`, `test/cramph_test/test_statechart/test_growing_a_compiled_statechart.py:266 (test_a_modification_on_a_statechart_not_compiled_yet_only_adds)`, `test/cramph_test/test_statechart/test_required_context_extensions.py:200 (test_compiling_succeeds_once_the_required_extension_is_registered)`, `test/cramph_test/test_statechart/test_required_context_extensions.py:292 (test_a_composite_node_expanded_elsewhere_compiles_without_what_it_read_to_expand)`

#### `StatechartCompiler.add_recompile_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L117-L124`](../../../../../cramph/src/cramph/compiler.py#L117-L124) (8 LOC)

```python
def add_recompile_callback(self, *, callback: RecompileCallback) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `callback`: `RecompileCallback` — Told whenever `statechart` compiles again after it had compiled. A callback already registered is not added twice.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._recompile_callbacks.append`, `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/executor.py:482 (StatechartExecutor.compile)`
- Test references: `test/cramph_test/test_statechart/test_failure_handling.py:308 (test_a_requested_reset_waits_while_a_recompile_is_held_back)`

#### `StatechartCompiler.latest_compile_covers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L126-L131`](../../../../../cramph/src/cramph/compiler.py#L126-L131) (6 LOC)

```python
def latest_compile_covers(self, *, node: StatechartNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of `statechart`.

**Returns:** `bool` — Whether the latest compile covered `node`, which fixed its wiring.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/composites.py:320 (ControlStructureNode._insert_at)`, `cramph/src/cramph/node.py:2874 (CompositeNode._check_accepts_children)`, `cramph/src/cramph/statechart.py:647 (Statechart._remove_node)`, `cramph/src/cramph/statechart.py:694 (Statechart.replace)`
- Test references: `test/cramph_test/test_statechart/test_node_removal.py:140 (test_a_node_no_compile_covered_yet_leaves_a_compiled_statechart)`

#### `StatechartCompiler.compile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L133-L162`](../../../../../cramph/src/cramph/compiler.py#L133-L162) (30 LOC)

```python
def compile(self) -> None
```

**Explanation:** Compiles (or recompiles) `self.statechart` after verifying it is not broken (`check_not_broken()`). On a recompile, checks `_hold_still()` and returns early without mutating state if any `RecompileCallback` is not yet at rest; otherwise runs `sanity_check()`, compiles uncompiled/dirty nodes via `_compile_nodes`, and either notifies every `RecompileCallback.after_recompile()` (on recompile) or appends the initial tick-0 `StateHistoryItem` (on first compile).

**Contract (Docstring):** Compiles `statechart` in its context, before it ticks.

Compiling again keeps the state and history of the nodes already there and tells
every `RecompileCallback`, once all are at rest; until then the
statechart ticks as it compiled last, see
`cramph.statechart.Statechart.tick`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `statechart.state_history.append`, `StateHistoryItem`, `list`, `callback.after_recompile`, `self._compile_nodes`, `statechart.sanity_check`, `self._hold_still`, `self.statechart.check_not_broken`
- Raises: `StatechartBrokenByFailedModificationError` (If a `cramph.statechart.Statechart.modify` block of the statechart raised.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 8)
- Intra-package callers: `cramph/src/cramph/compiler.py:177 (StatechartCompiler.compile_if_changed)`, `cramph/src/cramph/executor.py:481 (StatechartExecutor.compile)`, `cramph/src/cramph/statechart.py:158 (StatechartModification.__exit__)`
- Test references: `test/coraplex_test/test_perception.py:844 (test_perception_task_needs_ros_access)`, `test/cramph_test/test_statechart/test_json_parsing.py:502 (assert_conditions_survive_json_round_trip)`, `test/cramph_test/test_statechart/test_required_context_extensions.py:154 (test_compiling_raises_for_a_node_missing_a_required_extension)`, `test/cramph_test/test_statechart/test_required_context_extensions.py:179 (test_compiling_reports_every_missing_extension_at_once)`, `test/cramph_test/test_statechart/test_required_context_extensions.py:198 (test_compiling_succeeds_once_the_required_extension_is_registered)` (+3 more)

#### `StatechartCompiler.compile_if_changed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L164-L177`](../../../../../cramph/src/cramph/compiler.py#L164-L177) (14 LOC)

```python
def compile_if_changed(self) -> None
```

**Explanation:** Compiles again once every `RecompileCallback` is at rest, if
`statechart` changed since it compiled last, which a compile left waiting
for them does, or if the kinematic structure of the world changed since the
nodes were built, because expressions reading the structure, such as forward
kinematics, describe the old one; the latter builds every node again.

The state, the history and what each node registered in
`cramph.node.StatechartNode.set_up` are kept, so the statechart goes on
from where it was.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world_structure_changed`, `self.when_held_still`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:881 (Statechart.tick)`

#### `StatechartCompiler.when_held_still`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L179-L192`](../../../../../cramph/src/cramph/compiler.py#L179-L192) (14 LOC)

```python
def when_held_still(self, *, step: Callable[[], None]) -> None
```

**Explanation:** Run `step`, which blocks the tick, once every `RecompileCallback` is at
rest; until then the statechart goes on ticking and asks again next tick.

**Parameters:**
- `step`: `Callable[[], None]` — What blocks the tick.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._held_still`
- Key calls: `step`, `self._hold_still`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:177 (StatechartCompiler.compile_if_changed)`, `cramph/src/cramph/statechart.py:914 (Statechart._let_waiting_nodes_choose_their_child)`

#### `StatechartCompiler.add_transitions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L194-L214`](../../../../../cramph/src/cramph/compiler.py#L194-L214) (21 LOC)

```python
def add_transitions(self) -> None
```

**Explanation:** Rebuilds the edges of the graph of `statechart` from the current
transition conditions of every node.

> **Note:** Must run after goal expansion, because parent relationships are only
    known then.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._create_edge_for_condition`, `self.statechart.rx_graph.clear_edges`, `self._validate_condition_scope`
- Raises: `ConditionScopeError` (If a condition references a node from a different scope level, in which case the edges are left as they were.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 5)
- Intra-package callers: `cramph/src/cramph/compiler.py:250 (StatechartCompiler._compile_tick)`, `cramph/src/cramph/reported_statechart.py:299 (ReportedStatechart.take_over)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:36 (expand)`, `test/cramph_test/test_statechart/test_json_parsing.py:134 (test_nested_goals)`, `test/cramph_test/test_statechart/test_json_parsing.py:344 (test_duplicate_condition)`, `test/cramph_test/test_statechart/test_statechart.py:3893 (TestEagerStateVariables.test_nested_self_referential_success_condition_before_compile)`, `test/cramph_test/test_statechart/test_statechart.py:3917 (TestEagerStateVariables.test_nested_success_condition_survives_json_round_trip)`

#### `StatechartCompiler._compile_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L216-L243`](../../../../../cramph/src/cramph/compiler.py#L216-L243) (28 LOC)

```python
def _compile_nodes(self, *, nodes: list[StatechartNode]) -> None
```

**Explanation:** Finalizes newly added `nodes` by checking all new `CompositeNode` children (`check_children()`) and verifying that `statechart.context` supplies every node's `required_context_extensions`. Determines which nodes require rebuilding—all nodes in the statechart if `_world_structure_changed()` is `True`, otherwise `nodes_to_rebuild` plus newly added nodes—builds them via `_build_nodes`, recompiles the tick via `_compile_tick`, updates `_compiled_node_count`, and clears `changed_since_compile` and `nodes_to_rebuild`.

**Contract (Docstring):** Completes `nodes`, builds them, or every node if the kinematic structure of the
world changed since the nodes were built, then compiles the tick over every
node.

**Parameters:**
- `nodes`: `list[StatechartNode]` — The nodes no compile covered yet.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._compiled_node_count`, `self.changed_since_compile`, `self.nodes_to_rebuild`
- Key calls: `len`, `self._compile_tick`, `self._build_nodes`, `self._world_structure_changed`, `self.statechart.check_context_holds`, `goal.check_children`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:151 (StatechartCompiler.compile)`

#### `StatechartCompiler._compile_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L245-L253`](../../../../../cramph/src/cramph/compiler.py#L245-L253) (9 LOC)

```python
def _compile_tick(self) -> None
```

**Explanation:** Compiles the tick over every node as currently built, against the current
kinematic structure of the world.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._compiled_world_revision`, `self.compiled_tick`
- Key calls: `self._world_revision`, `self.compiled_tick.compile`, `CompiledTick`, `self.add_transitions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:240 (StatechartCompiler._compile_nodes)`

#### `StatechartCompiler._world_revision`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L255-L260`](../../../../../cramph/src/cramph/compiler.py#L255-L260) (6 LOC)

```python
def _world_revision(self) -> ModelRevision
```

**Explanation:** Implementation defined in source.

**Returns:** `ModelRevision` — The current kinematic structure of the world of the context of `statechart`.

**Implementation Details:**
- Key calls: `self.statechart.context.world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:253 (StatechartCompiler._compile_tick)`, `cramph/src/cramph/compiler.py:267 (StatechartCompiler._world_structure_changed)`

#### `StatechartCompiler._world_structure_changed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L262-L267`](../../../../../cramph/src/cramph/compiler.py#L262-L267) (6 LOC)

```python
def _world_structure_changed(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the kinematic structure of the world changed since the nodes were last built.

**Implementation Details:**
- Key calls: `self._world_revision`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:176 (StatechartCompiler.compile_if_changed)`, `cramph/src/cramph/compiler.py:233 (StatechartCompiler._compile_nodes)`

#### `StatechartCompiler._hold_still`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L269-L281`](../../../../../cramph/src/cramph/compiler.py#L269-L281) (13 LOC)

```python
def _hold_still(self) -> bool
```

**Explanation:** Ask every `RecompileCallback` to hold still, unless they already answered
that they are at rest for the step running now.

**Returns:** `bool` — Whether all of them are at rest.

**Implementation Details:**
- Key calls: `all`, `callback.before_recompile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:147 (StatechartCompiler.compile)`, `cramph/src/cramph/compiler.py:186 (StatechartCompiler.when_held_still)`

#### `StatechartCompiler._validate_condition_scope`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L283-L307`](../../../../../cramph/src/cramph/compiler.py#L283-L307) (25 LOC)

```python
def _validate_condition_scope(self, *, owner: StatechartNode, condition: TransitionCondition) -> None
```

**Explanation:** Enforces hierarchical encapsulation by checking every variable in `condition.variables`: its owning `statechart_node` must be `owner` itself, a sibling (`dependency.parent_node is owner.parent_node`), or a direct child (`dependency.parent_node is owner`). Raises `ConditionScopeError` before clearing graph edges if any dependency crosses scope boundaries.

**Contract (Docstring):** Checks that `condition` only depends on `owner` itself, siblings of `owner` or
direct children of `owner`.

**Parameters:**
- `owner`: `StatechartNode` — The node that owns `condition`.
- `condition`: `TransitionCondition` — The condition to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ConditionScopeError`
- Raises: `ConditionScopeError` (If `condition` depends on a node from a different scope level.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:211 (StatechartCompiler.add_transitions)`

#### `StatechartCompiler._create_edge_for_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L309-L319`](../../../../../cramph/src/cramph/compiler.py#L309-L319) (11 LOC)

```python
def _create_edge_for_condition(self, *, owner: StatechartNode, condition: TransitionCondition) -> None
```

**Explanation:** Adds an edge from `owner` to every node `condition` depends on.

**Parameters:**
- `owner`: `StatechartNode` — The node the edges originate from.
- `condition`: `TransitionCondition` — The condition whose node dependencies become edge targets.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.statechart.rx_graph.add_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:214 (StatechartCompiler.add_transitions)`

#### `StatechartCompiler._build_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L321-L334`](../../../../../cramph/src/cramph/compiler.py#L321-L334) (14 LOC)

```python
def _build_nodes(self, *, nodes: list[StatechartNode]) -> None
```

**Explanation:** Builds `nodes` and applies their resulting artifacts, leaving every other node
of `statechart` as it was built already.

**Parameters:**
- `nodes`: `list[StatechartNode]` — The nodes to build.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._build_and_apply_artifacts`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:239 (StatechartCompiler._compile_nodes)`

#### `StatechartCompiler._build_and_apply_artifacts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L336-L372`](../../../../../cramph/src/cramph/compiler.py#L336-L372) (37 LOC)

```python
def _build_and_apply_artifacts(self, *, node: StatechartNode, built_node_indices: set[int], dependency_chain: list[StatechartNode]) -> None
```

**Explanation:** Recursively builds a node's symbolic artifacts in topological order: skips nodes already in `built_node_indices`, checks `dependency_chain` via `_check_no_dependency_cycle` (raising `CyclicNodeDependencyError` on cycles), builds every node in `node.prerequisite_nodes` and (for `CompositeNode`) every direct child first, marks `node.index` as built, and calls `node.apply_artifacts(artifacts=node.build())`.

**Contract (Docstring):** Builds `node`, recursively building the nodes it depends on and, if it is a
`cramph.node.CompositeNode`, its children first, then stores the
resulting `cramph.node.NodeArtifacts` on the node.

Already-built nodes (tracked via `built_node_indices`) are skipped.

**Parameters:**
- `node`: `StatechartNode` — The node to build.
- `built_node_indices`: `set[int]` — The indices of nodes already built, updated in place.
- `dependency_chain`: `list[StatechartNode]` — The nodes currently being built, used to detect cycles.

**Returns:** `None`

**Implementation Details:**
- Recursive implementation.
- Key calls: `node.apply_artifacts`, `node.build`, `built_node_indices.add`, `isinstance`, `self._build_and_apply_artifacts`, `self._check_no_dependency_cycle`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:332 (StatechartCompiler._build_nodes)`

#### `StatechartCompiler._check_no_dependency_cycle`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiler.py:L375-L392`](../../../../../cramph/src/cramph/compiler.py#L375-L392) (18 LOC)

```python
@staticmethod
def _check_no_dependency_cycle(*, node: StatechartNode, dependency_chain: list[StatechartNode]) -> None
```

**Explanation:** Raises if `node` already appears in the chain of nodes currently being expanded
or built, which would otherwise recurse forever.

**Parameters:**
- `node`: `StatechartNode` — The node to check.
- `dependency_chain`: `list[StatechartNode]` — The nodes currently being expanded or built.

**Returns:** `None`

**Implementation Details:**
- Key calls: `CyclicNodeDependencyError`, `dependency_chain.index`
- Raises: `CyclicNodeDependencyError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:356 (StatechartCompiler._build_and_apply_artifacts)`
