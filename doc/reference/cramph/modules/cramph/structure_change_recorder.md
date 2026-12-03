[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.structure_change_recorder`

- **Source:** [`cramph/src/cramph/structure_change_recorder.py`](../../../../../cramph/src/cramph/structure_change_recorder.py) (72 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines the abstract `StructureChangeRecorder` interface (`_record_changed_children`, `_record_changed_chosen_children`, `_record_changed_condition`) and the null-object `StructureChangeRecorderOutsideStatechart` implementation used by detached nodes before they join a `Statechart`, decoupling `node.py` from `statechart_changes.py` without conditional branching.

> **Module docstring:** Where a node reports the changes to its children, its chosen children and its
conditions, whether or not it belongs to a statechart yet.

## Contents

- **Classes:** [`StructureChangeRecorder`](#class-structurechangerecorder) (3 methods), [`StructureChangeRecorderOutsideStatechart`](#class-structurechangerecorderoutsidestatechart) (3 methods)

## Classes

### Class `StructureChangeRecorder`

**Source:** [`cramph/src/cramph/structure_change_recorder.py:L22-L48`](../../../../../cramph/src/cramph/structure_change_recorder.py#L22-L48) | **Bases:** `ABC` | **Class references:** 9 prod, 0 test

Records the changes to the structure of a statechart that a node makes to itself.

#### `StructureChangeRecorder._record_changed_children`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/structure_change_recorder.py:L28-L31`](../../../../../cramph/src/cramph/structure_change_recorder.py#L28-L31) (4 LOC)

```python
@abstractmethod
def _record_changed_children(self, *, node: CompositeNode) -> None
```

**Explanation:** Records that the children of `node` changed.

**Parameters:**
- `node`: `CompositeNode`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `cramph.statechart_changes.StructureChangeRecorderInStatechart._record_changed_children`, `cramph.structure_change_recorder.StructureChangeRecorderOutsideStatechart._record_changed_children`
- Intra-package callers: `cramph/src/cramph/node.py:2709 (CompositeNode._hold_children)`, `cramph/src/cramph/node.py:2728 (CompositeNode._record_structure)`

#### `StructureChangeRecorder._record_changed_chosen_children`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/structure_change_recorder.py:L34-L39`](../../../../../cramph/src/cramph/structure_change_recorder.py#L34-L39) (6 LOC)

```python
@abstractmethod
def _record_changed_chosen_children(self, *, node: CompositeNodeChoosingItsChild) -> None
```

**Explanation:** Records that `node` chose a child.

**Parameters:**
- `node`: `CompositeNodeChoosingItsChild`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `cramph.statechart_changes.StructureChangeRecorderInStatechart._record_changed_chosen_children`, `cramph.structure_change_recorder.StructureChangeRecorderOutsideStatechart._record_changed_chosen_children`
- Intra-package callers: `cramph/src/cramph/composites.py:1261 (CompositeNodeChoosingItsChild.adopt_chosen_child)`, `cramph/src/cramph/composites.py:1273 (CompositeNodeChoosingItsChild.restore_chosen_children)`, `cramph/src/cramph/composites.py:1280 (CompositeNodeChoosingItsChild._record_structure)`

#### `StructureChangeRecorder._record_changed_condition`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/structure_change_recorder.py:L42-L48`](../../../../../cramph/src/cramph/structure_change_recorder.py#L42-L48) (7 LOC)

```python
@abstractmethod
def _record_changed_condition(self, *, node: StatechartNode, transition_kind: TransitionKind) -> None
```

**Explanation:** Records that the condition of the transition of `node` of `transition_kind`
changed.

**Parameters:**
- `node`: `StatechartNode`
- `transition_kind`: `TransitionKind`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `cramph.statechart_changes.StructureChangeRecorderInStatechart._record_changed_condition`, `cramph.structure_change_recorder.StructureChangeRecorderOutsideStatechart._record_changed_condition`
- Intra-package callers: `cramph/src/cramph/node.py:210 (TransitionCondition.update_expression)`, `cramph/src/cramph/node.py:1363 (StatechartNode._set_transition)`, `cramph/src/cramph/node.py:1683 (StatechartNode._record_structure)`

### Class `StructureChangeRecorderOutsideStatechart`

**Source:** [`cramph/src/cramph/structure_change_recorder.py:L55-L72`](../../../../../cramph/src/cramph/structure_change_recorder.py#L55-L72) | **Bases:** `StructureChangeRecorder` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Records nothing, for a node that belongs to no statechart: the statechart it joins
records its children, chosen children and conditions as they are then.

#### `StructureChangeRecorderOutsideStatechart._record_changed_children`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/structure_change_recorder.py:L61-L62`](../../../../../cramph/src/cramph/structure_change_recorder.py#L61-L62) (2 LOC)

```python
def _record_changed_children(self, *, node: CompositeNode) -> None
```

**Explanation (Inherited from `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_children`):** Records that the children of `node` changed.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `CompositeNode`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.structure_change_recorder.StructureChangeRecorder._record_changed_children) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_children`

#### `StructureChangeRecorderOutsideStatechart._record_changed_chosen_children`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/structure_change_recorder.py:L64-L67`](../../../../../cramph/src/cramph/structure_change_recorder.py#L64-L67) (4 LOC)

```python
def _record_changed_chosen_children(self, *, node: CompositeNodeChoosingItsChild) -> None
```

**Explanation (Inherited from `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_chosen_children`):** Records that `node` chose a child.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `CompositeNodeChoosingItsChild`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.structure_change_recorder.StructureChangeRecorder._record_changed_chosen_children) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_chosen_children`

#### `StructureChangeRecorderOutsideStatechart._record_changed_condition`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/structure_change_recorder.py:L69-L72`](../../../../../cramph/src/cramph/structure_change_recorder.py#L69-L72) (4 LOC)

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

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.structure_change_recorder.StructureChangeRecorder._record_changed_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.structure_change_recorder.StructureChangeRecorder._record_changed_condition`
