[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.compiled_tick`

- **Source:** [`cramph/src/cramph/compiled_tick.py`](../../../../../cramph/src/cramph/compiled_tick.py) (643 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 4 classes, 0 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

Compiles and executes a statechart's synchronous fixed-point tick engine (`CompiledTick`) using `krrood.symbolic_math`. Packages per-node symbolic observation, last-observation, and parent-aware life-cycle transition expressions into a single compiled function bound to zero-copy NumPy memory views (`PassInput` buffers, state arrays, world state, and float variables), then iterates passes in `settle()` until convergence while detecting oscillation cycles (`TickDoesNotSettleError`). Collects `LifeCycleChange` transitions in pass order so Python life-cycle callbacks (`on_start`, `on_pause`, `on_unpause`, `on_end`, `on_reset`) execute strictly after the tick settles.

## Contents

- **Classes:** [`PassInputKind`](#class-passinputkind) (0 methods), [`PassInput`](#class-passinput) (1 methods), [`LifeCycleChange`](#class-lifecyclechange) (1 methods), [`CompiledTick`](#class-compiledtick) (17 methods)

## Classes

### Class `PassInputKind`

**Source:** [`cramph/src/cramph/compiled_tick.py:L33-L60`](../../../../../cramph/src/cramph/compiled_tick.py#L33-L60) | **Bases:** `StrEnum` | **Class references:** 5 prod, 0 test

A value per node that a pass through the statechart reads on top of the life
cycle, observation and last observation states.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PassInput`

**Source:** [`cramph/src/cramph/compiled_tick.py:L64-L93`](../../../../../cramph/src/cramph/compiled_tick.py#L64-L93) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

One value per node of a statechart that a pass reads, together with the
variables standing for it in the compiled pass.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `list[sm.FloatVariable]` | *(required)* | The variable of every node, in node order. |
| `data` | `NDArray[np.float64]` | *(required)* | The value of every node, in node order. |

#### `PassInput.create`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L81-L93`](../../../../../cramph/src/cramph/compiled_tick.py#L81-L93) (13 LOC)

```python
@classmethod
def create(cls, *, kind: PassInputKind, nodes: list[StatechartNode]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `kind`: `PassInputKind` — What the values stand for.
- `nodes`: `list[StatechartNode]` — The nodes to hold a value for, in node order.

**Returns:** `Self` — An input holding zero for every node.

**Implementation Details:**
- Key calls: `cls`, `sm.FloatVariable`, `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:245 (CompiledTick.compile)`, `cramph/src/cramph/compiled_tick.py:248 (CompiledTick.compile)`, `cramph/src/cramph/compiled_tick.py:251 (CompiledTick.compile)`, `cramph/src/cramph/compiled_tick.py:254 (CompiledTick.compile)`

### Class `LifeCycleChange`

**Source:** [`cramph/src/cramph/compiled_tick.py:L97-L141`](../../../../../cramph/src/cramph/compiled_tick.py#L97-L141) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 0 test

One node changing its life cycle state during a pass.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node whose life cycle state changed. |
| `previous_state` | `LifeCycleValue` | *(required)* | The life cycle state before the change. |
| `new_state` | `LifeCycleValue` | *(required)* | The life cycle state after the change. |

#### `LifeCycleChange.run_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L117-L141`](../../../../../cramph/src/cramph/compiled_tick.py#L117-L141) (25 LOC)

```python
def run_callback(self) -> None
```

**Explanation:** Pattern-matches `(self.previous_state, self.new_state)` to invoke the corresponding `StatechartNode` life-cycle hook (`on_reset`, `on_start`, `on_pause`, `on_unpause`, or `on_end`). Handles the direct `NOT_STARTED -> PAUSED` transition by calling `on_start()` followed immediately by `on_pause()`, and dispatches `on_end()` for any transition from `RUNNING` or `PAUSED` into a terminal state (`is_terminal`), doing nothing for transitions without a dedicated hook.

**Contract (Docstring):** Calls the callback of `node` that matches this change, e.g.
`StatechartNode.on_start`. A node that starts paused gets
`StatechartNode.on_start` and then
`StatechartNode.on_pause`. A change with no dedicated callback calls
nothing.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.node.on_reset`, `self.node.on_start`, `self.node.on_pause`, `self.node.on_unpause`, `self.node.on_end`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:888 (Statechart.tick)`, `cramph/src/cramph/statechart.py:1002 (Statechart._end_if_cancelled)`

### Class `CompiledTick`

**Source:** [`cramph/src/cramph/compiled_tick.py:L145-L643`](../../../../../cramph/src/cramph/compiled_tick.py#L145-L643) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Brings every node of a statechart to the state it reaches in one tick.

One compiled pass updates every node at once, reading the states the previous pass
left. Passes repeat until no state changes, so how deeply nodes are nested does not
change when they react to each other. Within a pass:

1. A node observes if it was running when the tick started and is still
   running or paused. Its observation expression reads the states of the previous
   pass. A node that was paused when the tick started and is still running
   or paused keeps its observation. A node that stopped running during this tick keeps
   the observation it stopped on until the next one. Every other node
   observes Unknown.
2. A node that has neither ended nor started the tick ended takes over its
   observation as its last observation.
3. Every node takes its next life cycle transition, reading the observations of this
   pass and the life cycle state its parent reaches in this pass. A node takes at
   most one transition triggered by its own conditions per tick;
   transitions its parent forces on it always happen.

> **Note:** Life cycle callbacks run afterwards, once per change and in the order the
    changes happened, so no Python code runs between passes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart` | *(required)* | The statechart whose nodes are updated. |
| `_pass_budget` | `int` | `field(init=False)` | The most passes that may change `statechart` within one tick, `cramph.statechart.Statechart.pass_limit` extended by `cramph.statechart.Statechart.passes_per_nesting_level` for every nesting level it has. |
| `_nodes` | `list[StatechartNode]` | `field(init=False)` | Every node of `statechart`, in node order. |
| `_life_cycle_at_cycle_start` | `PassInput` | `field(init=False)` | See `PassInputKind.LIFE_CYCLE_AT_CYCLE_START`. |
| `_tick_observation` | `PassInput` | `field(init=False)` | See `PassInputKind.TICK_OBSERVATION`. |
| `_has_tick_observation` | `PassInput` | `field(init=False)` | See `PassInputKind.HAS_TICK_OBSERVATION`. |
| `_own_transition_taken` | `PassInput` | `field(init=False)` | See `PassInputKind.OWN_TRANSITION_TAKEN`. |
| `_compiled_pass` | `sm.CompiledFunction` | `field(init=False)` | One pass, compiled into one function by `compile`. |
| `_next_observation` | `NDArray[np.float64]` | `field(init=False)` | The observation of every node after the latest pass, a view on the pass output. |
| `_next_last_observation` | `NDArray[np.float64]` | `field(init=False)` | The last observation of every node after the latest pass, a view on the pass output. |
| `_next_life_cycle` | `NDArray[np.float64]` | `field(init=False)` | The life cycle state of every node after the latest pass, a view on the pass output. |
| `_next_own_transition_taken` | `NDArray[np.float64]` | `field(init=False)` | Whether every node took a transition triggered by its own conditions this tick, after the latest pass, a view on the pass output. |

#### `CompiledTick.compile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L233-L257`](../../../../../cramph/src/cramph/compiled_tick.py#L233-L257) (25 LOC)

```python
def compile(self) -> None
```

**Explanation:** Snapshots `self.statechart.nodes`, computes `_pass_budget` as `pass_limit + passes_per_nesting_level * max(node.depth)` to scale convergence headroom with hierarchy depth, allocates the four per-node `PassInput` arrays (`LIFE_CYCLE_AT_CYCLE_START`, `TICK_OBSERVATION`, `HAS_TICK_OBSERVATION`, `OWN_TRANSITION_TAKEN`), and invokes `_compile_pass()` to build and bind the compiled symbolic pass function.

**Contract (Docstring):** Builds one pass through the statechart, compiles it and binds its inputs
to the state arrays it reads, and to the world and float variable data of the
context of `statechart`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._has_tick_observation`, `self._life_cycle_at_cycle_start`, `self._nodes`, `self._own_transition_taken`, `self._pass_budget`, `self._tick_observation`
- Key calls: `self._compile_pass`, `PassInput.create`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiler.py:252 (StatechartCompiler._compile_tick)`

#### `CompiledTick._compile_pass`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L259-L307`](../../../../../cramph/src/cramph/compiled_tick.py#L259-L307) (49 LOC)

```python
def _compile_pass(self) -> None
```

**Explanation:** Assembles the ordered list of symbolic variable groups and their backing NumPy buffers—node life-cycle, observation, and last-observation state arrays, the four `PassInput` arrays, `context.world.state`, and `context.float_variable_data`—then compiles `_create_pass()` via `VariableParameters.from_lists(..., sparse=False)`. Binds every input buffer via `bind_args_to_memory_view` for zero-copy evaluation and splits the flat output buffer into four NumPy views (`_next_observation`, `_next_last_observation`, `_next_life_cycle`, `_next_own_transition_taken`).

**Contract (Docstring):** Compiles `_create_pass` and binds every input and output.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._compiled_pass`
- Key calls: `np.split`, `self._compiled_pass.evaluate`, `enumerate`, `self._compiled_pass.bind_args_to_memory_view`, `self._create_pass().compile`, `self._create_pass`, `VariableParameters.from_lists`, `context.world.state.get_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:257 (CompiledTick.compile)`

#### `CompiledTick._create_pass`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L309-L352`](../../../../../cramph/src/cramph/compiled_tick.py#L309-L352) (44 LOC)

```python
def _create_pass(self) -> sm.Vector
```

**Explanation:** Builds the symbolic `sm.Vector` representing one synchronous tick pass across all nodes by computing: (1) each node's pass `observations` from `_create_observation`, (2) `last_observations` (frozen once a node is terminated or started the tick terminated, otherwise updated to the new observation), (3) `next_life_cycles` and `forced_life_cycles` with `_read_this_pass_observations` substituting same-pass observations and derived condition variables, and (4) `own_transitions_taken` tracking whenever `next_life_cycle != forced_life_cycle`. Concatenates all four vectors into a single flat output vector for compilation.

**Returns:** `sm.Vector` — The observation, last observation, life cycle state and whether an own transition was taken of every node after one pass, concatenated in that order.

**Implementation Details:**
- Key calls: `sm.Vector`, `sm.logic_or`, `zip`, `list`, `len`, `self._read_this_pass_observations`, `self._create_next_life_cycles`, `sm.if_else`, `node.life_cycle_predicate_expression`, `LifeCyclePredicate.IS_TERMINATED.expression` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:292 (CompiledTick._compile_pass)`

#### `CompiledTick._create_observation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L354-L395`](../../../../../cramph/src/cramph/compiled_tick.py#L354-L395) (42 LOC)

```python
def _create_observation(self, *, node: StatechartNode, index: int) -> sm.Scalar
```

**Explanation:** Constructs the symbolic `sm.Scalar` observation expression for `node` at `index`, choosing `_tick_observation` when `_has_tick_observation` is set and otherwise substituting derived condition variables into `node._observation_expression`. Gates the result with `sm.if_cases` based on life-cycle state at cycle start and current pass: nodes running at tick start and still running/paused emit the fresh `observed` value, nodes paused at tick start and still running/paused retain `observation_variable`, nodes that stopped during the tick hold `last_observation`, and all other nodes observe `UNKNOWN`.

**Parameters:**
- `node`: `StatechartNode` — The node to build the observation for.
- `index`: `int` — The index of `node`.

**Returns:** `sm.Scalar` — What `node` observes after a pass.

**Implementation Details:**
- Key calls: `sm.if_cases`, `sm.logic_and`, `sm.logic_or`, `sm.Scalar.const_trinary_unknown`, `node.life_cycle_predicate_expression`, `LifeCyclePredicate.IS_PAUSED.expression`, `LifeCyclePredicate.IS_RUNNING.expression`, `sm.if_else`, `DerivedConditionVariable.substitute_in`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:316 (CompiledTick._create_pass)`

#### `CompiledTick._create_next_life_cycles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L397-L433`](../../../../../cramph/src/cramph/compiled_tick.py#L397-L433) (37 LOC)

```python
def _create_next_life_cycles(self) -> tuple[list[sm.Scalar], list[sm.Scalar]]
```

**Explanation:** Traverses nodes in ascending `node.depth` order (parents before children) and builds both the full next life-cycle expression (`_create_next_life_cycle`, gated by `~own_transition_taken`) and the parent-forced baseline (`create_life_cycle_forced_by_parent`). For every child node, substitutes `parent_node.life_cycle_variable` with the parent's already-computed `next_life_cycles[parent_node_index]` so a child never starts under a parent stopping in the same pass, returning both lists in node-index order.

**Contract (Docstring):** Builds the life cycle state every node reaches in a pass, reading the state its
parent reaches in the same pass, so a node never starts under a parent that stops
running in that pass.

Nodes are visited parents first but stored by node index, so an entry is
`None` only until its node is visited; none is left once every node is.

**Returns:** `tuple[list[sm.Scalar], list[sm.Scalar]]` — The life cycle state of every node, and the one its parent alone forces it into, see `cramph.node.StatechartNode.create_life_cycle_forced_by_parent`, both in node order.

**Implementation Details:**
- Key calls: `sorted`, `sm.Vector`, `self._create_next_life_cycle`, `sm.logic_not`, `node.create_life_cycle_forced_by_parent`, `life_cycles.substitute`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:334 (CompiledTick._create_pass)`

#### `CompiledTick._create_next_life_cycle`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L436-L451`](../../../../../cramph/src/cramph/compiled_tick.py#L436-L451) (16 LOC)

```python
@staticmethod
def _create_next_life_cycle(*, node: StatechartNode, own_transitions_allowed: sm.Scalar) -> sm.Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to build the life cycle state for.
- `own_transitions_allowed`: `sm.Scalar` — Whether `node` may still take a transition triggered by its own conditions.

**Returns:** `sm.Scalar` — The life cycle state `node` reaches in a pass.

**Implementation Details:**
- Key calls: `sm.if_eq_cases`, `node.create_lifecycle_transitions(own_transitions_allowed=own_transitions_allowed).as_cases`, `node.create_lifecycle_transitions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:418 (CompiledTick._create_next_life_cycles)`

#### `CompiledTick._read_this_pass_observations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L453-L472`](../../../../../cramph/src/cramph/compiled_tick.py#L453-L472) (20 LOC)

```python
def _read_this_pass_observations(self, *, life_cycles: sm.Vector, observations: list[sm.Scalar], last_observations: list[sm.Scalar]) -> sm.Vector
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `life_cycles`: `sm.Vector` — Life cycle transitions whose conditions still read predicates.
- `observations`: `list[sm.Scalar]` — The observation of every node after the pass.
- `last_observations`: `list[sm.Scalar]` — The last observation of every node after the pass.

**Returns:** `sm.Vector` — `life_cycles` with every predicate replaced by what it reads, and every observation read in the state this pass computes.

**Implementation Details:**
- Key calls: `life_cycles.substitute`, `DerivedConditionVariable.substitute_in`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:335 (CompiledTick._create_pass)`

#### `CompiledTick.settle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L474-L509`](../../../../../cramph/src/cramph/compiled_tick.py#L474-L509) (36 LOC)

```python
def settle(self) -> list[LifeCycleChange]
```

**Explanation:** Executes one full synchronous tick: drains and applies `take_requested_resets()` (recording `LifeCycleChange` entries and setting `own_transition_taken=1` for reset nodes so they cannot restart until the next tick), snapshots `life_cycle_at_cycle_start`, and calls `_collect_tick_observations()` once for every node running at tick start. Repeatedly evaluates `_compiled_pass` until `_latest_pass_changed_anything()` is `False`, committing each pass's outputs and collecting life-cycle changes while checking `visited_states` byte snapshots and `_pass_budget` to raise `TickDoesNotSettleError` on oscillation cycles or non-convergence.

**Contract (Docstring):** Puts every node a reset was requested for back to not started, see
`cramph.statechart.Statechart.request_reset`, then runs passes until
neither a life cycle state nor an observation changes, writing the result of
every pass into the statechart.

A node reset this way counts as having taken its own transition, so it starts on
the next tick at the earliest.

**Returns:** `list[LifeCycleChange]` — Every life cycle change, in the order it happened.

**Implementation Details:**
- Key calls: `self._raise_does_not_settle`, `range`, `self._latest_pass_changed_anything`, `visited_states.add`, `self._current_state`, `self._state_after_latest_pass`, `changes.extend`, `self._life_cycle_changes_of_latest_pass`, `self._take_over_latest_pass`, `self._compiled_pass.evaluate` (+6 more)
- Raises: `TickDoesNotSettleError` (If a pass returns the statechart to a state it already had in this tick, which it would then never leave, or if more passes than `_pass_budget` change it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:883 (Statechart.tick)`

#### `CompiledTick._reset_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L511-L530`](../../../../../cramph/src/cramph/compiled_tick.py#L511-L530) (20 LOC)

```python
def _reset_nodes(self, *, nodes: list[StatechartNode]) -> list[LifeCycleChange]
```

**Explanation:** Writes not started as the life cycle state of `nodes`.

**Parameters:**
- `nodes`: `list[StatechartNode]` — The nodes to reset.

**Returns:** `list[LifeCycleChange]` — The change of every node of `nodes` that had started.

**Implementation Details:**
- Key calls: `LifeCycleChange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:490 (CompiledTick.settle)`

#### `CompiledTick._raise_does_not_settle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L532-L542`](../../../../../cramph/src/cramph/compiled_tick.py#L532-L542) (11 LOC)

```python
def _raise_does_not_settle(self, *, passes_taken: int) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `passes_taken`: `int` — The passes that changed the statechart so far.

**Returns:** `None`

**Implementation Details:**
- Key calls: `TickDoesNotSettleError`, `self._nodes_changed_by_latest_pass`
- Raises: `TickDoesNotSettleError` (Always, naming the nodes the latest pass changed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:505 (CompiledTick.settle)`, `cramph/src/cramph/compiled_tick.py:509 (CompiledTick.settle)`

#### `CompiledTick._current_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L544-L556`](../../../../../cramph/src/cramph/compiled_tick.py#L544-L556) (13 LOC)

```python
def _current_state(self) -> bytes
```

**Explanation:** Implementation defined in source.

**Returns:** `bytes` — Everything a pass reads that passes change, as one value that can be compared and remembered.

**Implementation Details:**
- Key calls: `b''.join`, `self.statechart.life_cycle_state.data.tobytes`, `self.statechart.observation_state.data.tobytes`, `self.statechart.last_observation_state.data.tobytes`, `self._own_transition_taken.data.tobytes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:503 (CompiledTick.settle)`

#### `CompiledTick._state_after_latest_pass`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L558-L569`](../../../../../cramph/src/cramph/compiled_tick.py#L558-L569) (12 LOC)

```python
def _state_after_latest_pass(self) -> bytes
```

**Explanation:** Implementation defined in source.

**Returns:** `bytes` — What `_current_state` becomes once the latest pass is taken over.

**Implementation Details:**
- Key calls: `b''.join`, `self._next_life_cycle.tobytes`, `self._next_observation.tobytes`, `self._next_last_observation.tobytes`, `self._next_own_transition_taken.tobytes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:504 (CompiledTick.settle)`

#### `CompiledTick._latest_pass_changed_anything`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L571-L585`](../../../../../cramph/src/cramph/compiled_tick.py#L571-L585) (15 LOC)

```python
def _latest_pass_changed_anything(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the latest pass changed a life cycle state, an observation or a last observation.

**Implementation Details:**
- Key calls: `np.array_equal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:501 (CompiledTick.settle)`

#### `CompiledTick._nodes_changed_by_latest_pass`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L587-L600`](../../../../../cramph/src/cramph/compiled_tick.py#L587-L600) (14 LOC)

```python
def _nodes_changed_by_latest_pass(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — The nodes whose life cycle state, observation or last observation the latest pass changed, in node order.

**Implementation Details:**
- Key calls: `np.flatnonzero`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:541 (CompiledTick._raise_does_not_settle)`

#### `CompiledTick._take_over_latest_pass`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L602-L612`](../../../../../cramph/src/cramph/compiled_tick.py#L602-L612) (11 LOC)

```python
def _take_over_latest_pass(self) -> None
```

**Explanation:** Writes the result of the latest pass into the states the next pass reads.

**Returns:** `None`

**Implementation Details:**
- Key calls: `np.copyto`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:507 (CompiledTick.settle)`

#### `CompiledTick._collect_tick_observations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L614-L629`](../../../../../cramph/src/cramph/compiled_tick.py#L614-L629) (16 LOC)

```python
def _collect_tick_observations(self) -> None
```

**Explanation:** Calls `cramph.node.StatechartNode.on_tick`
once for every node running at the start of the tick and keeps what it
returned for the passes.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._nodes[index].on_tick`, `np.flatnonzero`, `float`, `self._has_tick_observation.data.fill`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:497 (CompiledTick.settle)`

#### `CompiledTick._life_cycle_changes_of_latest_pass`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/compiled_tick.py:L631-L643`](../../../../../cramph/src/cramph/compiled_tick.py#L631-L643) (13 LOC)

```python
def _life_cycle_changes_of_latest_pass(self) -> list[LifeCycleChange]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[LifeCycleChange]` — The life cycle changes of the latest pass, in node order.

**Implementation Details:**
- Key calls: `LifeCycleChange`, `LifeCycleValue`, `int`, `np.flatnonzero`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:506 (CompiledTick.settle)`
