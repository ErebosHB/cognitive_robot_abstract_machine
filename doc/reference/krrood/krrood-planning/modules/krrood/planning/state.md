[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-planning`)](../../../README.md)

# Module `krrood.planning.state`

- **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py) (310 lines)
- **Package / Subpackage:** `krrood/krrood-planning`
- **Definitions:** 1 classes, 0 top-level functions, 14 total functions/methods (11 active, 2 test-only, 1 unreferenced)

## Overview

Implements the immutable, hashable `State` dataclass (subclassing EQL's `TermReader`) that layers fluent `assignments`, `insertions` (`CollectionInsertion`), `added_objects`, and `removed_objects` over live Python objects without mutating them. Integrates directly with EQL query evaluation (`value_of_term`, `existing_values`, `added_instances_of`, `without_removed_objects`) and provides functional state transitions through `add_facts`, `apply_effects`, `apply_action`, `add_objects`, and `remove_objects`.

> **Module docstring:** States that assign values to ground terms, and add and remove objects, without changing
live objects.

## Contents

- **Classes:** [`State`](#class-state) (14 methods)

## Classes

### Class `State`

**Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L42-L310`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L42-L310) | **Bases:** `TermReader` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 0 prod, 50 test

A valuation of *fluents*: ground terms whose value a state can change, each with its
`krrood.entity_query_language.ground_term.FunctionKey` as fluent symbol. A
derived fluent, such as a predicate, follows the state only where its body is EQL;
once assigned, it keeps the assigned value and no longer follows its inputs.

>>> from dataclasses import dataclass
>>> from krrood.entity_query_language.factories import a, literal
>>> @dataclass
... class Box:
...     color: str
>>> box = Box("red")
>>> state = State().add_facts(literal(box).color == "blue")
>>> a(Box).from_(domain=[box]).color.tolist(state=state)
['blue']
>>> box.color
'red'

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `assignments` | `dict[GroundTerm, Any]` | `field(default_factory=dict)` | The value of every ground term this state changes.  Never mutated; a changed state is a new `State`. |
| `added_objects` | `dict[int, Any]` | `field(default_factory=dict)` | The objects this state adds to the live symbol graph's instances, keyed by their `id`. A variable without a domain ranges over them too.  Never mutated; a changed state is a new `State`. |
| `insertions` | `dict[GroundTerm, CollectionInsertion]` | `field(default_factory=dict)` | The elements this state inserts into the collection each ground term holds, on top of its assigned or live value.  Never mutated; a changed state is a new `State`. |
| `removed_objects` | `dict[int, Any]` | `field(default_factory=dict)` | The objects this state removes from the live symbol graph's instances, keyed by their `id`. Every variable domain, and every ground term whose value is a collection of elements, reads without them; a literal still names its object.  Never mutated; a changed state is a new `State`. |

#### `State.__hash__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L94-L105`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L94-L105) (12 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Computes a hash value so instances can be stored in sets and dictionary keys.

**Returns:** `int` — A hash of what this state changes, so equal states hash alike.

**Implementation Details:**
- Key calls: `hash`, `frozenset`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `State.assigned_functions`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L108-L115`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L108-L115) (8 LOC)

```python
@cached_property
def assigned_functions(self) -> frozenset[FunctionKey]
```

**Explanation:** Cached property returning `frozenset((term.function_key for term in (*self.assignments, *self.insertions)))`.

**Returns:** `frozenset[FunctionKey]` — The `krrood.entity_query_language.ground_term.GroundTerm.function_key` of every ground term this state assigns or inserts into.

**Implementation Details:**
- Key calls: `frozenset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:265 (State.value_of_term)`

#### `State.add_facts`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L117-L129`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L117-L129) (13 LOC)

```python
def add_facts(self, *facts: SymbolicExpression) -> State
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `*facts`: `SymbolicExpression` — Conditions that each fix the value of ground terms, as `krrood.planning.fact.Fact.from_condition` reads them. A fact whose expression has variables fixes the ground term for every binding of them.

**Returns:** `State` — A new state that assigns the values *facts* state on top of this state's own assignments, a later value winning where two assign a ground term. Each fact reads its bindings and values in the state the facts before it build.

**Implementation Details:**
- Key calls: `reduce`, `state.apply_effects`, `Assignment`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (50 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 50)
- Test references: `test/krrood_test/test_planning/test_assertive_knowledge_action.py:192 (test_rejected_action_names_the_conditions_that_fail_in_the_state)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:329 (test_action_whose_precondition_is_true_is_applied)`, `test/krrood_test/test_planning/test_effect.py:147 (test_numpy_number_is_accepted_for_a_float_field)`, `test/krrood_test/test_planning/test_effect.py:181 (test_assignment_replaces_what_was_inserted_before)`, `test/krrood_test/test_planning/test_state.py:113 (TwoTowers.b_on_c)` (+45 more)

#### `State.apply_effects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L131-L146`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L131-L146) (16 LOC)

```python
def apply_effects(self, *effects: Effect) -> State
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `*effects`: `Effect` — The effects to apply.

