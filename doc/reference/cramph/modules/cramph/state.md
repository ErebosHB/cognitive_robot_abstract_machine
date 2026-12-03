[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.state`

- **Source:** [`cramph/src/cramph/state.py`](../../../../../cramph/src/cramph/state.py) (277 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 4 classes, 0 top-level functions, 28 total functions/methods (25 active, 0 test-only, 3 unreferenced)

## Overview

Implements the NumPy-backed mutable node-to-scalar state mappings of a `Statechart`: abstract `State` plus concrete `LifeCycleState` (default `NOT_STARTED`), `ObservationState` (default `UNKNOWN`), and `LastObservationState` (default `UNKNOWN`). Stores values in a single contiguous `NDArray[np.float64]` indexed by `StatechartNode.index` for zero-copy binding in `CompiledTick`, providing `snapshot()`, `copy_covering_every_node()`, JSON serialization, and typed enum access.

> **Module docstring:** The states a statechart keeps for each of its nodes: their life cycle and their
observations.

## Contents

- **Classes:** [`State`](#class-state) (21 methods), [`LifeCycleState`](#class-lifecyclestate) (3 methods), [`ObservationState`](#class-observationstate) (2 methods), [`LastObservationState`](#class-lastobservationstate) (2 methods)

## Classes

### Class `State`

**Source:** [`cramph/src/cramph/state.py:L41-L201`](../../../../../cramph/src/cramph/state.py#L41-L201) | **Bases:** `MutableMapping[StatechartNode, float]`, `SubclassJSONSerializer`, `ABC` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False)` | **Class references:** 3 prod, 0 test

Maps every node of a statechart to a scalar value, backed by a single contiguous
array indexed by `StatechartNode.index`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart` | *(required)* | The statechart whose nodes are the keys of this mapping. |
| `data` | `NDArray[np.float64]` | `field(default_factory=lambda: np.array([], dtype=np.float64))` | One entry per node, ordered by `StatechartNode.index`. |

#### `State.default_value`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state.py:L61-L64`](../../../../../cramph/src/cramph/state.py#L61-L64) (4 LOC)

```python
@classproperty
@abstractmethod
def default_value(cls) -> float
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `float` — The value a node has before anything changed it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Overridden by: `cramph.state.LifeCycleState.default_value`, `cramph.state.ObservationState.default_value`, `cramph.state.LastObservationState.default_value`
- Intra-package callers: `cramph/src/cramph/state.py:71 (State.append_default_value)`, `cramph/src/cramph/state.py:163 (State.copy_covering_every_node)`
- Test references: `test/cramph_test/test_statechart/test_state.py:35 (TestStateCoveringNodesThatJoinedLater.test_nodes_that_joined_later_hold_the_default_value)`, `test/cramph_test/test_statechart/test_state.py:39 (TestStateCoveringNodesThatJoinedLater.test_nodes_that_joined_later_hold_the_default_value)`

#### `State.append_default_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state.py:L66-L71`](../../../../../cramph/src/cramph/state.py#L66-L71) (6 LOC)

```python
def append_default_value(self) -> None
```

**Explanation:** Appends `default_value` to `data`, keeping it in sync with a newly
added node.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.data`
- Key calls: `np.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:583 (Statechart._register_node)`, `cramph/src/cramph/statechart.py:584 (Statechart._register_node)`, `cramph/src/cramph/statechart.py:585 (Statechart._register_node)`

#### `State.life_cycle_symbols`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/state.py:L73-L77`](../../../../../cramph/src/cramph/state.py#L73-L77) (5 LOC)

```python
def life_cycle_symbols(self) -> list[LifeCycleVariable]
```

**Explanation:** Returns `[node.life_cycle_variable for node in self.statechart.nodes]` in node-index order, exposing the ordered list of symbolic life-cycle variables backing the state array for external symbolic compilers such as `giskardpy`.

**Returns:** `list[LifeCycleVariable]` — The life cycle variable of every node, in node order.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:194 (MotionControl._compile_qp_controller)`

#### `State.observation_symbols`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cramph/src/cramph/state.py:L79-L83`](../../../../../cramph/src/cramph/state.py#L79-L83) (5 LOC)

```python
def observation_symbols(self) -> list[ObservationVariable]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ObservationVariable]` — The observation variable of every node, in node order.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `State.last_observation_symbols`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cramph/src/cramph/state.py:L85-L89`](../../../../../cramph/src/cramph/state.py#L85-L89) (5 LOC)

```python
def last_observation_symbols(self) -> list[LastObservationVariable]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[LastObservationVariable]` — The last observation variable of every node, in node order.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `State.__getitem__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state.py:L91-L96`](../../../../../cramph/src/cramph/state.py#L91-L96) (6 LOC)

```python
def __getitem__(self, node: StatechartNode) -> float
```

**Explanation:** Retrieves an element or slice by key/index.

**Parameters:**
- `node`: `StatechartNode` — The node to look up.

**Returns:** `float` — The value stored for `node`, read from `data` at `StatechartNode.index`.

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `cramph.state.LifeCycleState.__getitem__`, `cramph.state.ObservationState.__getitem__`, `cramph.state.LastObservationState.__getitem__`
- Intra-package callers: `cramph/src/cramph/state.py:223 (LifeCycleState.__getitem__)`, `cramph/src/cramph/state.py:253 (ObservationState.__getitem__)`, `cramph/src/cramph/state.py:277 (LastObservationState.__getitem__)`

#### `State.__setitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state.py:L98-L105`](../../../../../cramph/src/cramph/state.py#L98-L105) (8 LOC)

```python
def __setitem__(self, node: StatechartNode, value: float) -> None
```

**Explanation:** Writes `value` into `data` at `node`'s `StatechartNode.index`.

**Parameters:**
- `node`: `StatechartNode` — The node to write the value for.
- `value`: `float` — The value to store.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `State.__delitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state.py:L107-L116`](../../../../../cramph/src/cramph/state.py#L107-L116) (10 LOC)

```python
def __delitem__(self, node: StatechartNode) -> None
```

**Explanation:** Removes the entry for `node` from `data`.

> **Warning:** This shifts the indices of all nodes after `node`, but does not update
    their `StatechartNode.index`, so the state and the nodes fall out of sync.

**Parameters:**
- `node`: `StatechartNode` — The node whose entry to remove.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.data`
- Key calls: `np.delete`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `State.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state.py:L118-L119`](../../../../../cramph/src/cramph/state.py#L118-L119) (2 LOC)

```python
def __iter__(self) -> Iterator[StatechartNode]
```

**Explanation:** Implements `MutableMapping.__iter__` by returning an iterator over `self.statechart.nodes` in index order.

**Returns:** `Iterator[StatechartNode]`

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `State.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state.py:L121-L122`](../../../../../cramph/src/cramph/state.py#L121-L122) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Implements `MutableMapping.__len__` by returning `self.data.shape[0]`, the number of nodes recorded in this state array (which for historical snapshots may be smaller than the current statechart node count).

**Returns:** `int`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `State.keys`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state.py:L124-L128`](../../../../../cramph/src/cramph/state.py#L124-L128) (5 LOC)

```python
def keys(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — All nodes of the statechart, i.e. the keys of this mapping.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/state.py:140 (State.values)`, `cramph/src/cramph/state_history.py:117 (StateHistoryItem.__repr__)`, `cramph/src/cramph/state_history.py:324 (StateHistory._life_cycle_changes_of_latest_item)`

#### `State.items`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state.py:L130-L134`](../../../../../cramph/src/cramph/state.py#L130-L134) (5 LOC)

```python
def items(self) -> list[tuple[StatechartNode, float]]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[tuple[StatechartNode, float]]` — (node, value) pairs for every node of the statechart.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/state.py:188 (State.__str__)`, `cramph/src/cramph/state.py:229 (LifeCycleState.__str__)`

#### `State.values`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cramph/src/cramph/state.py:L136-L140`](../../../../../cramph/src/cramph/state.py#L136-L140) (5 LOC)

```python
def values(self) -> list[float]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[float]` — The value of every node, in node order.

**Implementation Details:**
- Key calls: `self.keys`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `State.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state.py:L142-L143`](../../../../../cramph/src/cramph/state.py#L142-L143) (2 LOC)

```python
def __contains__(self, node: StatechartNode) -> bool
```

**Explanation:** Implements membership testing by checking whether `node` is present in `self.statechart.nodes`.

**Parameters:**
- `node`: `StatechartNode`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `State.snapshot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state.py:L145-L153`](../../../../../cramph/src/cramph/state.py#L145-L153) (9 LOC)

```python
def snapshot(self) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — A state over the same nodes of the same `statechart`, holding a copy of the current values that later changes to this state leave alone.

**Implementation Details:**
- Key calls: `self.__class__`, `self.data.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `cramph/src/cramph/state_history.py:63 (StateHistoryItem.__post_init__)`, `cramph/src/cramph/state_history.py:64 (StateHistoryItem.__post_init__)`
- Test references: `test/cramph_test/test_statechart/test_state.py:29 (TestStateCoveringNodesThatJoinedLater.test_nodes_that_joined_later_hold_the_default_value)`, `test/cramph_test/test_statechart/test_state.py:30 (TestStateCoveringNodesThatJoinedLater.test_nodes_that_joined_later_hold_the_default_value)`, `test/cramph_test/test_statechart/test_state_history_observers.py:491 (test_a_state_snapshot_reads_its_values_against_the_same_statechart)`, `test/cramph_test/test_statechart/test_state_history_observers.py:504 (test_a_state_snapshot_keeps_its_values_when_the_state_changes)`

#### `State.copy_covering_every_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state.py:L155-L164`](../../../../../cramph/src/cramph/state.py#L155-L164) (10 LOC)

```python
def copy_covering_every_node(self) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — A copy holding the value of every node this state records, and `default_value` for every node that joined `statechart` since.

**Implementation Details:**
- Key calls: `self.__class__`, `np.append`, `np.full`, `float`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `cramph/src/cramph/orm/model.py:175 (StatechartMapping.to_domain_object)`, `cramph/src/cramph/orm/model.py:172 (StatechartMapping.to_domain_object)`
- Test references: `test/cramph_test/test_statechart/test_state.py:33 (TestStateCoveringNodesThatJoinedLater.test_nodes_that_joined_later_hold_the_default_value)`, `test/cramph_test/test_statechart/test_state.py:37 (TestStateCoveringNodesThatJoinedLater.test_nodes_that_joined_later_hold_the_default_value)`

#### `State.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/state.py:L166-L170`](../../../../../cramph/src/cramph/state.py#L166-L170) (5 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON representation of the base class, extended with the raw `data` array.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `self.data.tolist`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `State._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/state.py:L173-L185`](../../../../../cramph/src/cramph/state.py#L173-L185) (13 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Reconstruct a state from its JSON representation.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict, as produced by `to_json`.
- `**kwargs`: `Any` — Must contain the owning `statechart`.

**Returns:** `Self` — The deserialized state.

**Implementation Details:**
- Key calls: `cls`, `np.array`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `State.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state.py:L187-L188`](../../../../../cramph/src/cramph/state.py#L187-L188) (2 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats the mapping as a stringified dictionary `{node.name: value}` over `self.items()` for readable debugging output.

**Returns:** `str`

**Implementation Details:**
- Key calls: `str`, `self.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `cramph.state.LifeCycleState.__str__`

#### `State.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state.py:L190-L191`](../../../../../cramph/src/cramph/state.py#L190-L191) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Delegates directly to `str(self)` so interactive shells and assertion diffs render node names alongside their values.

**Returns:** `str`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `State.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state.py:L193-L201`](../../../../../cramph/src/cramph/state.py#L193-L201) (9 LOC)

```python
def __eq__(self, other: Self) -> bool
```

**Explanation:** > **Note:** The owning `statechart` is not compared.

**Parameters:**
- `other`: `Self` — The object to compare against.

**Returns:** `bool` — True if `other` is a `State` with the same `data`.

**Implementation Details:**
- Key calls: `np.array_equal`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `LifeCycleState`

**Source:** [`cramph/src/cramph/state.py:L205-L231`](../../../../../cramph/src/cramph/state.py#L205-L231) | **Bases:** `State` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False)` | **Class references:** 7 prod, 3 test

The life cycle state of every node in a statechart, see
`cramph.statechart.Statechart`.

#### `LifeCycleState.default_value`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/state.py:L212-L216`](../../../../../cramph/src/cramph/state.py#L212-L216) (5 LOC)

```python
@classproperty
def default_value(cls) -> LifeCycleValue
```

**Explanation:** Class-level property returning `LifeCycleValue.NOT_STARTED`.

**Returns:** `LifeCycleValue` — Not started, which every node starts out as.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.state.State.default_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.state.State.default_value`

#### `LifeCycleState.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/state.py:L218-L223`](../../../../../cramph/src/cramph/state.py#L218-L223) (6 LOC)

```python
def __getitem__(self, node: StatechartNode) -> LifeCycleValue
```

**Explanation:** Retrieves an element or slice by key/index.

**Parameters:**
- `node`: `StatechartNode` — The node to look up.

**Returns:** `LifeCycleValue` — The life cycle state of `node`, as a `LifeCycleValue` member.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `LifeCycleValue`, `super().__getitem__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.state.State.__getitem__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.state.State.__getitem__`

#### `LifeCycleState.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state.py:L225-L231`](../../../../../cramph/src/cramph/state.py#L225-L231) (7 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Overrides `State.__str__` to format values as human-readable `LifeCycleValue` enum member names (`NOT_STARTED`, `RUNNING`, `SUCCEEDED`, etc.) rather than raw numeric floats.

**Returns:** `str`

**Implementation Details:**
- Key calls: `str`, `LifeCycleValue`, `self.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.state.State.__str__`

### Class `ObservationState`

**Source:** [`cramph/src/cramph/state.py:L235-L253`](../../../../../cramph/src/cramph/state.py#L235-L253) | **Bases:** `State` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False)` | **Class references:** 7 prod, 3 test

The observation state of every node in a statechart, see
`cramph.statechart.Statechart`.

#### `ObservationState.default_value`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/state.py:L242-L246`](../../../../../cramph/src/cramph/state.py#L242-L246) (5 LOC)

```python
@classproperty
def default_value(cls) -> ObservationStateValue
```

**Explanation:** Class-level property returning `ObservationStateValue.UNKNOWN`.

**Returns:** `ObservationStateValue` — Unknown, because a node that is not running is not observing.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.state.State.default_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.state.State.default_value`

#### `ObservationState.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/state.py:L248-L253`](../../../../../cramph/src/cramph/state.py#L248-L253) (6 LOC)

```python
def __getitem__(self, node: StatechartNode) -> ObservationStateValue
```

**Explanation:** Retrieves an element or slice by key/index.

**Parameters:**
- `node`: `StatechartNode` — The node to look up.

**Returns:** `ObservationStateValue` — What `node` observes, as an `ObservationStateValue` member.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `ObservationStateValue`, `super().__getitem__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.state.State.__getitem__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.state.State.__getitem__`

### Class `LastObservationState`

**Source:** [`cramph/src/cramph/state.py:L257-L277`](../../../../../cramph/src/cramph/state.py#L257-L277) | **Bases:** `State` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False)` | **Class references:** 3 prod, 0 test

The observation every node of a statechart took most recently.

.. seealso:: `cramph.node.StatechartNode.last_observation`

#### `LastObservationState.default_value`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/state.py:L265-L269`](../../../../../cramph/src/cramph/state.py#L265-L269) (5 LOC)

```python
@classproperty
def default_value(cls) -> ObservationStateValue
```

**Explanation:** Class-level property returning `ObservationStateValue.UNKNOWN`.

**Returns:** `ObservationStateValue` — Unknown, because a node that has not started has not observed anything.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.state.State.default_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.state.State.default_value`

#### `LastObservationState.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/state.py:L271-L277`](../../../../../cramph/src/cramph/state.py#L271-L277) (7 LOC)

```python
def __getitem__(self, node: StatechartNode) -> ObservationStateValue
```

**Explanation:** Retrieves an element or slice by key/index.

**Parameters:**
- `node`: `StatechartNode` — The node to look up.

**Returns:** `ObservationStateValue` — What `node` observed most recently, as an `ObservationStateValue` member.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `ObservationStateValue`, `super().__getitem__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.state.State.__getitem__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.state.State.__getitem__`
