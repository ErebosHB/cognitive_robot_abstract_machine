[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.statechart_changes`

- **Source:** [`cramph/src/cramph/statechart_changes.py`](../../../../../cramph/src/cramph/statechart_changes.py) (830 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 21 classes, 0 top-level functions, 54 total functions/methods (52 active, 0 test-only, 2 unreferenced)

## Overview

Implements structured, JSON-serializable delta recording and replay for runtime statechart mutations (`StatechartChange`, `StatechartChangeBlock`, `StructureChangeRecorderInStatechart`, `StructureCounterparts`). Captures `NodeAddition`, `NodeRemoval`, `ResetRequest`, `RebuildRequest`, `ChildrenChange`, `ChosenChildrenChange`, and `ConditionChange`, coalescing deferred child/condition edits via `PendingChange` until referenced nodes join and sorting every closed block by `ChangeApplicationOrder` (additions -> children -> conditions -> chosen children -> removals/requests) so remote copies (such as `ReportedStatechart` and ROS bridges) replay exact edits without re-expanding composites.

> **Module docstring:** The changes to the structure of a statechart and their recording, so that another copy
of the statechart can repeat them without expanding any node again.

## Contents

- **Classes:** [`StatechartChangeJSONKey`](#class-statechartchangejsonkey) (0 methods), [`ChangeApplicationOrder`](#class-changeapplicationorder) (0 methods), [`StructureCounterparts`](#class-structurecounterparts) (2 methods), [`StatechartChange`](#class-statechartchange) (4 methods), [`ChangeOfNode`](#class-changeofnode) (2 methods), [`NodeAddition`](#class-nodeaddition) (4 methods), [`NodeRemoval`](#class-noderemoval) (2 methods), [`ResetRequest`](#class-resetrequest) (3 methods), [`RebuildRequest`](#class-rebuildrequest) (3 methods), [`ChangeNamingChildren`](#class-changenamingchildren) (2 methods), [`ChildrenChange`](#class-childrenchange) (2 methods), [`ChosenChildrenChange`](#class-chosenchildrenchange) (3 methods), [`ConditionChange`](#class-conditionchange) (4 methods), [`PendingChange`](#class-pendingchange) (3 methods), [`PendingChangeIdentity`](#class-pendingchangeidentity) (0 methods), [`PendingConditionChangeIdentity`](#class-pendingconditionchangeidentity) (0 methods), [`PendingChildrenChange`](#class-pendingchildrenchange) (2 methods), [`PendingChosenChildrenChange`](#class-pendingchosenchildrenchange) (2 methods), [`PendingConditionChange`](#class-pendingconditionchange) (3 methods), [`StatechartChangeBlock`](#class-statechartchangeblock) (4 methods), [`StructureChangeRecorderInStatechart`](#class-structurechangerecorderinstatechart) (9 methods)

## Classes

### Class `StatechartChangeJSONKey`

**Source:** [`cramph/src/cramph/statechart_changes.py:L38-L62`](../../../../../cramph/src/cramph/statechart_changes.py#L38-L62) | **Bases:** `StrEnum` | **Class references:** 11 prod, 0 test

Keys a serialized change of a statechart carries.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ChangeApplicationOrder`

**Source:** [`cramph/src/cramph/statechart_changes.py:L65-L98`](../../../../../cramph/src/cramph/statechart_changes.py#L65-L98) | **Bases:** `IntEnum` | **Class references:** 15 prod, 0 test

The order in which the kinds of change of one block are applied.

Nodes join first, so that children and conditions can name them, and leave only once
nothing names them any more. Changes of the same order keep the order they were
recorded in.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StructureCounterparts`

**Source:** [`cramph/src/cramph/statechart_changes.py:L105-L145`](../../../../../cramph/src/cramph/statechart_changes.py#L105-L145) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

One structure counterpart for every node the changes of a block name, see
`cramph.node.StatechartNode.create_structure_counterpart`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_counterparts_by_node_id` | `dict[str, StatechartNode]` | `field(default_factory=dict, init=False, repr=False)` | The counterparts created so far, by the id they share with their node. |

#### `StructureCounterparts.get_counterpart`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L118-L126`](../../../../../cramph/src/cramph/statechart_changes.py#L118-L126) (9 LOC)

```python
def get_counterpart(self, *, node: StatechartNode) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode`

**Returns:** `StatechartNode` — The structure counterpart of `node`, created on the first request.

**Implementation Details:**
- Key calls: `node.create_structure_counterpart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart_changes.py:142 (StructureCounterparts.substitute_counterparts)`, `cramph/src/cramph/statechart_changes.py:136 (StructureCounterparts.substitute_counterparts)`

#### `StructureCounterparts.substitute_counterparts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L128-L145`](../../../../../cramph/src/cramph/statechart_changes.py#L128-L145) (18 LOC)

```python
def substitute_counterparts(self, *, value: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — The value of a field of a change.

**Returns:** `Any` — `value` with every node it is or holds, and every node a condition it is reads, replaced by its structure counterpart.

**Implementation Details:**
- Recursive implementation.
- Key calls: `self.get_counterpart`, `self.substitute_counterparts`, `DerivedConditionVariable.reading_counterparts`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart_changes.py:194 (StatechartChange.create_structure_copy)`

### Class `StatechartChange`

**Source:** [`cramph/src/cramph/statechart_changes.py:L152-L200`](../../../../../cramph/src/cramph/statechart_changes.py#L152-L200) | **Bases:** `SubclassJSONSerializer`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

One change to the structure of a statechart, naming its nodes by their id when it is
serialized.

#### `StatechartChange.application_order`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cramph/src/cramph/statechart_changes.py:L160-L164`](../../../../../cramph/src/cramph/statechart_changes.py#L160-L164) (5 LOC)

```python
@classproperty
@abstractmethod
def application_order(cls) -> ChangeApplicationOrder
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `ChangeApplicationOrder` — When a change of this kind is applied, relative to the other changes of its block.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `cramph.statechart_changes.NodeAddition.application_order`, `cramph.statechart_changes.NodeRemoval.application_order`, `cramph.statechart_changes.ResetRequest.application_order`, `cramph.statechart_changes.RebuildRequest.application_order`, `cramph.statechart_changes.ChildrenChange.application_order`, `cramph.statechart_changes.ChosenChildrenChange.application_order`, `cramph.statechart_changes.ConditionChange.application_order`

#### `StatechartChange.is_kept_in_structure_copies`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L167-L174`](../../../../../cramph/src/cramph/statechart_changes.py#L167-L174) (8 LOC)

```python
@classproperty
def is_kept_in_structure_copies(cls) -> bool
```

**Explanation:** Class-level property returning `True`.

**Returns:** `bool` — Whether a structure copy of the statechart, see `cramph.statechart.Statechart.create_structure_copy`, holds a change of this kind. A structure copy holds the nodes, how they nest and the conditions of their transitions, not what only running them needs.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.statechart_changes.ResetRequest.is_kept_in_structure_copies`, `cramph.statechart_changes.RebuildRequest.is_kept_in_structure_copies`, `cramph.statechart_changes.ChosenChildrenChange.is_kept_in_structure_copies`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:655 (StatechartChangeBlock.create_structure_copy)`

#### `StatechartChange.apply`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L177-L183`](../../../../../cramph/src/cramph/statechart_changes.py#L177-L183) (7 LOC)

```python
@abstractmethod
def apply(self, *, statechart: Statechart) -> None
```

**Explanation:** Makes the same change to `statechart`, without expanding any node.

**Parameters:**
- `statechart`: `Statechart` — The statechart to change, which holds every node the change names, apart from the node a `NodeAddition` adds.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.statechart_changes.NodeAddition.apply`, `cramph.statechart_changes.NodeRemoval.apply`, `cramph.statechart_changes.ResetRequest.apply`, `cramph.statechart_changes.RebuildRequest.apply`, `cramph.statechart_changes.ChildrenChange.apply`, `cramph.statechart_changes.ChosenChildrenChange.apply`, `cramph.statechart_changes.ConditionChange.apply`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:642 (StatechartChangeBlock.apply)`

#### `StatechartChange.create_structure_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L185-L200`](../../../../../cramph/src/cramph/statechart_changes.py#L185-L200) (16 LOC)

```python
def create_structure_copy(self, *, counterparts: StructureCounterparts) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `counterparts`: `StructureCounterparts` — The counterparts the changes of one block share.

**Returns:** `Self` — The same change made to the structure counterparts of the nodes it names.

**Implementation Details:**
- Key calls: `self.__class__`, `counterparts.substitute_counterparts`, `getattr`, `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:653 (StatechartChangeBlock.create_structure_copy)`

### Class `ChangeOfNode`

**Source:** [`cramph/src/cramph/statechart_changes.py:L204-L230`](../../../../../cramph/src/cramph/statechart_changes.py#L204-L230) | **Bases:** `StatechartChange`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A change about one node of the statechart, which it names by its id.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node the change is about. |

#### `ChangeOfNode.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L214-L221`](../../../../../cramph/src/cramph/statechart_changes.py#L214-L221) (8 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Writes the node by its id.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Overridden by: `cramph.statechart_changes.ChangeNamingChildren.to_json`
- Intra-package callers: `cramph/src/cramph/statechart_changes.py:347 (ChangeNamingChildren.to_json)`

#### `ChangeOfNode._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/statechart_changes.py:L224-L230`](../../../../../cramph/src/cramph/statechart_changes.py#L224-L230) (7 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Resolves the node through the `cramph.node.DeserializedNodeTracker` in
`kwargs`.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs`: `Any` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `nodes.get`, `DeserializedNodeTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Overridden by: `cramph.statechart_changes.ChangeNamingChildren._from_json`

### Class `NodeAddition`

**Source:** [`cramph/src/cramph/statechart_changes.py:L234-L265`](../../../../../cramph/src/cramph/statechart_changes.py#L234-L265) | **Bases:** `StatechartChange` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A node joins the statechart, already expanded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node that joins. |

#### `NodeAddition.application_order`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L245-L246`](../../../../../cramph/src/cramph/statechart_changes.py#L245-L246) (2 LOC)

```python
@classproperty
def application_order(cls) -> ChangeApplicationOrder
```

**Explanation:** Class-level property returning `ChangeApplicationOrder.NODE_ADDITION`.

**Returns:** `ChangeApplicationOrder` — When a change of this kind is applied, relative to the other changes of its block.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.application_order`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:808 (StructureChangeRecorderInStatechart.close_change_block)`

#### `NodeAddition.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L248-L249`](../../../../../cramph/src/cramph/statechart_changes.py#L248-L249) (2 LOC)

```python
def apply(self, *, statechart: Statechart) -> None
```

**Explanation (Inherited from `cramph.statechart_changes.StatechartChange.apply`):** Makes the same change to `statechart`, without expanding any node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `statechart`: `Statechart` — The statechart to change, which holds every node the change names, apart from the node a `NodeAddition` adds.

**Returns:** `None`

**Implementation Details:**
- Key calls: `statechart._register_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.apply`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:617 (Statechart.apply_change_block_from_json)`, `cramph/src/cramph/statechart_changes.py:642 (StatechartChangeBlock.apply)`

#### `NodeAddition.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L251-L258`](../../../../../cramph/src/cramph/statechart_changes.py#L251-L258) (8 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Writes the whole node, so that a statechart that does not hold it can add it.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:1144 (Statechart.nodes_from_to_json)`, `cramph/src/cramph/statechart_changes.py:670 (StatechartChangeBlock.to_json)`

#### `NodeAddition._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/statechart_changes.py:L261-L265`](../../../../../cramph/src/cramph/statechart_changes.py#L261-L265) (5 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Reads the whole node, which joins the tracker of the document.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs`: `Any` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `NodeRemoval`

**Source:** [`cramph/src/cramph/statechart_changes.py:L269-L279`](../../../../../cramph/src/cramph/statechart_changes.py#L269-L279) | **Bases:** `ChangeOfNode` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A node leaves the statechart, together with everything below it.

#### `NodeRemoval.application_order`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L275-L276`](../../../../../cramph/src/cramph/statechart_changes.py#L275-L276) (2 LOC)

```python
@classproperty
def application_order(cls) -> ChangeApplicationOrder
```

**Explanation:** Class-level property returning `ChangeApplicationOrder.NODE_REMOVAL_OR_REQUEST`.

**Returns:** `ChangeApplicationOrder` — When a change of this kind is applied, relative to the other changes of its block.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.application_order`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:808 (StructureChangeRecorderInStatechart.close_change_block)`

#### `NodeRemoval.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L278-L279`](../../../../../cramph/src/cramph/statechart_changes.py#L278-L279) (2 LOC)

```python
def apply(self, *, statechart: Statechart) -> None
```

**Explanation (Inherited from `cramph.statechart_changes.StatechartChange.apply`):** Makes the same change to `statechart`, without expanding any node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `statechart`: `Statechart` — The statechart to change, which holds every node the change names, apart from the node a `NodeAddition` adds.

**Returns:** `None`

**Implementation Details:**
- Key calls: `statechart._remove_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.apply`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:617 (Statechart.apply_change_block_from_json)`, `cramph/src/cramph/statechart_changes.py:642 (StatechartChangeBlock.apply)`

### Class `ResetRequest`

**Source:** [`cramph/src/cramph/statechart_changes.py:L283-L301`](../../../../../cramph/src/cramph/statechart_changes.py#L283-L301) | **Bases:** `ChangeOfNode` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A node and everything below it are to be reset on the next settled tick, see
`cramph.statechart.Statechart.request_reset`.

#### `ResetRequest.application_order`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L290-L291`](../../../../../cramph/src/cramph/statechart_changes.py#L290-L291) (2 LOC)

```python
@classproperty
def application_order(cls) -> ChangeApplicationOrder
```

**Explanation:** Class-level property returning `ChangeApplicationOrder.NODE_REMOVAL_OR_REQUEST`.

**Returns:** `ChangeApplicationOrder` — When a change of this kind is applied, relative to the other changes of its block.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.application_order`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:808 (StructureChangeRecorderInStatechart.close_change_block)`

#### `ResetRequest.is_kept_in_structure_copies`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L294-L298`](../../../../../cramph/src/cramph/statechart_changes.py#L294-L298) (5 LOC)

```python
@classproperty
def is_kept_in_structure_copies(cls) -> bool
```

**Explanation:** A structure copy is never run.

**Returns:** `bool` — Whether a structure copy of the statechart, see `cramph.statechart.Statechart.create_structure_copy`, holds a change of this kind. A structure copy holds the nodes, how they nest and the conditions of their transitions, not what only running them needs.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.is_kept_in_structure_copies`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:655 (StatechartChangeBlock.create_structure_copy)`

#### `ResetRequest.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L300-L301`](../../../../../cramph/src/cramph/statechart_changes.py#L300-L301) (2 LOC)

```python
def apply(self, *, statechart: Statechart) -> None
```

**Explanation (Inherited from `cramph.statechart_changes.StatechartChange.apply`):** Makes the same change to `statechart`, without expanding any node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `statechart`: `Statechart` — The statechart to change, which holds every node the change names, apart from the node a `NodeAddition` adds.

**Returns:** `None`

**Implementation Details:**
- Key calls: `statechart.request_reset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.apply`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:617 (Statechart.apply_change_block_from_json)`, `cramph/src/cramph/statechart_changes.py:642 (StatechartChangeBlock.apply)`

### Class `RebuildRequest`

**Source:** [`cramph/src/cramph/statechart_changes.py:L305-L323`](../../../../../cramph/src/cramph/statechart_changes.py#L305-L323) | **Bases:** `ChangeOfNode` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A node is to be built again on the next compile, see
`cramph.statechart.Statechart.request_rebuild`.

#### `RebuildRequest.application_order`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L312-L313`](../../../../../cramph/src/cramph/statechart_changes.py#L312-L313) (2 LOC)

```python
@classproperty
def application_order(cls) -> ChangeApplicationOrder
```

**Explanation:** Class-level property returning `ChangeApplicationOrder.NODE_REMOVAL_OR_REQUEST`.

**Returns:** `ChangeApplicationOrder` — When a change of this kind is applied, relative to the other changes of its block.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.application_order`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:808 (StructureChangeRecorderInStatechart.close_change_block)`

#### `RebuildRequest.is_kept_in_structure_copies`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L316-L320`](../../../../../cramph/src/cramph/statechart_changes.py#L316-L320) (5 LOC)

```python
@classproperty
def is_kept_in_structure_copies(cls) -> bool
```

**Explanation:** A structure copy is never run.

**Returns:** `bool` — Whether a structure copy of the statechart, see `cramph.statechart.Statechart.create_structure_copy`, holds a change of this kind. A structure copy holds the nodes, how they nest and the conditions of their transitions, not what only running them needs.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.is_kept_in_structure_copies`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:655 (StatechartChangeBlock.create_structure_copy)`

#### `RebuildRequest.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L322-L323`](../../../../../cramph/src/cramph/statechart_changes.py#L322-L323) (2 LOC)

```python
def apply(self, *, statechart: Statechart) -> None
```

**Explanation (Inherited from `cramph.statechart_changes.StatechartChange.apply`):** Makes the same change to `statechart`, without expanding any node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `statechart`: `Statechart` — The statechart to change, which holds every node the change names, apart from the node a `NodeAddition` adds.

**Returns:** `None`

**Implementation Details:**
- Key calls: `statechart.request_rebuild`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.apply`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:617 (Statechart.apply_change_block_from_json)`, `cramph/src/cramph/statechart_changes.py:642 (StatechartChangeBlock.apply)`

### Class `ChangeNamingChildren`

**Source:** [`cramph/src/cramph/statechart_changes.py:L327-L366`](../../../../../cramph/src/cramph/statechart_changes.py#L327-L366) | **Bases:** `ChangeOfNode`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A change about a composite node and some of its children, in order.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `CompositeNode` | *(required)* | The node whose children the change is about. |
| `children` | `list[StatechartNode]` | `field(default_factory=list)` | Children of `node`, in order. |

#### `ChangeNamingChildren.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L342-L351`](../../../../../cramph/src/cramph/statechart_changes.py#L342-L351) (10 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Writes the children by their ids.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — Returns `{**super().to_json(**kwargs), StatechartChangeJSONKey.CHILDREN: [child._node_id for child in self.children]}`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.ChangeOfNode.to_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:670 (StatechartChangeBlock.to_json)`

#### `ChangeNamingChildren._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/statechart_changes.py:L354-L366`](../../../../../cramph/src/cramph/statechart_changes.py#L354-L366) (13 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Resolves the node and its children through the
`cramph.node.DeserializedNodeTracker` in `kwargs`.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`: `Any`

**Returns:** `Self` — Returns `cls(node=nodes.get(key=data[StatechartChangeJSONKey.NODE]), children=[nodes.get(key=child_id) for child_id in data[StatechartChangeJSONKey.CHILDREN]])`.

**Implementation Details:**
- Key calls: `cls`, `nodes.get`, `DeserializedNodeTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.statechart_changes.ChangeOfNode._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `ChildrenChange`

**Source:** [`cramph/src/cramph/statechart_changes.py:L370-L380`](../../../../../cramph/src/cramph/statechart_changes.py#L370-L380) | **Bases:** `ChangeNamingChildren` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

A composite node holds `children` as its children from now on.

#### `ChildrenChange.application_order`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L376-L377`](../../../../../cramph/src/cramph/statechart_changes.py#L376-L377) (2 LOC)

```python
@classproperty
def application_order(cls) -> ChangeApplicationOrder
```

**Explanation:** Class-level property returning `ChangeApplicationOrder.CHILDREN_CHANGE`.

**Returns:** `ChangeApplicationOrder` — When a change of this kind is applied, relative to the other changes of its block.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.application_order`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:808 (StructureChangeRecorderInStatechart.close_change_block)`

#### `ChildrenChange.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L379-L380`](../../../../../cramph/src/cramph/statechart_changes.py#L379-L380) (2 LOC)

```python
def apply(self, *, statechart: Statechart) -> None
```

**Explanation (Inherited from `cramph.statechart_changes.StatechartChange.apply`):** Makes the same change to `statechart`, without expanding any node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `statechart`: `Statechart` — The statechart to change, which holds every node the change names, apart from the node a `NodeAddition` adds.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.node._hold_children_of_owner`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `cramph.statechart_changes.StatechartChange.apply`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:642 (StatechartChangeBlock.apply)`
- Test references: `test/cramph_test/test_statechart/test_statechart_changes.py:549 (test_a_structure_copy_of_a_block_holds_together_without_serialization)`

### Class `ChosenChildrenChange`

**Source:** [`cramph/src/cramph/statechart_changes.py:L384-L405`](../../../../../cramph/src/cramph/statechart_changes.py#L384-L405) | **Bases:** `ChangeNamingChildren` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A node choosing its child has chosen `children`, in that order. A framework
reading a stand-in for that node, see `cramph.node.ReadingFramework`,
leaves the stand-in as it is, since a stand-in chooses nothing.

#### `ChosenChildrenChange.application_order`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L392-L393`](../../../../../cramph/src/cramph/statechart_changes.py#L392-L393) (2 LOC)

```python
@classproperty
def application_order(cls) -> ChangeApplicationOrder
```

**Explanation:** Class-level property returning `ChangeApplicationOrder.CHOSEN_CHILDREN_CHANGE`.

**Returns:** `ChangeApplicationOrder` — When a change of this kind is applied, relative to the other changes of its block.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.application_order`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:808 (StructureChangeRecorderInStatechart.close_change_block)`

#### `ChosenChildrenChange.is_kept_in_structure_copies`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L396-L400`](../../../../../cramph/src/cramph/statechart_changes.py#L396-L400) (5 LOC)

```python
@classproperty
def is_kept_in_structure_copies(cls) -> bool
```

**Explanation:** Structure copies of nodes do not choose their children.

**Returns:** `bool` — Whether a structure copy of the statechart, see `cramph.statechart.Statechart.create_structure_copy`, holds a change of this kind. A structure copy holds the nodes, how they nest and the conditions of their transitions, not what only running them needs.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.is_kept_in_structure_copies`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:655 (StatechartChangeBlock.create_structure_copy)`

#### `ChosenChildrenChange.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L402-L405`](../../../../../cramph/src/cramph/statechart_changes.py#L402-L405) (4 LOC)

```python
def apply(self, *, statechart: Statechart) -> None
```

**Explanation (Inherited from `cramph.statechart_changes.StatechartChange.apply`):** Makes the same change to `statechart`, without expanding any node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `statechart`: `Statechart` — The statechart to change, which holds every node the change names, apart from the node a `NodeAddition` adds.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.node.restore_chosen_children`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.apply`
- Intra-package callers: `cramph/src/cramph/statechart.py:1231 (Statechart._register_nodes_from_json)`

### Class `ConditionChange`

**Source:** [`cramph/src/cramph/statechart_changes.py:L409-L460`](../../../../../cramph/src/cramph/statechart_changes.py#L409-L460) | **Bases:** `StatechartChange` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

A transition of a node has a new condition.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `owner` | `StatechartNode` | *(required)* | The node the transition belongs to. |
| `kind` | `TransitionKind` | *(required)* | The kind of the transition. |
| `expression` | `Scalar` | *(required)* | The condition the transition has now. |

#### `ConditionChange.application_order`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L430-L431`](../../../../../cramph/src/cramph/statechart_changes.py#L430-L431) (2 LOC)

```python
@classproperty
def application_order(cls) -> ChangeApplicationOrder
```

**Explanation:** Class-level property returning `ChangeApplicationOrder.CONDITION_CHANGE`.

**Returns:** `ChangeApplicationOrder` — When a change of this kind is applied, relative to the other changes of its block.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.StatechartChange.application_order`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:808 (StructureChangeRecorderInStatechart.close_change_block)`

#### `ConditionChange.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L433-L434`](../../../../../cramph/src/cramph/statechart_changes.py#L433-L434) (2 LOC)

```python
def apply(self, *, statechart: Statechart) -> None
```

**Explanation (Inherited from `cramph.statechart_changes.StatechartChange.apply`):** Makes the same change to `statechart`, without expanding any node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `statechart`: `Statechart` — The statechart to change, which holds every node the change names, apart from the node a `NodeAddition` adds.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.owner.set_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `cramph.statechart_changes.StatechartChange.apply`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:642 (StatechartChangeBlock.apply)`
- Test references: `test/cramph_test/test_statechart/test_statechart_changes.py:549 (test_a_structure_copy_of_a_block_holds_together_without_serialization)`

#### `ConditionChange.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L436-L446`](../../../../../cramph/src/cramph/statechart_changes.py#L436-L446) (11 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Writes the condition as the transition it belongs to writes it.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `transition.to_json`, `TransitionCondition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:670 (StatechartChangeBlock.to_json)`
- Test references: `test/cramph_test/test_statechart/test_statechart_changes.py:112 (replay)`, `test/cramph_test/test_statechart/test_statechart_changes.py:494 (test_a_structure_copy_follows_the_structure_copies_of_the_blocks)`

#### `ConditionChange._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/statechart_changes.py:L449-L460`](../../../../../cramph/src/cramph/statechart_changes.py#L449-L460) (12 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Builds the change from the transition the condition was written as.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs`: `Any` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `TransitionCondition.from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `PendingChange`

**Source:** [`cramph/src/cramph/statechart_changes.py:L467-L498`](../../../../../cramph/src/cramph/statechart_changes.py#L467-L498) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 6 prod, 0 test

A change recorded but not written into a block yet, because it is written with the
value it has once every node it names has joined the statechart.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node the change is about. |

#### `PendingChange.named_nodes`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L480-L484`](../../../../../cramph/src/cramph/statechart_changes.py#L480-L484) (5 LOC)

```python
@property
@abstractmethod
def named_nodes(self) -> list[StatechartNode]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[StatechartNode]` — The nodes the change names as it would be written now, which have to join the statechart before it is written.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.statechart_changes.PendingChildrenChange.named_nodes`, `cramph.statechart_changes.PendingChosenChildrenChange.named_nodes`, `cramph.statechart_changes.PendingConditionChange.named_nodes`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:824 (StructureChangeRecorderInStatechart._take_ready_changes)`

#### `PendingChange.create_change`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L487-L490`](../../../../../cramph/src/cramph/statechart_changes.py#L487-L490) (4 LOC)

```python
@abstractmethod
def create_change(self) -> StatechartChange
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `StatechartChange` — The change, with the value it has now.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.statechart_changes.PendingChildrenChange.create_change`, `cramph.statechart_changes.PendingChosenChildrenChange.create_change`, `cramph.statechart_changes.PendingConditionChange.create_change`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:826 (StructureChangeRecorderInStatechart._take_ready_changes)`

#### `PendingChange.identity`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L493-L498`](../../../../../cramph/src/cramph/statechart_changes.py#L493-L498) (6 LOC)

```python
@property
def identity(self) -> PendingChangeIdentity
```

**Explanation:** Read-only property returning `PendingChangeIdentity(change_type=type(self), node_id=id(self.node))`.

**Returns:** `PendingChangeIdentity` — What the change is about. Pending changes of equal identity are the same change, which is written only once.

**Implementation Details:**
- Key calls: `PendingChangeIdentity`, `type`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.statechart_changes.PendingConditionChange.identity`
- Intra-package callers: `cramph/src/cramph/statechart_changes.py:779 (StructureChangeRecorderInStatechart._record_pending_change)`

### Class `PendingChangeIdentity`

**Source:** [`cramph/src/cramph/statechart_changes.py:L502-L516`](../../../../../cramph/src/cramph/statechart_changes.py#L502-L516) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 4 prod, 0 test

What a `PendingChange` is about: its kind and the node it is about.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `change_type` | `type[PendingChange]` | *(required)* | The class of the pending change. |
| `node_id` | `int` | *(required)* | The `id` of the node the change is about, which tells nodes apart by identity, whatever other node they compare equal to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PendingConditionChangeIdentity`

**Source:** [`cramph/src/cramph/statechart_changes.py:L520-L528`](../../../../../cramph/src/cramph/statechart_changes.py#L520-L528) | **Bases:** `PendingChangeIdentity` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

What a `PendingConditionChange` is about, which includes its transition.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `transition_kind` | `TransitionKind` | *(required)* | The kind of the transition whose condition changed. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PendingChildrenChange`

**Source:** [`cramph/src/cramph/statechart_changes.py:L532-L547`](../../../../../cramph/src/cramph/statechart_changes.py#L532-L547) | **Bases:** `PendingChange` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 0 test

The children of a composite node changed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `CompositeNode` | *(required)* | The node whose children changed. |

#### `PendingChildrenChange.named_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L543-L544`](../../../../../cramph/src/cramph/statechart_changes.py#L543-L544) (2 LOC)

```python
@property
def named_nodes(self) -> list[StatechartNode]
```

**Explanation:** Read-only property returning `self.node.nodes`.

**Returns:** `list[StatechartNode]` — The nodes the change names as it would be written now, which have to join the statechart before it is written.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.PendingChange.named_nodes`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:824 (StructureChangeRecorderInStatechart._take_ready_changes)`

#### `PendingChildrenChange.create_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L546-L547`](../../../../../cramph/src/cramph/statechart_changes.py#L546-L547) (2 LOC)

```python
def create_change(self) -> ChildrenChange
```

**Explanation:** Implementation defined in source.

**Returns:** `ChildrenChange` — The change, with the value it has now.

**Implementation Details:**
- Key calls: `ChildrenChange`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.PendingChange.create_change`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:826 (StructureChangeRecorderInStatechart._take_ready_changes)`

### Class `PendingChosenChildrenChange`

**Source:** [`cramph/src/cramph/statechart_changes.py:L551-L566`](../../../../../cramph/src/cramph/statechart_changes.py#L551-L566) | **Bases:** `PendingChange` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 0 test

A node choosing its child chose another child.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `CompositeNodeChoosingItsChild` | *(required)* | The node whose chosen children changed. |

#### `PendingChosenChildrenChange.named_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L562-L563`](../../../../../cramph/src/cramph/statechart_changes.py#L562-L563) (2 LOC)

```python
@property
def named_nodes(self) -> list[StatechartNode]
```

**Explanation:** Read-only property returning `self.node.chosen_children`.

**Returns:** `list[StatechartNode]` — The nodes the change names as it would be written now, which have to join the statechart before it is written.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.PendingChange.named_nodes`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:824 (StructureChangeRecorderInStatechart._take_ready_changes)`

#### `PendingChosenChildrenChange.create_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L565-L566`](../../../../../cramph/src/cramph/statechart_changes.py#L565-L566) (2 LOC)

```python
def create_change(self) -> ChosenChildrenChange
```

**Explanation:** Implementation defined in source.

**Returns:** `ChosenChildrenChange` — The change, with the value it has now.

**Implementation Details:**
- Key calls: `ChosenChildrenChange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.PendingChange.create_change`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:826 (StructureChangeRecorderInStatechart._take_ready_changes)`

### Class `PendingConditionChange`

**Source:** [`cramph/src/cramph/statechart_changes.py:L570-L604`](../../../../../cramph/src/cramph/statechart_changes.py#L570-L604) | **Bases:** `PendingChange` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 0 test

The condition of a transition of a node changed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `transition_kind` | `TransitionKind` | *(required)* | The kind of the transition. |

#### `PendingConditionChange.named_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L581-L584`](../../../../../cramph/src/cramph/statechart_changes.py#L581-L584) (4 LOC)

```python
@property
def named_nodes(self) -> list[StatechartNode]
```

**Explanation:** Read-only property returning `self.node._get_transition(transition_kind=self.transition_kind).node_dependencies`.

**Returns:** `list[StatechartNode]` — The nodes the change names as it would be written now, which have to join the statechart before it is written.

**Implementation Details:**
- Key calls: `self.node._get_transition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.PendingChange.named_nodes`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:824 (StructureChangeRecorderInStatechart._take_ready_changes)`

#### `PendingConditionChange.create_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L586-L593`](../../../../../cramph/src/cramph/statechart_changes.py#L586-L593) (8 LOC)

```python
def create_change(self) -> ConditionChange
```

**Explanation:** Implementation defined in source.

**Returns:** `ConditionChange` — The change, with the value it has now.

**Implementation Details:**
- Key calls: `ConditionChange`, `self.node._get_transition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.statechart_changes.PendingChange.create_change`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:826 (StructureChangeRecorderInStatechart._take_ready_changes)`

#### `PendingConditionChange.identity`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/statechart_changes.py:L596-L604`](../../../../../cramph/src/cramph/statechart_changes.py#L596-L604) (9 LOC)

```python
@property
def identity(self) -> PendingConditionChangeIdentity
```

**Explanation:** Also tells the transitions apart, see `PendingChange.identity`.

**Returns:** `PendingConditionChangeIdentity` — What the change is about. Pending changes of equal identity are the same change, which is written only once.

**Implementation Details:**
- Key calls: `PendingConditionChangeIdentity`, `type`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.statechart_changes.PendingChange.identity) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.statechart_changes.PendingChange.identity`

### Class `StatechartChangeBlock`

**Source:** [`cramph/src/cramph/statechart_changes.py:L611-L688`](../../../../../cramph/src/cramph/statechart_changes.py#L611-L688) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

The changes the outermost `cramph.statechart.Statechart.modify` block made
to a statechart, in the order they are applied.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `changes` | `list[StatechartChange]` | `field(default_factory=list)` | The changes, ordered by `StatechartChange.application_order` and then by the order they were recorded in. |
| `_structure_counterparts` | `StructureCounterparts \| None` | `field(default=None, init=False, repr=False)` | The nodes the changes of a structure copy name, None for a block of the statechart itself. A condition refers to the variables of the nodes it reads only weakly, so the copy keeps the counterparts it reads alive. |

#### `StatechartChangeBlock.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L632-L642`](../../../../../cramph/src/cramph/statechart_changes.py#L632-L642) (11 LOC)

```python
def apply(self, *, statechart: Statechart) -> None
```

**Explanation:** Makes the same changes to `statechart`, in one
`cramph.statechart.Statechart.modify` block, without expanding any node.

**Parameters:**
- `statechart`: `Statechart` — A statechart holding the same nodes as the one the changes were made to, before they were made.

**Returns:** `None`

**Implementation Details:**
- Key calls: `statechart.modify`, `change.apply`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:617 (Statechart.apply_change_block_from_json)`

#### `StatechartChangeBlock.create_structure_copy`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cramph/src/cramph/statechart_changes.py:L644-L659`](../../../../../cramph/src/cramph/statechart_changes.py#L644-L659) (16 LOC)

```python
def create_structure_copy(self) -> StatechartChangeBlock
```

**Explanation:** Implementation defined in source.

**Returns:** `StatechartChangeBlock` — The changes of this block a structure copy of the statechart holds, made to one structure counterpart per node, see `StatechartChange.create_structure_copy`.

**Implementation Details:**
- Key calls: `StatechartChangeBlock`, `change.create_structure_copy`, `StructureCounterparts`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StatechartChangeBlock.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L661-L672`](../../../../../cramph/src/cramph/statechart_changes.py#L661-L672) (12 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** World entities are written as references, because whoever applies the block
resolves them against its own world, which has the same entities.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `change.to_json`, `WorldEntityReferenceWriter().create_kwargs`, `WorldEntityReferenceWriter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:1144 (Statechart.nodes_from_to_json)`

#### `StatechartChangeBlock._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/statechart_changes.py:L675-L688`](../../../../../cramph/src/cramph/statechart_changes.py#L675-L688) (14 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Resolves the nodes the changes name through one
`cramph.node.DeserializedNodeTracker`, the one in `kwargs` or a new one,
which also tracks the nodes the block adds, so that later changes of the block
find them.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs`: `Any` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`, `tracker.create_kwargs`, `DeserializedNodeTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `StructureChangeRecorderInStatechart`

**Source:** [`cramph/src/cramph/statechart_changes.py:L695-L830`](../../../../../cramph/src/cramph/statechart_changes.py#L695-L830) | **Bases:** `StructureChangeRecorder` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 0 test

Records the changes to the structure of a statechart and closes them into a
`StatechartChangeBlock` when the outermost
`cramph.statechart.Statechart.modify` block ends, or right away outside one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart` | `field(repr=False)` | The statechart whose changes are recorded. |
| `change_blocks` | `list[StatechartChangeBlock]` | `field(default_factory=list, init=False, repr=False)` | The changes made to the structure of `statechart`, one block per outermost `cramph.statechart.Statechart.modify` block, oldest first. Applying them in order to an empty statechart gives a statechart of the same structure. |
| `recorded_changes` | `list[StatechartChange]` | `field(default_factory=list, init=False, repr=False)` | The nodes added and removed and the resets and rebuilds requested since the latest block closed, in order. |
| `_pending_changes` | `dict[PendingChangeIdentity, PendingChange]` | `field(default_factory=dict, init=False, repr=False)` | The changes to children, chosen children and conditions recorded but not written into a block yet, by their `PendingChange.identity`, in the order they were first recorded. |
| `recorded_change_count` | `int` | `field(default=0, init=False, repr=False)` | How often a change to the structure of `statechart` was recorded, which grows with every change, also with one that repeats a pending change. |

#### `StructureChangeRecorderInStatechart.record_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L739-L745`](../../../../../cramph/src/cramph/statechart_changes.py#L739-L745) (7 LOC)

```python
def record_change(self, *, change: StatechartChange) -> None
```

**Explanation:** Records `change` for the next block.

**Parameters:**
- `change`: `StatechartChange`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.recorded_change_count`
- Key calls: `self._close_change_block_outside_modify`, `self.recorded_changes.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:485 (Statechart.request_reset)`, `cramph/src/cramph/statechart.py:509 (Statechart.request_rebuild)`, `cramph/src/cramph/statechart.py:580 (Statechart._register_node)`, `cramph/src/cramph/statechart.py:653 (Statechart._remove_node)`

#### `StructureChangeRecorderInStatechart.has_joined_since_latest_block`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L747-L755`](../../../../../cramph/src/cramph/statechart_changes.py#L747-L755) (9 LOC)

```python
def has_joined_since_latest_block(self, *, node: StatechartNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode`

**Returns:** `bool` — Whether `node` joined `statechart` since the latest block closed, so that its joining is still open.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2692 (CompositeNode.check_may_change_children)`

#### `StructureChangeRecorderInStatechart._record_changed_children`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/statechart_changes.py:L757-L758`](../../../../../cramph/src/cramph/statechart_changes.py#L757-L758) (2 LOC)

```python
def _record_changed_children(self, *, node: CompositeNode) -> None
```

**Explanation (Inherited from `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_children`):** Records that the children of `node` changed.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `CompositeNode`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._record_pending_change`, `PendingChildrenChange`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.structure_change_recorder.StructureChangeRecorder._record_changed_children) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_children`

#### `StructureChangeRecorderInStatechart._record_changed_chosen_children`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/statechart_changes.py:L760-L763`](../../../../../cramph/src/cramph/statechart_changes.py#L760-L763) (4 LOC)

```python
def _record_changed_chosen_children(self, *, node: CompositeNodeChoosingItsChild) -> None
```

**Explanation (Inherited from `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_chosen_children`):** Records that `node` chose a child.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `CompositeNodeChoosingItsChild`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._record_pending_change`, `PendingChosenChildrenChange`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.structure_change_recorder.StructureChangeRecorder._record_changed_chosen_children) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_chosen_children`

#### `StructureChangeRecorderInStatechart._record_changed_condition`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/statechart_changes.py:L765-L770`](../../../../../cramph/src/cramph/statechart_changes.py#L765-L770) (6 LOC)

```python
def _record_changed_condition(self, *, node: StatechartNode, transition_kind: TransitionKind) -> None
```

**Explanation (Inherited from `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_condition`):** Records that the condition of the transition of `node` of `transition_kind`
changed.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `StatechartNode`
- `transition_kind`: `TransitionKind`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._record_pending_change`, `PendingConditionChange`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.structure_change_recorder.StructureChangeRecorder._record_changed_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_condition`

#### `StructureChangeRecorderInStatechart._record_pending_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L772-L780`](../../../../../cramph/src/cramph/statechart_changes.py#L772-L780) (9 LOC)

```python
def _record_pending_change(self, *, pending: PendingChange) -> None
```

**Explanation:** Records `pending`, to be written into a block with the value it has once every
node it names joined `statechart`. A pending change of the same
`PendingChange.identity` recorded earlier stays the only one.

**Parameters:**
- `pending`: `PendingChange`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.recorded_change_count`
- Key calls: `self._close_change_block_outside_modify`, `self._pending_changes.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart_changes.py:758 (StructureChangeRecorderInStatechart._record_changed_children)`, `cramph/src/cramph/statechart_changes.py:763 (StructureChangeRecorderInStatechart._record_changed_chosen_children)`, `cramph/src/cramph/statechart_changes.py:768 (StructureChangeRecorderInStatechart._record_changed_condition)`

#### `StructureChangeRecorderInStatechart._close_change_block_outside_modify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L782-L789`](../../../../../cramph/src/cramph/statechart_changes.py#L782-L789) (8 LOC)

```python
def _close_change_block_outside_modify(self) -> None
```

**Explanation:** Closes the changes made so far into a block, unless a
`cramph.statechart.Statechart.modify` block is open, which closes them
once the outermost one ends.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.close_change_block`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart_changes.py:745 (StructureChangeRecorderInStatechart.record_change)`, `cramph/src/cramph/statechart_changes.py:780 (StructureChangeRecorderInStatechart._record_pending_change)`

#### `StructureChangeRecorderInStatechart.close_change_block`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L791-L809`](../../../../../cramph/src/cramph/statechart_changes.py#L791-L809) (19 LOC)

```python
def close_change_block(self) -> None
```

**Explanation:** Appends the changes made since the latest block to `change_blocks`, as one
block, unless there are none.

Children and conditions are written as they are now, once every node they name
belongs to `statechart`; until then they wait for a later block.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.recorded_changes`
- Key calls: `self.change_blocks.append`, `StatechartChangeBlock`, `changes.sort`, `self._take_ready_changes`, `self.statechart.check_not_broken`
- Raises: `StatechartBrokenByFailedModificationError` (If a `cramph.statechart.Statechart.modify` block of `statechart` raised.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:154 (StatechartModification.__exit__)`, `cramph/src/cramph/statechart_changes.py:789 (StructureChangeRecorderInStatechart._close_change_block_outside_modify)`

#### `StructureChangeRecorderInStatechart._take_ready_changes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/statechart_changes.py:L811-L830`](../../../../../cramph/src/cramph/statechart_changes.py#L811-L830) (20 LOC)

```python
def _take_ready_changes(self) -> list[StatechartChange]
```

**Explanation:** Forgets the pending changes about nodes that left `statechart`.

**Returns:** `list[StatechartChange]` — The pending changes whose nodes all joined `statechart`, with the value they have now, which no longer wait then.

**Implementation Details:**
- Mutates state: `self._pending_changes`
- Key calls: `self._pending_changes.items`, `all`, `ready_changes.append`, `pending.create_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart_changes.py:804 (StructureChangeRecorderInStatechart.close_change_block)`