**Returns:** `State` — A new state that makes the change of every effect, each read in this state, a later effect winning where two assign a ground term.

**Implementation Details:**
- Key calls: `reduce`, `state._apply_change_`, `self._changes_of_effect_`
- Raises: `ConflictingAssignments` (If one effect gives a ground term two different values.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 11)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:196 (State.apply_action)`
- Test references: `test/krrood_test/test_planning/test_effect.py:40 (test_conditional_effect_changes_only_the_bindings_its_condition_holds_for)`, `test/krrood_test/test_planning/test_effect.py:54 (test_conditional_effect_whose_condition_fails_changes_nothing)`, `test/krrood_test/test_planning/test_effect.py:62 (test_effect_value_depends_on_the_binding)`, `test/krrood_test/test_planning/test_effect.py:71 (test_conditional_removal_removes_only_the_matching_objects)`, `test/krrood_test/test_planning/test_effect.py:82 (test_effect_changes_each_selected_binding_once)` (+6 more)

#### `State._changes_of_effect_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L148-L167`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L148-L167) (20 LOC)

```python
def _changes_of_effect_(self, *, effect: Effect) -> list[StateChange]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `effect`: `Effect` — An effect read in this state.

**Returns:** `list[StateChange]` — The change of *effect* for each of its bindings.

**Implementation Details:**
- Key calls: `change.assignments.items`, `ConflictingAssignments`, `effect.change_of_binding`, `effect.get_change_to_state_query().evaluate`, `effect.get_change_to_state_query`
- Raises: `ConflictingAssignments` (If two of these changes give a ground term different values.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:142 (State.apply_effects)`

#### `State.apply_action`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L169-L196`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L169-L196) (28 LOC)

```python
def apply_action(self, *, action: AssertiveKnowledgeAction) -> State
```

**Explanation:** Applies a ground `AssertiveKnowledgeAction` to the current immutable `State` and returns the resulting successor `State`. First verifies that none of the action's `parameter_values` belong to `self.removed_objects` (raising `KnowledgeActionParameterIsRemoved`), lifts the ground action with `action.to_symbolic()`, and checks its `precondition()` against `self` via `ConditionEvaluation.from_condition` (raising `KnowledgeActionIsNotApplicable` with the failing clauses if unsatisfied) before delegating to `self.apply_effects(*symbolic_action.effects())`. Heavily exercised by the planning test suite (22 test calls).

**Parameters:**
- `action`: `AssertiveKnowledgeAction` — A ground action.

**Returns:** `State` — A new state that makes the change of every effect of *action*, as `apply_effects` does.

**Implementation Details:**
- Key calls: `self.apply_effects`, `symbolic_action.effects`, `KnowledgeActionIsNotApplicable`, `ConditionEvaluation.from_condition`, `symbolic_action.precondition`, `action.to_symbolic`, `KnowledgeActionParameterIsRemoved`, `action.parameter_values.values`, `id`
- Raises: `KnowledgeActionIsNotApplicable` (If this state does not satisfy the precondition of *action*.); `KnowledgeActionParameterIsRemoved` (If this state removes an object a parameter of *action* holds.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (22 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 22)
- Test references: `test/krrood_test/test_planning/test_assertive_knowledge_action.py:106 (test_applicable_actions_read_the_state)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:126 (test_parameters_range_over_objects_the_state_adds)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:140 (test_parameters_never_range_over_objects_the_state_removes)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:168 (test_applying_an_action_that_is_not_applicable_is_rejected)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:179 (test_rejected_action_names_the_conditions_that_fail)` (+17 more)

#### `State._apply_change_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L198-L225`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L198-L225) (28 LOC)

```python
def _apply_change_(self, *, change: StateChange) -> State
```

**Explanation:** Produces a new `State` by functionally folding a single `StateChange` delta onto `self`. Drops any prior `insertions` for ground terms overwritten by `change.assignments`, appends new `CollectionInsertion` deltas onto existing ones via `earlier.extend(...)`, merges `self.assignments | change.assignments`, and chains `.add_objects(*change.added_objects).remove_objects(*change.removed_objects)` to update object existence maps without mutating the source state.

**Parameters:**
- `change`: `StateChange` — What an effect changes.

**Returns:** `State` — A new state that makes *change* on top of this state; an assignment drops what this state inserted into its ground term.

**Implementation Details:**
- Key calls: `State(assignments=self.assignments | change.assignments, insertions=insertions, added_objects=self.added_objects, remove`, `State(assignments=self.assignments | change.assignments, insertions=insertions, added_objects=self.added_objects, remove`, `State`, `change.insertions.items`, `insertions.get`, `earlier.extend`, `self.insertions.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-planning/src/krrood/planning/state.py:145 (State.apply_effects)`

#### `State.add_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L227-L243`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L227-L243) (17 LOC)

```python
def add_objects(self, *objects: Any) -> State
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `*objects`: `Any` — The objects to add.

**Returns:** `State` — A new state in which *objects* exist, whether this state removed them or never had them.

**Implementation Details:**
- Key calls: `State`, `id`, `self.removed_objects.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 13)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:217 (State._apply_change_)`
- Test references: `test/krrood_test/test_planning/test_state_objects.py:89 (test_match_without_domain_ranges_over_objects_the_state_adds)`, `test/krrood_test/test_planning/test_state_objects.py:118 (test_match_without_domain_ranges_over_objects_added_and_removed_together)`, `test/krrood_test/test_planning/test_state_objects.py:146 (test_objects_of_another_type_are_not_in_the_domain)`, `test/krrood_test/test_planning/test_state_objects.py:162 (test_state_objects_never_change_the_live_objects)`, `test/krrood_test/test_planning/test_state_objects.py:201 (test_removed_object_leaves_the_collections_the_state_assigns)` (+8 more)

#### `State.remove_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L245-L262`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L245-L262) (18 LOC)

```python
def remove_objects(self, *objects: Any) -> State
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `*objects`: `Any` — The objects to remove.

