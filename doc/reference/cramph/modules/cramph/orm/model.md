[Master Index](../../../../README.md) / [Package Guide (`cramph`)](../../../README.md)

# Module `cramph.orm.model`

- **Source:** [`cramph/src/cramph/orm/model.py`](../../../../../../cramph/src/cramph/orm/model.py) (182 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 2 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements custom `krrood.ormatic` `AlternativeMapping` persistence for `Statechart` (`StatechartMapping`) and tick snapshots (`NodeStatesAtTick`). Because a `Statechart` constructs its nodes, transition conditions, and state history dynamically rather than taking them as constructor arguments, `StatechartMapping` persists the expanded graph structure as `Statechart.to_json()` text alongside per-tick `NodeStatesAtTick` arrays and restores the statechart, latest state arrays, and `rx_graph` transition edges against a pre-built `World`.

> **Module docstring:** The mappings ORMatic cannot derive from cramph's classes on its own: a statechart keeps
its nodes, the conditions of their transitions and the history of its state in fields it
builds itself rather than takes as arguments.

## Contents

- **Classes:** [`NodeStatesAtTick`](#class-nodestatesattick) (2 methods), [`StatechartMapping`](#class-statechartmapping) (3 methods)

## Classes

### Class `NodeStatesAtTick`

**Source:** [`cramph/src/cramph/orm/model.py:L30-L102`](../../../../../../cramph/src/cramph/orm/model.py#L30-L102) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The life cycle and observation value of every node of a statechart at one tick, as a
`cramph.state_history.StateHistoryItem` records them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tick_count` | `int` | *(required)* | The number of ticks run when the values were recorded. |
| `life_cycle_values` | `list[float]` | *(required)* | The life cycle value of every node that had joined the statechart by then, in index order. |
| `observation_values` | `list[float]` | *(required)* | The observation value of every node that had joined the statechart by then, in index order. |
| `cancelling_node_index` | `int \| None` | `None` | The index of the node whose cancellation ended the statechart with these values, None if they did not end it. |
| `cancellation_error` | `Exception \| None` | `None` | The exception the cancellation ended the statechart with, None if the values did not end it. |

#### `NodeStatesAtTick.from_item`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/orm/model.py:L66-L79`](../../../../../../cramph/src/cramph/orm/model.py#L66-L79) (14 LOC)

```python
@classmethod
def from_item(cls, *, item: StateHistoryItem) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `item`: `StateHistoryItem` — A snapshot of a statechart's state.

**Returns:** `Self` — The values the snapshot holds.

**Implementation Details:**
- Key calls: `cls`, `item.life_cycle_state.data.tolist`, `item.observation_state.data.tolist`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/orm/model.py:150 (StatechartMapping.from_domain_object)`

#### `NodeStatesAtTick.item_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/orm/model.py:L81-L102`](../../../../../../cramph/src/cramph/orm/model.py#L81-L102) (22 LOC)

```python
def item_of(self, *, statechart: Statechart) -> StateHistoryItem
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statechart`: `Statechart` — The statechart whose nodes the values belong to.

**Returns:** `StateHistoryItem` — The snapshot holding the values.

**Implementation Details:**
- Key calls: `StateHistoryItem`, `LifeCycleState`, `np.array`, `ObservationState`, `statechart.get_node_by_index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/orm/model.py:167 (StatechartMapping.to_domain_object)`

### Class `StatechartMapping`

**Source:** [`cramph/src/cramph/orm/model.py:L109-L182`](../../../../../../cramph/src/cramph/orm/model.py#L109-L182) | **Bases:** `AlternativeMapping[Statechart]` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 0 test

A statechart with its nodes, the conditions of their transitions and the history of
its state; it is read back in its current state, without expanding a node again.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `StatechartContext` | *(required)* | The context the statechart was built and ticked in. |
| `pass_limit` | `int` | *(required)* | See `cramph.statechart.Statechart.pass_limit`. |
| `passes_per_nesting_level` | `int` | *(required)* | See `cramph.statechart.Statechart.passes_per_nesting_level`. |
| `structure` | `str` | *(required)* | The nodes, the conditions of their transitions and the children of every composite node, as the JSON text `cramph.statechart.Statechart.to_json` writes, naming the entities of the context's world by their id. |
| `state_history` | `list[NodeStatesAtTick]` | *(required)* | The state of the statechart at every tick it changed at, in the order of the ticks. |

#### `StatechartMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/orm/model.py:L143-L153`](../../../../../../cramph/src/cramph/orm/model.py#L143-L153) (11 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Statechart) -> Self
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Statechart` — The source object.

**Returns:** `Self` — A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`, `json.dumps`, `obj.to_json`, `NodeStatesAtTick.from_item`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`

#### `StatechartMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/orm/model.py:L155-L178`](../../../../../../cramph/src/cramph/orm/model.py#L155-L178) (24 LOC)

```python
def to_domain_object(self) -> Statechart
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Statechart` — The constructed domain object.

**Implementation Details:**
- Key calls: `statechart.compiler.add_transitions`, `latest.life_cycle_state.copy_covering_every_node`, `latest.observation_state.copy_covering_every_node`, `statechart.state_history.append`, `states.item_of`, `Statechart.from_json`, `json.loads`, `WorldEntityWithIDKwargsTracker.from_world(world).create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`

#### `StatechartMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/orm/model.py:L181-L182`](../../../../../../cramph/src/cramph/orm/model.py#L181-L182) (2 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`):** A list of other classes that have to be built before this one in the `from_dao`
algorithm.

The types inside the list are the domain types, not the data access objects nor
the alternative mappings.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[type]` — Returns `[World]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`
