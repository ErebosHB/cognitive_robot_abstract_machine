[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.data_types`

- **Source:** [`cramph/src/cramph/data_types.py`](../../../../../cramph/src/cramph/data_types.py) (416 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 9 classes, 0 top-level functions, 16 total functions/methods (16 active, 0 test-only, 0 unreferenced)

## Overview

Defines the core enumerations and predicate definitions shared across `cramph` and every downstream framework. Provides `LifeCycleValue` (`NOT_STARTED`, `RUNNING`, `PAUSED`, `SUCCEEDED`, `FAILED`, `INTERRUPTED` with visualization colors/badges and `terminal_states`), trinary `ObservationStateValue` (`FALSE`, `UNKNOWN`, `TRUE`), `TransitionKind` (`START`, `PAUSE`, `SUCCEED`, `RESET`, `FAIL`, `INTERRUPT` with source states, defaults, and precedence), binary symbolic/value predicates (`LifeCyclePredicate`, `ObservationPredicate`, `ObservationReading`), and the `Framework` enum (`CORAPLEX`, `GISKARDPY`, `ROBOKUDO`, `SEGMIND`) for framework-agnostic ownership tagging.

> **Module docstring:** The enumerations and value types a statechart is described with: life cycle and
observation states, transition kinds and predicates.

## Contents

- **Classes:** [`LifeCycleValue`](#class-lifecyclevalue) (3 methods), [`ObservationStateValue`](#class-observationstatevalue) (1 methods), [`TransitionKind`](#class-transitionkind) (6 methods), [`LifeCyclePredicateDefinition`](#class-lifecyclepredicatedefinition) (2 methods), [`LifeCyclePredicate`](#class-lifecyclepredicate) (1 methods), [`ObservationReading`](#class-observationreading) (0 methods), [`ObservationPredicateDefinition`](#class-observationpredicatedefinition) (2 methods), [`ObservationPredicate`](#class-observationpredicate) (1 methods), [`Framework`](#class-framework) (0 methods)

## Classes

### Class `LifeCycleValue`

**Source:** [`cramph/src/cramph/data_types.py:L20-L103`](../../../../../cramph/src/cramph/data_types.py#L20-L103) | **Bases:** `IntEnum` | **Class references:** 50 prod, 50 test

Where a node is in its own execution, see
`cramph.statechart.Statechart`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color` | `Color` | *(required)* | The color a visualization draws a node in this state in. |
| `badge` | `str` | *(required)* | The short text a visualization labels a node in this state with. |

#### `LifeCycleValue.__new__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L76-L87`](../../../../../cramph/src/cramph/data_types.py#L76-L87) (12 LOC)

```python
def __new__(cls, value: int, color: Color, badge: str) -> LifeCycleValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `int` — The number this state is stored as.
- `color`: `Color` — The color a visualization draws a node in this state in.
- `badge`: `str` — The short text a visualization labels such a node with.

**Returns:** `LifeCycleValue` — The member standing for that state.

**Implementation Details:**
- Key calls: `int.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/data_types.py:135 (ObservationStateValue.__new__)`

#### `LifeCycleValue.terminal_states`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L91-L96`](../../../../../cramph/src/cramph/data_types.py#L91-L96) (6 LOC)

```python
@classmethod
@cache
def terminal_states(cls) -> frozenset[LifeCycleValue]
```

**Explanation:** Implementation defined in source.

**Returns:** `frozenset[LifeCycleValue]` — The states a node can only leave by being reset, which are the outcomes of the transitions that end a node.

**Implementation Details:**
- Key calls: `frozenset`, `TransitionKind.ending_kinds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/data_types.py:103 (LifeCycleValue.is_terminal)`, `cramph/src/cramph/data_types.py:299 (LifeCyclePredicate)`, `cramph/src/cramph/node.py:924 (LifeCycleTransitions.as_cases)`
- Test references: `test/cramph_test/test_statechart/test_data_types.py:162 (test_the_terminal_states_are_derived_only_once)`, `test/cramph_test/test_statechart/test_statechart.py:3682 (TestIsFailedOrInterrupted.test_a_node_that_has_not_ended_answers_false)`

#### `LifeCycleValue.is_terminal`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/data_types.py:L99-L103`](../../../../../cramph/src/cramph/data_types.py#L99-L103) (5 LOC)

```python
@property
def is_terminal(self) -> bool
```

**Explanation:** Returns `True` if this life-cycle state is in `LifeCycleValue.terminal_states()` (`SUCCEEDED`, `FAILED`, or `INTERRUPTED`), meaning the node has ended and can only leave this state through a reset. Used across `cramph` tick settlement, history tracking, and cross-package execution inspection.

**Returns:** `bool` — Whether a node in this state has ended.

**Implementation Details:**
- Key calls: `self.terminal_states`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 6, tests: 5)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:364 (SubtreeRebuild._rebuild_running_child)`
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:140 (LifeCycleChange.run_callback)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:3480 (TestLifeCyclePredicates.test_is_terminated_matches_the_terminal_states)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1953 (test_the_rules_of_a_rules_node_are_out_of_force_once_it_ended)`, `test/robokudo_test/test_statechart/test_annotator_nodes.py:48 (run_until_ended)`, `test/robokudo_test/test_statechart/test_perception_frames.py:42 (run_sequence_until_ended)`, `test/robokudo_test/test_statechart/test_perception_frames.py:181 (test_a_restarted_threaded_annotator_keeps_only_the_outcome_on_the_latest_perception_frame)`