**Returns:** `State` — A new state in which *objects* do not exist, whether they are live or this state added them.

**Implementation Details:**
- Key calls: `State`, `self.added_objects.items`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 13)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:217 (State._apply_change_)`
- Test references: `test/krrood_test/test_planning/test_state_objects.py:104 (test_match_without_domain_skips_objects_the_state_removes)`, `test/krrood_test/test_planning/test_state_objects.py:118 (test_match_without_domain_ranges_over_objects_added_and_removed_together)`, `test/krrood_test/test_planning/test_state_objects.py:138 (test_one_query_reads_the_objects_of_each_state_it_is_evaluated_with)`, `test/krrood_test/test_planning/test_state_objects.py:162 (test_state_objects_never_change_the_live_objects)`, `test/krrood_test/test_planning/test_state_objects.py:179 (test_removed_object_leaves_the_collections_that_hold_it)` (+8 more)

#### `State.value_of_term`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L264-L276`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L264-L276) (13 LOC)

```python
def value_of_term(self, *, term: GroundTerm) -> TermValue | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `term`: `GroundTerm` — The ground term to read.

**Returns:** `TermValue | None` — The value of *term*, or `None` when it has none.

**Implementation Details:**
- Key calls: `self._without_removed_objects_`, `TermValue`, `insertion.insert_into`, `self.insertions.get`, `term.live_term_value`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.TermReader.value_of_term) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.TermReader.value_of_term`

#### `State._without_removed_objects_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L278-L287`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L278-L287) (10 LOC)

```python
def _without_removed_objects_(self, *, term_value: TermValue | None) -> TermValue | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `term_value`: `TermValue | None` — The value of a ground term, or `None` where it has none.

**Returns:** `TermValue | None` — *term_value* as `without_removed_objects` reads its value.

**Implementation Details:**
- Key calls: `TermValue`, `self.without_removed_objects`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:266 (State.value_of_term)`, `krrood/krrood-planning/src/krrood/planning/state.py:276 (State.value_of_term)`

#### `State.without_removed_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L289-L302`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L289-L302) (14 LOC)

```python
def without_removed_objects(self, *, value: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — The value of a ground term.

**Returns:** `Any` — *value* without the objects this state removes when it is a collection of elements that holds any of them, as a new collection of the same type; otherwise *value* itself.

**Implementation Details:**
- Key calls: `type(value)`, `type`, `id`, `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:287 (State._without_removed_objects_)`

#### `State.existing_values`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L304-L305`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L304-L305) (2 LOC)

```python
def existing_values(self, *, values: Iterable[T]) -> Iterator[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `Iterable[T]` — Values of a domain, as the live objects hold them.

**Returns:** `Iterator[T]` — The values of *values* that exist in the evaluation, in their order.

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.TermReader.existing_values) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.TermReader.existing_values`

#### `State.added_instances_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/state.py:L307-L310`](../../../../../../../krrood/krrood-planning/src/krrood/planning/state.py#L307-L310) (4 LOC)

```python
def added_instances_of(self, *, type_: type[T]) -> Iterator[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_`: `type[T]` — The type whose instances to read.

**Returns:** `Iterator[T]` — The instances of *type_* that exist in the evaluation in addition to the live ones.

**Implementation Details:**
- Key calls: `self.added_objects.values`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.TermReader.added_instances_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.TermReader.added_instances_of`
