[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-planning`)](../../../README.md)

# Module `krrood.planning.effect`

- **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py) (245 lines)
- **Package / Subpackage:** `krrood/krrood-planning`
- **Definitions:** 8 classes, 0 top-level functions, 12 total functions/methods (11 active, 0 test-only, 1 unreferenced)

## Overview

Defines immutable change payloads (`CollectionInsertion`, `StateChange`) and the declarative `Effect` hierarchy (`Assignment`, `ElementInsertion`, `ObjectsEffect`, `ObjectCreation`, `ObjectRemoval`) describing what applying an action modifies in a planning `State`. Each effect builds a deduplicated EQL query via `get_change_to_state_query` (`set_of(*selected_expressions).distinct()`, optionally filtered by `condition`) and converts each resulting binding into a `StateChange` while validating collection mutability and declared element types.

> **Module docstring:** Effects - what applying an action changes in a state - and the changes they compute.

## Contents

- **Classes:** [`CollectionInsertion`](#class-collectioninsertion) (2 methods), [`StateChange`](#class-statechange) (0 methods), [`Effect`](#class-effect) (3 methods), [`Assignment`](#class-assignment) (2 methods), [`ElementInsertion`](#class-elementinsertion) (2 methods), [`ObjectsEffect`](#class-objectseffect) (1 methods), [`ObjectCreation`](#class-objectcreation) (1 methods), [`ObjectRemoval`](#class-objectremoval) (1 methods)

## Classes

### Class `CollectionInsertion`

**Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L29-L60`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L29-L60) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 4 prod, 3 test

Elements inserted into a collection, after the elements it holds where it is ordered.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `elements` | `tuple[Any, ...]` | *(required)* | The inserted elements, in the order they were inserted. |

#### `CollectionInsertion.insert_into`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L39-L52`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L39-L52) (14 LOC)

```python
def insert_into(self, *, collection: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `collection`: `Any` — A collection of elements, which is left unchanged.

**Returns:** `Any` — A copy of *collection*, of the same type, that also holds `elements`.

**Implementation Details:**
- Key calls: `type(collection)`, `type`, `isinstance`, `inserted.update`, `inserted.extend`, `copy.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-planning/src/krrood/planning/state.py:274 (State.value_of_term)`
- Test references: `test/krrood_test/test_planning/test_effect.py:200 (test_insertion_keeps_the_type_of_the_collection)`

#### `CollectionInsertion.extend`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L54-L60`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L54-L60) (7 LOC)

```python
def extend(self, *, later_insertion: CollectionInsertion) -> CollectionInsertion
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `later_insertion`: `CollectionInsertion` — Elements inserted after these.

**Returns:** `CollectionInsertion` — The insertion of these elements and then those of *later_insertion*; this insertion is left unchanged.

**Implementation Details:**
- Key calls: `CollectionInsertion`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `StateChange`

**Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L64-L87`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L64-L87) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 12 prod, 0 test

What one effect changes in the state it is computed in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `assignments` | `dict[GroundTerm, Any]` | `field(default_factory=dict)` | The new value of every ground term the effect assigns. |
| `insertions` | `dict[GroundTerm, CollectionInsertion]` | `field(default_factory=dict)` | The elements the effect inserts into the collection each ground term holds. |
| `added_objects` | `tuple[Any, ...]` | `()` | The objects the effect adds. |
| `removed_objects` | `tuple[Any, ...]` | `()` | The objects the effect removes. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Effect`

**Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L94-L133`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L94-L133) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 7 test

A change an action makes to the state it is applied in, for every binding of the
variables the effect names.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `ConditionType \| None` | `None` | The condition a binding must satisfy in the state for the effect to change anything for it, or `None` for an effect that changes every binding. |

#### `Effect.selected_expressions`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L108-L111`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L108-L111) (4 LOC)

```python
@property
@abstractmethod
def selected_expressions(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `tuple[SymbolicExpression, ...]` — The expressions whose values a binding gives `change_of_binding`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.planning.effect.Assignment.selected_expressions`, `krrood.planning.effect.ElementInsertion.selected_expressions`, `krrood.planning.effect.ObjectsEffect.selected_expressions`
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/effect.py:130 (Effect.get_change_to_state_query)`

#### `Effect.change_of_binding`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L114-L121`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L114-L121) (8 LOC)

```python
@abstractmethod
def change_of_binding(self, *, binding: Mapping[SymbolicExpression, Any]) -> StateChange
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `binding`: `Mapping[SymbolicExpression, Any]` — The values of `selected_expressions` for one result of `get_change_to_state_query`.

**Returns:** `StateChange` — What the effect changes for *binding*.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.planning.effect.Assignment.change_of_binding`, `krrood.planning.effect.ElementInsertion.change_of_binding`, `krrood.planning.effect.ObjectCreation.change_of_binding`, `krrood.planning.effect.ObjectRemoval.change_of_binding`
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:156 (State._changes_of_effect_)`

#### `Effect.get_change_to_state_query`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L123-L133`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L123-L133) (11 LOC)

```python
def get_change_to_state_query(self) -> Query
```

**Explanation:** Implementation defined in source.

**Returns:** `Query` — The query whose results, each evaluated in the state the action is applied in, are the bindings `change_of_binding` turns into changes: the distinct values of `selected_expressions` where `condition` holds.

**Implementation Details:**
- Key calls: `query.where`, `set_of(*self.selected_expressions).distinct`, `set_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:157 (State._changes_of_effect_)`

### Class `Assignment`

**Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L137-L160`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L137-L160) | **Bases:** `Effect` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 15 test

Gives ground terms the value a fact states, read in the state the action is applied
in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fact` | `SymbolicExpression` | *(required)* | The condition that states the fact, as `krrood.planning.fact.Fact.from_condition` reads it. |

#### `Assignment.selected_expressions`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L150-L151`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L150-L151) (2 LOC)

```python
@property
def selected_expressions(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Read-only property returning `Fact.from_condition(condition=self.fact).selected_expressions`.

**Returns:** `tuple[SymbolicExpression, ...]` — The expressions whose values a binding gives `change_of_binding`.

**Implementation Details:**
- Key calls: `Fact.from_condition`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.planning.effect.Effect.selected_expressions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.planning.effect.Effect.selected_expressions`

#### `Assignment.change_of_binding`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L153-L160`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L153-L160) (8 LOC)

```python
def change_of_binding(self, *, binding: Mapping[SymbolicExpression, Any]) -> StateChange
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `binding`: `Mapping[SymbolicExpression, Any]` — The values of `selected_expressions` for one result of `get_change_to_state_query`.

**Returns:** `StateChange` — What the effect changes for *binding*.

**Implementation Details:**
- Key calls: `StateChange`, `Fact.from_condition(condition=self.fact).assignments`, `Fact.from_condition`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.planning.effect.Effect.change_of_binding) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.planning.effect.Effect.change_of_binding`

### Class `ElementInsertion`

**Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L164-L201`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L164-L201) | **Bases:** `Effect` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 8 test

Inserts an element into a collection, last where it is ordered. Turning a binding
into a change raises `krrood.planning.exceptions.ValueIsNotACollection`,
`krrood.planning.exceptions.InsertedElementHasWrongType` and what
`krrood.planning.fact.Fact.check_term_can_change` raises.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collection` | `GroundTermExpression[GroundTerm, Collection[Any]]` | *(required)* | The expression whose ground terms hold the collections. |
| `element` | `SymbolicExpression` | *(required)* | The expression whose value is inserted. |

#### `ElementInsertion.selected_expressions`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L183-L184`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L183-L184) (2 LOC)

```python
@property
def selected_expressions(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Read-only property returning `(*self.collection._ground_term_operands_, self.collection, self.element)`.

**Returns:** `tuple[SymbolicExpression, ...]` — The expressions whose values a binding gives `change_of_binding`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.planning.effect.Effect.selected_expressions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.planning.effect.Effect.selected_expressions`

#### `ElementInsertion.change_of_binding`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L186-L201`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L186-L201) (16 LOC)

```python
def change_of_binding(self, *, binding: Mapping[SymbolicExpression, Any]) -> StateChange
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `binding`: `Mapping[SymbolicExpression, Any]` — The values of `selected_expressions` for one result of `get_change_to_state_query`.

**Returns:** `StateChange` — What the effect changes for *binding*.

**Implementation Details:**
- Key calls: `StateChange`, `CollectionInsertion`, `term.accepts_element`, `InsertedElementHasWrongType`, `Fact.check_term_can_change`, `self.collection._ground_term_`, `tuple`, `isinstance`, `ValueIsNotACollection`
- Raises: `InsertedElementHasWrongType`; `ValueIsNotACollection`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.planning.effect.Effect.change_of_binding) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.planning.effect.Effect.change_of_binding`

### Class `ObjectsEffect`

**Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L205-L217`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L205-L217) | **Bases:** `Effect`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

An effect on the objects that exist.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `objects` | `SymbolicExpression` | *(required)* | The expression whose values are the objects. |

#### `ObjectsEffect.selected_expressions`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L216-L217`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L216-L217) (2 LOC)

```python
@property
def selected_expressions(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Read-only property returning `(self.objects,)`.

**Returns:** `tuple[SymbolicExpression, ...]` — The expressions whose values a binding gives `change_of_binding`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.planning.effect.Effect.selected_expressions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.planning.effect.Effect.selected_expressions`

### Class `ObjectCreation`

**Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L221-L233`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L221-L233) | **Bases:** `ObjectsEffect` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Adds the objects an expression builds, such as one made with
`krrood.entity_query_language.factories.inference`.

> **Note:** Build planned objects with `_persist_instance_=False`, so a class whose
    instances the live symbol graph caches leaves them out of it.

#### `ObjectCreation.change_of_binding`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L230-L233`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L230-L233) (4 LOC)

```python
def change_of_binding(self, *, binding: Mapping[SymbolicExpression, Any]) -> StateChange
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `binding`: `Mapping[SymbolicExpression, Any]` — The values of `selected_expressions` for one result of `get_change_to_state_query`.

**Returns:** `StateChange` — What the effect changes for *binding*.

**Implementation Details:**
- Key calls: `StateChange`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.planning.effect.Effect.change_of_binding) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.planning.effect.Effect.change_of_binding`

### Class `ObjectRemoval`

**Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L237-L245`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L237-L245) | **Bases:** `ObjectsEffect` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 4 test

Removes objects, which then leave every domain and collection the state reads.

#### `ObjectRemoval.change_of_binding`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/effect.py:L242-L245`](../../../../../../../krrood/krrood-planning/src/krrood/planning/effect.py#L242-L245) (4 LOC)

```python
def change_of_binding(self, *, binding: Mapping[SymbolicExpression, Any]) -> StateChange
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `binding`: `Mapping[SymbolicExpression, Any]` — The values of `selected_expressions` for one result of `get_change_to_state_query`.

**Returns:** `StateChange` — What the effect changes for *binding*.

**Implementation Details:**
- Key calls: `StateChange`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.planning.effect.Effect.change_of_binding) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.planning.effect.Effect.change_of_binding`