### Class `ObservationStateValue`

**Source:** [`cramph/src/cramph/data_types.py:L109-L139`](../../../../../cramph/src/cramph/data_types.py#L109-L139) | **Bases:** `FloatEnum` | **Class references:** 50 prod, 50 test

The trinary truth values used throughout the statechart.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color` | `Color` | *(required)* | The color a visualization draws a node observing this in. |
| `badge` | `str` | *(required)* | The short text a visualization labels a node observing this with. |

#### `ObservationStateValue.__new__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L128-L139`](../../../../../cramph/src/cramph/data_types.py#L128-L139) (12 LOC)

```python
def __new__(cls, value: float, color: Color, badge: str) -> ObservationStateValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `float` — The number this truth value is stored as.
- `color`: `Color` — The color a visualization draws a node observing this in.
- `badge`: `str` — The short text a visualization labels such a node with.

**Returns:** `ObservationStateValue` — The member standing for that truth value.

**Implementation Details:**
- Key calls: `float.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/data_types.py:83 (LifeCycleValue.__new__)`

### Class `TransitionKind`

**Source:** [`cramph/src/cramph/data_types.py:L145-L248`](../../../../../cramph/src/cramph/data_types.py#L145-L248) | **Bases:** `Enum` | **Class references:** 50 prod, 44 test

The kinds of transitions a node takes through its life cycle, each decided by one
of its transition conditions.

#### `TransitionKind.source_states`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L184-L198`](../../../../../cramph/src/cramph/data_types.py#L184-L198) (15 LOC)

```python
@property
def source_states(self) -> frozenset[LifeCycleValue]
```

**Explanation:** Computes and returns the `source_states` value via `frozenset`.

**Returns:** `frozenset[LifeCycleValue]` — The lifecycle states from which this transition kind can trigger.

**Implementation Details:**
- Key calls: `frozenset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/data_types.py:248 (TransitionKind.can_trigger_from)`
- Test references: `test/cramph_test/test_statechart/test_data_types.py:109 (test_transition_kind_source_states)`, `test/cramph_test/test_statechart/test_data_types.py:118 (test_transition_kind_can_trigger_from)`

#### `TransitionKind.default_condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L201-L208`](../../../../../cramph/src/cramph/data_types.py#L201-L208) (8 LOC)

```python
@property
def default_condition(self) -> Scalar
```

**Explanation:** Computes and returns the `default_condition` value via `Scalar.const_false, Scalar.const_true`.

**Returns:** `Scalar` — The condition a node is created with for this transition, before anything wires it.

**Implementation Details:**
- Key calls: `Scalar.const_false`, `Scalar.const_true`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:1605 (StatechartNode._clear_owner_wiring)`, `cramph/src/cramph/node.py:2900 (CompositeNode._check_caller_wired_no_transitions)`

#### `TransitionKind.owner_wired_kinds`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L211-L216`](../../../../../cramph/src/cramph/data_types.py#L211-L216) (6 LOC)

```python
@classmethod
def owner_wired_kinds(cls) -> tuple[TransitionKind, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[TransitionKind, ...]` — The transitions the owner of a node wires, which are all but failing: a node declares its own failure.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1602 (StatechartNode._clear_owner_wiring)`, `cramph/src/cramph/node.py:2898 (CompositeNode._check_caller_wired_no_transitions)`

#### `TransitionKind.ending_kinds`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L219-L226`](../../../../../cramph/src/cramph/data_types.py#L219-L226) (8 LOC)

```python
@classmethod
def ending_kinds(cls) -> tuple[TransitionKind, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[TransitionKind, ...]` — The transitions that end a node, in the order they take precedence when several hold on the same tick: a node that arrived did what it was asked, and a node that cannot continue says more about itself than being stopped does.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Intra-package callers: `cramph/src/cramph/data_types.py:96 (LifeCycleValue.terminal_states)`, `cramph/src/cramph/node.py:1535 (StatechartNode._create_end_cases)`
- Test references: `test/cramph_test/test_statechart/test_data_types.py:145 (test_a_transition_that_does_not_end_a_node_has_no_outcome)`, `test/cramph_test/test_statechart/test_json_parsing.py:83 (test_ending_condition_round_trip)`, `test/cramph_test/test_statechart/test_statechart.py:1682 (TestTemplates.test_sequence_gives_a_terminal_step_no_ending_condition)`, `test/cramph_test/test_statechart/test_statechart.py:1681 (TestTemplates.test_sequence_gives_a_terminal_step_no_ending_condition)`, `test/cramph_test/test_statechart/test_statechart.py:2281 (TestLifeCycleTransitions.test_a_child_does_not_start_under_a_parent_ending_on_the_same_tick)` (+1 more)

#### `TransitionKind.outcome`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L229-L241`](../../../../../cramph/src/cramph/data_types.py#L229-L241) (13 LOC)

```python
@property
def outcome(self) -> LifeCycleValue
```

**Explanation:** Computes and returns the `outcome` value via `TransitionHasNoOutcomeError`.

**Returns:** `LifeCycleValue` — The terminal state this transition ends a node in.

**Implementation Details:**
- Key calls: `TransitionHasNoOutcomeError`
- Raises: `TransitionHasNoOutcomeError` (If this transition does not end a node.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 32)
- Polymorphic/dynamic production references: `cramph/src/cramph/data_types.py:96 (LifeCycleValue.terminal_states)`, `cramph/src/cramph/node.py:1533 (StatechartNode._create_end_cases)`
- Test references: `test/cramph_test/test_statechart/test_data_types.py:140 (test_an_ending_transition_yields_its_own_outcome)`, `test/cramph_test/test_statechart/test_data_types.py:151 (test_a_transition_that_does_not_end_a_node_has_no_outcome)`, `test/cramph_test/test_statechart/test_statechart.py:2304 (TestLifeCycleTransitions.test_a_child_does_not_start_under_a_parent_ending_on_the_same_tick)`, `test/cramph_test/test_statechart/test_statechart.py:2549 (TestLifeCycleOutcomes.test_an_ending_ancestor_interrupts_a_child_at_its_goal)`, `test/cramph_test/test_statechart/test_statechart.py:2785 (TestLifeCycleOutcomes.test_a_child_ends_the_same_way_whether_a_sibling_or_its_parent_ends_it)` (+27 more)

#### `TransitionKind.can_trigger_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L243-L248`](../../../../../cramph/src/cramph/data_types.py#L243-L248) (6 LOC)

```python
def can_trigger_from(self, *, life_cycle: LifeCycleValue) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `life_cycle`: `LifeCycleValue` — The lifecycle state to check.

**Returns:** `bool` — Whether this transition can trigger from the given lifecycle state.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 3)
- Polymorphic/dynamic production references: `cramph/src/cramph/plotters/graphviz.py:246 (StatechartGraphviz._build_condition_block)`, `cramph/src/cramph/plotters/graphviz.py:642 (StatechartGraphviz._is_dependency_active)`
- Test references: `test/cramph_test/test_statechart/test_data_types.py:119 (test_transition_kind_can_trigger_from)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:606 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:654 (test_terminal_node_condition_graying)`

### Class `LifeCyclePredicateDefinition`

**Source:** [`cramph/src/cramph/data_types.py:L255-L284`](../../../../../cramph/src/cramph/data_types.py#L255-L284) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

The truth table of a test on a node's life cycle state.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `true_states` | `frozenset[LifeCycleValue]` | *(required)* | The states in which the predicate is true; every other state makes it false. |

#### `LifeCyclePredicateDefinition.truth_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L265-L272`](../../../../../cramph/src/cramph/data_types.py#L265-L272) (8 LOC)

```python
def truth_value(self, *, life_cycle_value: LifeCycleValue) -> ObservationStateValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `life_cycle_value`: `LifeCycleValue` — The state to evaluate the predicate in.

**Returns:** `ObservationStateValue` — True if the predicate holds in that state, false otherwise.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 11)
- Intra-package callers: `cramph/src/cramph/node.py:730 (LifeCyclePredicateVariable.resolve)`, `cramph/src/cramph/node.py:740 (LifeCyclePredicateVariable.truth_value_at_tick)`
- Test references: `test/cramph_test/test_statechart/test_data_types.py:179 (test_a_life_cycle_predicate_expression_matches_its_truth_table)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:408 (test_condition_term_is_colored_by_the_value_of_the_term)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:433 (test_condition_term_is_colored_when_its_node_name_reads_as_an_operator)`, `test/cramph_test/test_statechart/test_statechart.py:2741 (TestLifeCycleOutcomes.test_a_child_an_ancestor_took_down_at_its_goal_has_not_succeeded)`, `test/cramph_test/test_statechart/test_statechart.py:3425 (TestLifeCyclePredicates.test_an_outcome_predicate_is_true_only_in_its_own_state)` (+6 more)

#### `LifeCyclePredicateDefinition.expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L274-L284`](../../../../../cramph/src/cramph/data_types.py#L274-L284) (11 LOC)

```python
def expression(self, *, life_cycle: Scalar) -> Scalar
```

**Explanation:** The same truth table as `truth_value`, but read off an expression rather
than a value.

**Parameters:**
- `life_cycle`: `Scalar` — The life cycle state to evaluate the predicate in.

**Returns:** `Scalar` — True if the predicate holds in that state, false otherwise.

**Implementation Details:**
- Key calls: `logic_or`, `Scalar`, `float`, `sorted`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 2)
- Intra-package callers: `cramph/src/cramph/node.py:2078 (StatechartNode.life_cycle_predicate_expression)`
- Test references: `test/cramph_test/test_statechart/test_data_types.py:175 (test_a_life_cycle_predicate_expression_matches_its_truth_table)`, `test/cramph_test/test_statechart/test_statechart.py:3761 (TestObservationPredicates.test_a_predicate_is_true_only_for_the_value_it_asks_about)`

### Class `LifeCyclePredicate`

**Source:** [`cramph/src/cramph/data_types.py:L287-L310`](../../../../../cramph/src/cramph/data_types.py#L287-L310) | **Bases:** `LifeCyclePredicateDefinition`, `Enum` | **Class references:** 36 prod, 29 test

A test on the life cycle state of a node, which may be used in transition conditions
and observations.

Every member is binary: a node that has not ended, or ended some other way, did not
end the way an outcome predicate asks about.

#### `LifeCyclePredicate.attribute_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L305-L310`](../../../../../cramph/src/cramph/data_types.py#L305-L310) (6 LOC)

```python
@property
def attribute_name(self) -> str
```

**Explanation:** Read-only property returning `self.name.lower()`.

**Returns:** `str` — The name this predicate is reached under on a node, also used to render it inside a condition.

**Implementation Details:**
- Key calls: `self.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 10)
- Intra-package callers: `cramph/src/cramph/node.py:619 (DerivedConditionVariable.display_name)`, `cramph/src/cramph/node.py:628 (DerivedConditionVariable.reference)`, `cramph/src/cramph/node.py:2097 (StatechartNode._life_cycle_predicate)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:414 (test_condition_term_is_colored_by_the_value_of_the_term)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:439 (test_condition_term_is_colored_when_its_node_name_reads_as_an_operator)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:602 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:598 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:594 (test_conditions_are_grayed_out_when_not_triggerable)` (+5 more)

### Class `ObservationReading`

**Source:** [`cramph/src/cramph/data_types.py:L316-L329`](../../../../../cramph/src/cramph/data_types.py#L316-L329) | **Bases:** `Enum` | **Class references:** 9 prod, 0 test

Which of a node's observations a test reads.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ObservationPredicateDefinition`

**Source:** [`cramph/src/cramph/data_types.py:L333-L366`](../../../../../cramph/src/cramph/data_types.py#L333-L366) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

A test whether one of a node's observations is a particular value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reading` | `ObservationReading` | *(required)* | The observation the test reads. |
| `observed_value` | `ObservationStateValue` | *(required)* | The value the test is true for; every other value, unknown included, makes it false. |

#### `ObservationPredicateDefinition.truth_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L348-L357`](../../../../../cramph/src/cramph/data_types.py#L348-L357) (10 LOC)

```python
def truth_value(self, *, observation: ObservationStateValue) -> ObservationStateValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `observation`: `ObservationStateValue` — The observation to evaluate the test on.

**Returns:** `ObservationStateValue` — True if `observation` is `observed_value`, false otherwise.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 10)
- Intra-package callers: `cramph/src/cramph/node.py:791 (ObservationPredicateVariable.resolve)`, `cramph/src/cramph/node.py:810 (ObservationPredicateVariable.truth_value_at_tick)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:408 (test_condition_term_is_colored_by_the_value_of_the_term)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:433 (test_condition_term_is_colored_when_its_node_name_reads_as_an_operator)`, `test/cramph_test/test_statechart/test_statechart.py:2741 (TestLifeCycleOutcomes.test_a_child_an_ancestor_took_down_at_its_goal_has_not_succeeded)`, `test/cramph_test/test_statechart/test_statechart.py:3425 (TestLifeCyclePredicates.test_an_outcome_predicate_is_true_only_in_its_own_state)`, `test/cramph_test/test_statechart/test_statechart.py:3472 (TestLifeCyclePredicates.test_phase_predicate_is_binary_in_every_state)` (+5 more)

#### `ObservationPredicateDefinition.expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L359-L366`](../../../../../cramph/src/cramph/data_types.py#L359-L366) (8 LOC)

```python
def expression(self, *, observation: Scalar) -> Scalar
```

**Explanation:** The same test as `truth_value`, read off an expression rather than a value.

**Parameters:**
- `observation`: `Scalar` — The observation to evaluate the test on.

**Returns:** `Scalar` — True if `observation` is `observed_value`, false otherwise.

**Implementation Details:**
- Key calls: `Scalar`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 1)
- Intra-package callers: `cramph/src/cramph/node.py:816 (ObservationPredicateVariable.expression)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:3761 (TestObservationPredicates.test_a_predicate_is_true_only_for_the_value_it_asks_about)`

### Class `ObservationPredicate`

**Source:** [`cramph/src/cramph/data_types.py:L369-L385`](../../../../../cramph/src/cramph/data_types.py#L369-L385) | **Bases:** `ObservationPredicateDefinition`, `Enum` | **Class references:** 10 prod, 21 test

A two-valued test on what a node observes, which may be used in transition conditions
and observation expressions alike.

#### `ObservationPredicate.attribute_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/data_types.py:L380-L385`](../../../../../cramph/src/cramph/data_types.py#L380-L385) (6 LOC)

```python
@property
def attribute_name(self) -> str
```

**Explanation:** Read-only property returning `self.name.lower()`.

**Returns:** `str` — The name this predicate is reached under on a node, also used to render it inside a condition.

**Implementation Details:**
- Key calls: `self.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 10)
- Intra-package callers: `cramph/src/cramph/node.py:2172 (StatechartNode._observation_predicate)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:414 (test_condition_term_is_colored_by_the_value_of_the_term)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:439 (test_condition_term_is_colored_when_its_node_name_reads_as_an_operator)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:602 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:598 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:594 (test_conditions_are_grayed_out_when_not_triggerable)` (+5 more)

### Class `Framework`

**Source:** [`cramph/src/cramph/data_types.py:L391-L416`](../../../../../cramph/src/cramph/data_types.py#L391-L416) | **Bases:** `StrEnum` | **Class references:** 18 prod, 50 test

The frameworks that tick statechart nodes. Every framework reading a statechart
imports this enum, so a node names the framework that ticks it without the reader
importing anything of that framework.

*No methods defined directly on this class (pure data/enum/marker class).*
