[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.node`

- **Source:** [`cramph/src/cramph/node.py`](../../../../../cramph/src/cramph/node.py) (3362 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 28 classes, 1 top-level functions, 230 total functions/methods (215 active, 14 test-only, 1 unreferenced)

## Overview

Core node abstraction layer defining `StatechartNode`, `CompositeNode`, transition conditions (`TransitionCondition`), symbolic node-state variables (`NodeStateVariable`, `ConditionVariable`, `ObservationVariable`, `LifeCycleVariable`, `LastObservationVariable`, `DerivedConditionVariable`, `LifeCyclePredicateVariable`, `ObservationPredicateVariable`), outcome-ownership mixins (`EndedByOwner`, `SucceedsOnObservingTrue`, `FailsOnObservingFalse`), terminal nodes (`TerminalNode`, `EndStatechart`, `CancelStatechart`), `ThreadPayloadMonitor`, and cross-framework JSON serialization (`ReadingFramework`, `DeserializedNodeTracker`, `StructureCopyNode`, `StructureCopyCompositeNode`, `expanded_child_field`). Implements the per-node symbolic life-cycle state machine (`create_lifecycle_transitions`, `create_life_cycle_forced_by_parent`), hierarchy navigation, subtree rebuilding (`NodeRebuild`, `rebuilt_by`), and framework-level node/structure ownership checks.

> **Module docstring:** The nodes of a statechart, the conditions of their transitions and the variables those
conditions read.

## Contents

- **Top-Level Functions:** [`expanded_child_field`](#expanded_child_field)
- **Classes:** [`NodeJSONKey`](#class-nodejsonkey) (0 methods), [`TransitionConditionJSONKey`](#class-transitionconditionjsonkey) (0 methods), [`TransitionCondition`](#class-transitioncondition) (23 methods), [`NodeStateVariable`](#class-nodestatevariable) (4 methods), [`ConditionVariable`](#class-conditionvariable) (1 methods), [`ObservationVariable`](#class-observationvariable) (1 methods), [`LifeCycleVariable`](#class-lifecyclevariable) (1 methods), [`LastObservationVariable`](#class-lastobservationvariable) (3 methods), [`DerivedConditionVariable`](#class-derivedconditionvariable) (7 methods), [`LifeCyclePredicateVariable`](#class-lifecyclepredicatevariable) (5 methods), [`ObservationPredicateVariable`](#class-observationpredicatevariable) (6 methods), [`ConditionVariableReference`](#class-conditionvariablereference) (4 methods), [`NodeArtifacts`](#class-nodeartifacts) (0 methods), [`LifeCycleTransitions`](#class-lifecycletransitions) (1 methods), [`StatechartNode`](#class-statechartnode) (109 methods), [`NodeRebuild`](#class-noderebuild) (3 methods), [`EndedByOwner`](#class-endedbyowner) (1 methods), [`SucceedsOnObservingTrue`](#class-succeedsonobservingtrue) (1 methods), [`FailsOnObservingFalse`](#class-failsonobservingfalse) (1 methods), [`StructureCopyNode`](#class-structurecopynode) (0 methods), [`DeserializedNodeTracker`](#class-deserializednodetracker) (4 methods), [`ReadingFramework`](#class-readingframework) (1 methods), [`CompositeNode`](#class-compositenode) (29 methods), [`StructureCopyCompositeNode`](#class-structurecopycompositenode) (0 methods), [`ThreadPayloadMonitor`](#class-threadpayloadmonitor) (4 methods), [`TerminalNode`](#class-terminalnode) (2 methods), [`EndStatechart`](#class-endstatechart) (7 methods), [`CancelStatechart`](#class-cancelstatechart) (11 methods)

## Top-Level Functions

### `expanded_child_field`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2598-L2611`](../../../../../cramph/src/cramph/node.py#L2598-L2611) (14 LOC)

```python
def expanded_child_field(default: Any=MISSING) -> Any
```

**Explanation:** Dataclass field factory (`init=False`, `JSONMetadata(serialize=True)`) for attributes of a `CompositeNode` that store child nodes created during `expand()`. Ensures expanded children are preserved across JSON serialization because receiving processes do not re-run `expand()`; used extensively across `cramph`, `giskardpy`, and `coraplex`.

**Contract (Docstring):** Declares a field of a composite node that holds a child the node creates in
`CompositeNode.expand`.

A statechart is sent through JSON after its composite nodes expanded, and the
receiver does not expand them again, so such a field is serialized explicitly.

**Parameters:**
- `default`: `Any` = `MISSING` — The value of the field before the node expanded; without one, the field does not exist until then.

**Returns:** `Any`

**Implementation Details:**
- Key calls: `field`, `JSONMetadata(serialize=True).as_dict`, `JSONMetadata`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 34, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:240 (GoalAction)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:165 (InsertCylinder)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:170 (InsertCylinder)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:175 (InsertCylinder)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:180 (InsertCylinder)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:185 (InsertCylinder)` (+3 more)
- Intra-package callers: `cramph/src/cramph/failure_handling.py:117 (HandledOnFailure)`, `cramph/src/cramph/nodes_for_testing.py:148 (CompositeNodeWithChainedChildren)`, `cramph/src/cramph/nodes_for_testing.py:153 (CompositeNodeWithChainedChildren)`, `cramph/src/cramph/nodes_for_testing.py:193 (CompositeNodeWithNestedCompositeChild)`, `cramph/src/cramph/nodes_for_testing.py:218 (CompositeNodeCancellingIfChildRunsAfterItsEnd)`, `cramph/src/cramph/nodes_for_testing.py:224 (CompositeNodeCancellingIfChildRunsAfterItsEnd)` (+28 more)

## Classes

### Class `NodeJSONKey`

**Source:** [`cramph/src/cramph/node.py:L93-L114`](../../../../../cramph/src/cramph/node.py#L93-L114) | **Bases:** `StrEnum` | **Class references:** 5 prod, 2 test

Keys a serialized node carries on top of its dataclass fields.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TransitionConditionJSONKey`

**Source:** [`cramph/src/cramph/node.py:L117-L135`](../../../../../cramph/src/cramph/node.py#L117-L135) | **Bases:** `StrEnum` | **Class references:** 6 prod, 5 test

Keys a serialized transition condition carries.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TransitionCondition`

**Source:** [`cramph/src/cramph/node.py:L142-L495`](../../../../../cramph/src/cramph/node.py#L142-L495) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 34 prod, 5 test

The condition deciding when one transition of a node's life cycle happens.

A condition is two-valued: it combines two-valued node variables, such as
`StatechartNode.observes_true` or
`StatechartNode.is_succeeded`, with `and`, `or` and `not`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `TransitionKind` | *(required)* | The type of transition associated with this condition. |
| `expression` | `Scalar` | `field(default_factory=Scalar.const_false)` | The two-valued expression deciding when the transition happens. |
| `owner` | `StatechartNode \| None` | `field(default=None)` | The node this transition belongs to. |

#### `TransitionCondition.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/node.py:L165-L166`](../../../../../cramph/src/cramph/node.py#L165-L166) (2 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Computes a hash from `(str(self), self.kind, self.owner.index)` so conditions can be deduplicated or stored in sets and dicts within a compiled statechart.

**Returns:** `int`

**Implementation Details:**
- Key calls: `hash`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TransitionCondition.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/node.py:L168-L169`](../../../../../cramph/src/cramph/node.py#L168-L169) (2 LOC)

```python
def __eq__(self, other: object) -> bool
```

**Explanation:** Compares two `TransitionCondition` instances by checking equality of `hash(self) == hash(other)`, equating conditions that share the same rendered expression string, `TransitionKind`, and owning node index.

**Parameters:**
- `other`: `object`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TransitionCondition.create_true`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L172-L182`](../../../../../cramph/src/cramph/node.py#L172-L182) (11 LOC)

```python
@classmethod
def create_true(cls, *, kind: TransitionKind, owner: StatechartNode | None=None) -> Self
```

**Explanation:** Creates a condition that always evaluates to true.

**Parameters:**
- `kind`: `TransitionKind` — The type of transition this condition controls.
- `owner`: `StatechartNode | None` = `None` — The node this condition belongs to.

**Returns:** `Self` — The new condition.

**Implementation Details:**
- Key calls: `cls`, `Scalar.const_true`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1060 (StatechartNode.__post_init__)`

#### `TransitionCondition.create_false`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L185-L195`](../../../../../cramph/src/cramph/node.py#L185-L195) (11 LOC)

```python
@classmethod
def create_false(cls, *, kind: TransitionKind, owner: StatechartNode | None=None) -> Self
```

**Explanation:** Creates a condition that always evaluates to false.

**Parameters:**
- `kind`: `TransitionKind` — The type of transition this condition controls.
- `owner`: `StatechartNode | None` = `None` — The node this condition belongs to.

**Returns:** `Self` — The new condition.

**Implementation Details:**
- Key calls: `cls`, `Scalar.const_false`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1063 (StatechartNode.__post_init__)`, `cramph/src/cramph/node.py:1066 (StatechartNode.__post_init__)`, `cramph/src/cramph/node.py:1069 (StatechartNode.__post_init__)`, `cramph/src/cramph/node.py:1072 (StatechartNode.__post_init__)`, `cramph/src/cramph/node.py:1075 (StatechartNode.__post_init__)`

#### `TransitionCondition.update_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L197-L212`](../../../../../cramph/src/cramph/node.py#L197-L212) (16 LOC)

```python
def update_expression(self, *, new_expression: Scalar, child: StatechartNode) -> None
```

**Explanation:** Replaces the expression of this condition, rejecting invalid expressions.

**Parameters:**
- `new_expression`: `Scalar` — The expression to evaluate for this transition.
- `child`: `StatechartNode` — The node the new expression is set on.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._child`, `self.expression`
- Key calls: `self.owner._structure_change_recorder._record_changed_condition`, `self._sanity_check`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1595 (StatechartNode.set_condition)`, `cramph/src/cramph/node.py:1928 (StatechartNode.start_condition)`, `cramph/src/cramph/node.py:1944 (StatechartNode.pause_condition)`, `cramph/src/cramph/node.py:1960 (StatechartNode.success_condition)`, `cramph/src/cramph/node.py:1976 (StatechartNode.interrupt_condition)`, `cramph/src/cramph/node.py:1994 (StatechartNode.reset_condition)` (+1 more)

#### `TransitionCondition._sanity_check`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L214-L224`](../../../../../cramph/src/cramph/node.py#L214-L224) (11 LOC)

```python
def _sanity_check(self, *, new_expression: Scalar) -> None
```

**Explanation:** Rejects expressions that may not be used as a transition condition.

**Parameters:**
- `new_expression`: `Scalar` — The expression to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._check_no_terminal_node`, `self._check_owner_not_in_start_condition`, `self._check_is_two_valued_logic`, `self._check_only_condition_variables`, `self._check_condition_is_variable_or_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:206 (TransitionCondition.update_expression)`

#### `TransitionCondition._check_condition_is_variable_or_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L226-L235`](../../../../../cramph/src/cramph/node.py#L226-L235) (10 LOC)

```python
def _check_condition_is_variable_or_expression(self, *, new_expression: Scalar) -> None
```

**Explanation:** Rejects values that are not symbolic expressions.

**Parameters:**
- `new_expression`: `Scalar` — The expression to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `InputNotExpressionError`
- Raises: `InputNotExpressionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:220 (TransitionCondition._sanity_check)`

#### `TransitionCondition._check_only_condition_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L237-L249`](../../../../../cramph/src/cramph/node.py#L237-L249) (13 LOC)

```python
def _check_only_condition_variables(self, *, new_expression: Scalar) -> None
```

**Explanation:** Rejects expressions that reference state a transition may not read.

**Parameters:**
- `new_expression`: `Scalar` — The expression to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `new_expression.free_variables`, `isinstance`, `UnsupportedConditionVariableError`
- Raises: `UnsupportedConditionVariableError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:221 (TransitionCondition._sanity_check)`

#### `TransitionCondition._check_is_two_valued_logic`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L252-L260`](../../../../../cramph/src/cramph/node.py#L252-L260) (9 LOC)

```python
@staticmethod
def _check_is_two_valued_logic(*, new_expression: Scalar) -> None
```

**Explanation:** Rejects expressions built from anything but the two-valued logic operators, which
could not be rendered and parsed back.

**Parameters:**
- `new_expression`: `Scalar` — The expression to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `sm.boolean_expression_to_str`
- Raises: `CannotConvertToStringError` (If `new_expression` has no rendered form.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:222 (TransitionCondition._sanity_check)`

#### `TransitionCondition._check_no_terminal_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L262-L277`](../../../../../cramph/src/cramph/node.py#L262-L277) (16 LOC)

```python
def _check_no_terminal_node(self, *, new_expression: Scalar) -> None
```

**Explanation:** Rejects references to nodes that end the statechart.

> **Note:** Runs after `_check_only_condition_variables`, so every free
    variable is known to refer to a node.

**Parameters:**
- `new_expression`: `Scalar` — The expression to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `new_expression.free_variables`, `isinstance`, `TerminalNodeInConditionError`
- Raises: `TerminalNodeInConditionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:224 (TransitionCondition._sanity_check)`

#### `TransitionCondition._check_owner_not_in_start_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L279-L294`](../../../../../cramph/src/cramph/node.py#L279-L294) (16 LOC)

```python
def _check_owner_not_in_start_condition(self, *, new_expression: Scalar) -> None
```

**Explanation:** Rejects start conditions that reference the state of their own node.

> **Note:** Runs after `_check_only_condition_variables`, so every free
    variable is known to refer to a node.

**Parameters:**
- `new_expression`: `Scalar` — The expression to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `new_expression.free_variables`, `SelfInStartConditionError`
- Raises: `SelfInStartConditionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:223 (TransitionCondition._sanity_check)`

#### `TransitionCondition.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L297-L306`](../../../../../cramph/src/cramph/node.py#L297-L306) (10 LOC)

```python
@property
def variables(self) -> list[ConditionVariable]
```

**Explanation:** Read-only property returning `[variable for variable in self.expression.free_variables() if isinstance(variable, ConditionVariable)]`.

**Returns:** `list[ConditionVariable]` — The terms of this condition, each knowing how it is written and what it currently evaluates to.

**Implementation Details:**
- Key calls: `self.expression.free_variables`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `cramph/src/cramph/compiler.py:295 (StatechartCompiler._validate_condition_scope)`, `cramph/src/cramph/node.py:331 (TransitionCondition.node_dependencies)`, `cramph/src/cramph/plotters/graphviz.py:313 (StatechartGraphviz._render_condition)`
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:245 (test_structure_copy_conditions_read_the_copied_nodes)`, `test/cramph_test/test_statechart/test_json_parsing.py:240 (test_structure_copy_conditions_read_the_copied_nodes)`, `test/cramph_test/test_statechart/test_statechart.py:3572 (TestLifeCyclePredicates.test_variables_are_the_variables_the_condition_reads)`

#### `TransitionCondition.was_true_at_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L308-L324`](../../../../../cramph/src/cramph/node.py#L308-L324) (17 LOC)

```python
def was_true_at_tick(self, *, history: StateHistory, tick: int) -> bool
```

**Explanation:** Evaluates whether this transition condition held in a recorded `StateHistory` snapshot at `tick`. Extracts all free `DerivedConditionVariable` symbols, short-circuits constant expressions via `is_constant_true()`, or substitutes each variable with `variable.truth_value_at_tick(history=history, tick=tick)` and checks whether the resulting scalar is constant true. Used in post-mortem history and failure analysis.

**Parameters:**
- `history`: `StateHistory` — The history of the statechart the condition's nodes run in.
- `tick`: `int` — A tick the history covers.

**Returns:** `bool` — Whether the condition was true in the state recorded at `tick`.

**Implementation Details:**
- Key calls: `value.is_constant_true`, `self.expression.substitute`, `Scalar`, `float`, `variable.truth_value_at_tick`, `self.expression.is_constant_true`, `self.expression.free_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:350 (FailureDiagnoser.edges_from_conditions_that_ended)`
- Test references: `test/cramph_test/test_statechart/test_causal_edges.py:173 (test_a_condition_held_only_at_the_ticks_its_nodes_made_it_true)`

#### `TransitionCondition.node_dependencies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L327-L331`](../../../../../cramph/src/cramph/node.py#L327-L331) (5 LOC)

```python
@property
def node_dependencies(self) -> list[StatechartNode]
```

**Explanation:** Read-only property returning `[variable.statechart_node for variable in self.variables]`.

**Returns:** `list[StatechartNode]` — The nodes this condition reads.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 4)
- Intra-package callers: `cramph/src/cramph/compiler.py:318 (StatechartCompiler._create_edge_for_condition)`, `cramph/src/cramph/statechart_changes.py:582 (PendingConditionChange.named_nodes)`
- Test references: `test/cramph_test/test_statechart/test_nodes_ticked_by_other_frameworks.py:261 (test_a_condition_reading_a_node_another_framework_ticks_reads_its_stand_in)`, `test/cramph_test/test_statechart/test_statechart.py:3565 (TestLifeCyclePredicates.test_a_predicate_makes_its_node_a_dependency_of_the_condition)`, `test/cramph_test/test_statechart/test_statechart.py:3894 (TestEagerStateVariables.test_nested_self_referential_success_condition_before_compile)`, `test/cramph_test/test_statechart/test_statechart.py:3920 (TestEagerStateVariables.test_nested_success_condition_survives_json_round_trip)`

#### `TransitionCondition.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/node.py:L333-L340`](../../../../../cramph/src/cramph/node.py#L333-L340) (8 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Renders the condition, naming each variable by its
`DerivedConditionVariable.display_name` so the result is readable.

**Returns:** `str` — The rendered condition.

**Implementation Details:**
- Key calls: `self._render`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TransitionCondition.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/node.py:L342-L343`](../../../../../cramph/src/cramph/node.py#L342-L343) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Delegates directly to `str(self)`, returning the human-readable boolean expression with variables formatted by their `display_name` (node `unique_name` plus predicate attribute).

**Returns:** `str`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TransitionCondition._render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L345-L362`](../../../../../cramph/src/cramph/node.py#L345-L362) (18 LOC)

```python
def _render(self, *, name_variable: Callable[[DerivedConditionVariable], str]) -> str
```

**Explanation:** Renders the condition with `and`, `or`, `not`, `True` and `False`.

**Parameters:**
- `name_variable`: `Callable[[DerivedConditionVariable], str]` — Gives the name each variable is written as.

**Returns:** `str` — The rendered condition.

**Implementation Details:**
- Key calls: `rendered_condition.replace`, `name_variable`, `sm.boolean_expression_to_str`, `str`, `self.expression.is_constant_true`, `self.expression.free_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:340 (TransitionCondition.__str__)`, `cramph/src/cramph/node.py:371 (TransitionCondition.to_json)`

#### `TransitionCondition.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L364-L375`](../../../../../cramph/src/cramph/node.py#L364-L375) (12 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Names the owner and every variable by the id of their node, which, unlike the
index of a node, exists before the node joins a statechart.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._render`, `str`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 3)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Intra-package callers: `cramph/src/cramph/statechart_changes.py:445 (ConditionChange.to_json)`
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:73 (test_trinary_transition)`, `test/cramph_test/test_statechart/test_json_parsing.py:102 (test_ending_condition_round_trip)`, `test/cramph_test/test_statechart/test_json_parsing.py:686 (test_state_of_an_executed_json_parsed_statechart_survives_json_round_trip)`

#### `TransitionCondition._parse_ast_expression`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L378-L412`](../../../../../cramph/src/cramph/node.py#L378-L412) (35 LOC)

```python
@staticmethod
def _parse_ast_expression(*, node: ast.expr, resolve_variable: Callable[[str], DerivedConditionVariable]) -> Scalar
```

**Explanation:** Recursively translates a Python `ast.expr` parsed from a serialized condition string into a symbolic `Scalar` expression. Handles `and`/`or`/`not` boolean operators via `_parse_ast_and`/`_parse_ast_or`/`_parse_ast_not`, quoted variable reference strings via `resolve_variable`, and `True`/`False` constants, raising `UnsupportedConditionSyntaxError` on any disallowed AST construct.

**Contract (Docstring):** Translates a parsed condition into a symbolic expression.

**Parameters:**
- `node`: `ast.expr` — The syntax tree node to translate.
- `resolve_variable`: `Callable[[str], DerivedConditionVariable]` — Gives the variable a quoted name stands for.

**Returns:** `Scalar` — The symbolic expression.

**Implementation Details:**
- Key calls: `TransitionCondition._parse_ast_and`, `TransitionCondition._parse_ast_or`, `TransitionCondition._parse_ast_not`, `resolve_variable`, `Scalar.const_true`, `Scalar.const_false`, `UnsupportedConditionSyntaxError`, `ast.unparse`
- Raises: `UnsupportedConditionSyntaxError` (If `node` is neither a quoted name, `True`, `False`, nor an `and`, `or` or `not`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:427 (TransitionCondition._parse_ast_and)`, `cramph/src/cramph/node.py:447 (TransitionCondition._parse_ast_or)`, `cramph/src/cramph/node.py:468 (TransitionCondition._parse_ast_not)`, `cramph/src/cramph/node.py:488 (TransitionCondition._from_json)`

#### `TransitionCondition._parse_ast_and`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L415-L432`](../../../../../cramph/src/cramph/node.py#L415-L432) (18 LOC)

```python
@staticmethod
def _parse_ast_and(*, node: ast.BoolOp, resolve_variable: Callable[[str], DerivedConditionVariable]) -> Scalar
```

**Explanation:** Translates a parsed conjunction into a symbolic expression.

**Parameters:**
- `node`: `ast.BoolOp` — The syntax tree node to translate.
- `resolve_variable`: `Callable[[str], DerivedConditionVariable]` — Gives the variable a quoted name stands for.

**Returns:** `Scalar` — The symbolic expression.

**Implementation Details:**
- Key calls: `sm.logic_and`, `TransitionCondition._parse_ast_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:392 (TransitionCondition._parse_ast_expression)`

#### `TransitionCondition._parse_ast_or`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L435-L452`](../../../../../cramph/src/cramph/node.py#L435-L452) (18 LOC)

```python
@staticmethod
def _parse_ast_or(*, node: ast.BoolOp, resolve_variable: Callable[[str], DerivedConditionVariable]) -> Scalar
```

**Explanation:** Translates a parsed disjunction into a symbolic expression.

**Parameters:**
- `node`: `ast.BoolOp` — The syntax tree node to translate.
- `resolve_variable`: `Callable[[str], DerivedConditionVariable]` — Gives the variable a quoted name stands for.

**Returns:** `Scalar` — The symbolic expression.

**Implementation Details:**
- Key calls: `sm.logic_or`, `TransitionCondition._parse_ast_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:396 (TransitionCondition._parse_ast_expression)`

#### `TransitionCondition._parse_ast_not`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L455-L471`](../../../../../cramph/src/cramph/node.py#L455-L471) (17 LOC)

```python
@staticmethod
def _parse_ast_not(*, node: ast.UnaryOp, resolve_variable: Callable[[str], DerivedConditionVariable]) -> Scalar
```

**Explanation:** Translates a parsed negation into a symbolic expression.

**Parameters:**
- `node`: `ast.UnaryOp` — The syntax tree node to translate, whose operator is `not`.
- `resolve_variable`: `Callable[[str], DerivedConditionVariable]` — Gives the variable a quoted name stands for.

**Returns:** `Scalar` — The symbolic expression.

**Implementation Details:**
- Key calls: `sm.logic_not`, `TransitionCondition._parse_ast_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:400 (TransitionCondition._parse_ast_expression)`

#### `TransitionCondition._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L474-L495`](../../../../../cramph/src/cramph/node.py#L474-L495) (22 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Resolves the nodes the condition names through the
`DeserializedNodeTracker` in `kwargs`.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs`: `Any` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `cls._parse_ast_expression`, `ConditionVariableReference.parse(written_reference=variable_name).resolve`, `ConditionVariableReference.parse`, `nodes.get`, `ast.parse`, `DeserializedNodeTracker.from_kwargs`
- Raises: `UnknownConditionVariableError` (If the condition names a variable its node does not offer.); `UnsupportedConditionSyntaxError` (If the condition contains syntax that has no meaning as a condition.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `NodeStateVariable`

**Source:** [`cramph/src/cramph/node.py:L499-L532`](../../../../../cramph/src/cramph/node.py#L499-L532) | **Bases:** `FloatVariable`, `ABC` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False, init=False)` | **Class references:** 7 prod, 0 test

A symbol standing for part of the state of one node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart_node` | `StatechartNode` | `field(kw_only=True)` | The node this variable refers to. |

#### `NodeStateVariable.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L509-L511`](../../../../../cramph/src/cramph/node.py#L509-L511) (3 LOC)

```python
def __init__(self, name: str, statechart_node: StatechartNode) -> None
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `name`: `str` — The name of the variable.
- `statechart_node`: `StatechartNode`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.statechart_node`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.FloatVariable.__init__`, `krrood.symbolic_math.symbolic_math.Scalar.__init__`
- Overridden by: `cramph.node.LifeCyclePredicateVariable.__init__`, `cramph.node.ObservationPredicateVariable.__init__`
- Intra-package callers: `cramph/src/cramph/node.py:726 (LifeCyclePredicateVariable.__init__)`, `cramph/src/cramph/node.py:776 (ObservationPredicateVariable.__init__)`

#### `NodeStateVariable._value_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L513-L518`](../../../../../cramph/src/cramph/node.py#L513-L518) (6 LOC)

```python
def _value_to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to nested `to_json` calls.

**Returns:** `dict[str, Any]` — The JSON entries describing the value itself.

**Implementation Details:**
- Key calls: `NodeStateVariableNotSerializableError`
- Raises: `NodeStateVariableNotSerializableError` (Always, since JSON cannot refer to the node this variable belongs to.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SerializableSymbolicMathType._value_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.FloatVariable._value_to_json`, `krrood.symbolic_math.symbolic_math.SerializableSymbolicMathType._value_to_json`

#### `NodeStateVariable.display_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L521-L526`](../../../../../cramph/src/cramph/node.py#L521-L526) (6 LOC)

```python
@property
def display_name(self) -> str
```

**Explanation:** Read-only property returning `self.statechart_node.unique_name`.

**Returns:** `str` — How this variable is written in a rendered condition, using the node's `StatechartNode.unique_name` so it reproduces across processes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.node.LastObservationVariable.display_name`, `cramph.node.DerivedConditionVariable.display_name`
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:340 (TransitionCondition.__str__)`

#### `NodeStateVariable.resolve`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L529-L532`](../../../../../cramph/src/cramph/node.py#L529-L532) (4 LOC)

```python
@abstractmethod
def resolve(self) -> float
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `float` — The part of its node's state this variable currently stands for.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.node.ConditionVariable.resolve`, `cramph.node.ObservationVariable.resolve`, `cramph.node.LifeCycleVariable.resolve`, `cramph.node.LastObservationVariable.resolve`, `cramph.node.LifeCyclePredicateVariable.resolve`, `cramph.node.ObservationPredicateVariable.resolve`
- Intra-package callers: `cramph/src/cramph/node.py:792 (ObservationPredicateVariable.resolve)`

### Class `ConditionVariable`

**Source:** [`cramph/src/cramph/node.py:L536-L550`](../../../../../cramph/src/cramph/node.py#L536-L550) | **Bases:** `NodeStateVariable`, `ABC` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False, init=False)` | **Class references:** 4 prod, 0 test

A node state variable a transition condition may read.

Every one of them stands for a two-valued answer, which is what keeps a condition
built from them two-valued.

#### `ConditionVariable.resolve`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L545-L550`](../../../../../cramph/src/cramph/node.py#L545-L550) (6 LOC)

```python
@abstractmethod
def resolve(self) -> ObservationStateValue
```

**Explanation:** Narrows `NodeStateVariable.resolve` to a two-valued answer.

**Returns:** `ObservationStateValue` — True or false, whichever this variable currently stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.NodeStateVariable.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.NodeStateVariable.resolve`
- Overridden by: `cramph.node.LifeCyclePredicateVariable.resolve`, `cramph.node.ObservationPredicateVariable.resolve`

### Class `ObservationVariable`

**Source:** [`cramph/src/cramph/node.py:L554-L563`](../../../../../cramph/src/cramph/node.py#L554-L563) | **Bases:** `NodeStateVariable` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False, init=False)` | **Class references:** 5 prod, 0 test

A symbol representing the observation state of a node.

> **Warning:** Legal in observation expressions, but not in transition conditions,
    because it may be unknown. Use an `ObservationPredicateVariable` there.

#### `ObservationVariable.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L562-L563`](../../../../../cramph/src/cramph/node.py#L562-L563) (2 LOC)

```python
def resolve(self) -> ObservationStateValue
```

**Explanation:** Implementation defined in source.

**Returns:** `ObservationStateValue` — The part of its node's state this variable currently stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.NodeStateVariable.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.NodeStateVariable.resolve`

### Class `LifeCycleVariable`

**Source:** [`cramph/src/cramph/node.py:L567-L576`](../../../../../cramph/src/cramph/node.py#L567-L576) | **Bases:** `NodeStateVariable` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False, init=False)` | **Class references:** 5 prod, 0 test

A symbol representing the life cycle state of a node.

> **Warning:** Legal in observation expressions, but not in transition conditions.
    Use a `LifeCyclePredicateVariable` there, so the condition stays renderable.

#### `LifeCycleVariable.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L575-L576`](../../../../../cramph/src/cramph/node.py#L575-L576) (2 LOC)

```python
def resolve(self) -> LifeCycleValue
```

**Explanation:** Implementation defined in source.

**Returns:** `LifeCycleValue` — The part of its node's state this variable currently stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.NodeStateVariable.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.NodeStateVariable.resolve`

### Class `LastObservationVariable`

**Source:** [`cramph/src/cramph/node.py:L580-L602`](../../../../../cramph/src/cramph/node.py#L580-L602) | **Bases:** `NodeStateVariable` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False, init=False)` | **Class references:** 6 prod, 0 test

A symbol representing the observation a node took most recently, which it keeps once
it has ended, whatever its outcome.

> **Warning:** Legal in observation expressions, but not in transition conditions,
    because it may be unknown. Use an `ObservationPredicateVariable` there.

#### `LastObservationVariable.attribute_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L590-L595`](../../../../../cramph/src/cramph/node.py#L590-L595) (6 LOC)

```python
@classproperty
def attribute_name(cls) -> str
```

**Explanation:** Class-level property returning `'last_observation'`.

**Returns:** `str` — The name this variable is reached under on a node, also used to render it inside a condition.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:599 (LastObservationVariable.display_name)`, `cramph/src/cramph/node.py:1096 (StatechartNode._create_state_variables)`

#### `LastObservationVariable.display_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L598-L599`](../../../../../cramph/src/cramph/node.py#L598-L599) (2 LOC)

```python
@property
def display_name(self) -> str
```

**Explanation:** Read-only property returning `f'{self.statechart_node.unique_name}.{self.attribute_name}'`.

**Returns:** `str` — How this variable is written in a rendered condition, using the node's `StatechartNode.unique_name` so it reproduces across processes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.node.NodeStateVariable.display_name`
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:340 (TransitionCondition.__str__)`

#### `LastObservationVariable.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L601-L602`](../../../../../cramph/src/cramph/node.py#L601-L602) (2 LOC)

```python
def resolve(self) -> ObservationStateValue
```

**Explanation:** Implementation defined in source.

**Returns:** `ObservationStateValue` — The part of its node's state this variable currently stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.NodeStateVariable.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.NodeStateVariable.resolve`

### Class `DerivedConditionVariable`

**Source:** [`cramph/src/cramph/node.py:L606-L706`](../../../../../cramph/src/cramph/node.py#L606-L706) | **Bases:** `ConditionVariable`, `ABC` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False, init=False)` | **Class references:** 19 prod, 6 test

A condition variable standing for an expression over its node's state variables,
which replaces it before anything is compiled.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `predicate` | `LifeCyclePredicate \| ObservationPredicate` | `field(kw_only=True)` | The test this variable holds the value of. |

#### `DerivedConditionVariable.display_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L618-L619`](../../../../../cramph/src/cramph/node.py#L618-L619) (2 LOC)

```python
@property
def display_name(self) -> str
```

**Explanation:** Read-only property returning `f'{self.statechart_node.unique_name}.{self.predicate.attribute_name}'`.

**Returns:** `str` — How this variable is written in a rendered condition, using the node's `StatechartNode.unique_name` so it reproduces across processes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.node.NodeStateVariable.display_name`
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:340 (TransitionCondition.__str__)`

#### `DerivedConditionVariable.reference`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L622-L629`](../../../../../cramph/src/cramph/node.py#L622-L629) (8 LOC)

```python
@property
def reference(self) -> ConditionVariableReference
```

**Explanation:** Read-only property returning `ConditionVariableReference(node_id=self.statechart_node._node_id, attribute_name=self.predicate.attribute_name)`.

**Returns:** `ConditionVariableReference` — How a serialized condition names this variable.

**Implementation Details:**
- Key calls: `ConditionVariableReference`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:372 (TransitionCondition.to_json)`

#### `DerivedConditionVariable.expression`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L632-L636`](../../../../../cramph/src/cramph/node.py#L632-L636) (5 LOC)

```python
@abstractmethod
def expression(self) -> Scalar
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Scalar` — The expression over this variable's node's state variables that this variable stands for.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overridden by: `cramph.node.LifeCyclePredicateVariable.expression`, `cramph.node.ObservationPredicateVariable.expression`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiled_tick.py:325 (CompiledTick._create_pass)`, `cramph/src/cramph/compiled_tick.py:368 (CompiledTick._create_observation)`, `cramph/src/cramph/compiled_tick.py:371 (CompiledTick._create_observation)`, `cramph/src/cramph/composites.py:909 (StoppedWhenTrue._monitored_node_observing_true_or_succeeded)`, `cramph/src/cramph/node.py:676 (DerivedConditionVariable.substitute_in)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:3761 (TestObservationPredicates.test_a_predicate_is_true_only_for_the_value_it_asks_about)`

#### `DerivedConditionVariable.truth_value_at_tick`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L639-L646`](../../../../../cramph/src/cramph/node.py#L639-L646) (8 LOC)

```python
@abstractmethod
def truth_value_at_tick(self, *, history: StateHistory, tick: int) -> ObservationStateValue
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `history`: `StateHistory` — The history of the statechart this variable's node runs in.
- `tick`: `int` — A tick the history covers.

**Returns:** `ObservationStateValue` — The value this variable held in the state recorded at `tick`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.node.LifeCyclePredicateVariable.truth_value_at_tick`, `cramph.node.ObservationPredicateVariable.truth_value_at_tick`
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:320 (TransitionCondition.was_true_at_tick)`

#### `DerivedConditionVariable.for_node`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L649-L653`](../../../../../cramph/src/cramph/node.py#L649-L653) (5 LOC)

```python
@abstractmethod
def for_node(self, *, node: StatechartNode) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `node`: `StatechartNode` — The node to apply this variable's test to.

**Returns:** `Self` — The variable holding the same test on `node`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.node.LifeCyclePredicateVariable.for_node`, `cramph.node.ObservationPredicateVariable.for_node`
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:702 (DerivedConditionVariable.reading_counterparts)`

#### `DerivedConditionVariable.substitute_in`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L656-L677`](../../../../../cramph/src/cramph/node.py#L656-L677) (22 LOC)

```python
@classmethod
def substitute_in(cls, *, expression: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Replaces every variable of this kind in `expression` by the expression it stands
for, which is what the compiled statechart evaluates.

**Parameters:**
- `expression`: `GenericSymbolicType` — The expression to replace them in.

**Returns:** `GenericSymbolicType` — `expression` with every such variable replaced.

**Implementation Details:**
- Key calls: `expression.substitute`, `variable.expression`, `isinstance`, `Scalar`, `expression.free_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:363 (CompiledTick._create_observation)`, `cramph/src/cramph/compiled_tick.py:467 (CompiledTick._read_this_pass_observations)`
- Test references: `test/cramph_test/test_statechart/test_monitor_templates.py:87 (observation_for)`

#### `DerivedConditionVariable.reading_counterparts`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L680-L706`](../../../../../cramph/src/cramph/node.py#L680-L706) (27 LOC)

```python
@classmethod
def reading_counterparts(cls, *, condition: Scalar, counterpart_of: Callable[[StatechartNode], StatechartNode | None]) -> Scalar
```

**Explanation:** Rewrites a transition condition `Scalar` so every `DerivedConditionVariable` targeting a node `n` is substituted with the same predicate on `counterpart_of(n)` (via `variable.for_node`), or frozen to its current scalar truth value `Scalar(float(variable.resolve()))` if `counterpart_of(n)` returns `None`. Used when cloning, transplanting, or rebuilding statechart subtrees in `cramph` and `coraplex`.

**Parameters:**
- `condition`: `Scalar` — A transition condition.
- `counterpart_of`: `Callable[[StatechartNode], StatechartNode | None]` — The node standing in for a node `condition` reads, or None if no node does.

**Returns:** `Scalar` — `condition` reading the counterpart of every node it reads, and the current value of every test on a node without one.

**Implementation Details:**
- Key calls: `Scalar(condition).substitute`, `Scalar`, `counterpart_of`, `replacements.append`, `float`, `variable.resolve`, `variable.for_node`, `condition.free_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:316 (SubtreeRebuild.carry_over_conditions)`
- Intra-package callers: `cramph/src/cramph/statechart.py:388 (Statechart._copy_structure_into)`, `cramph/src/cramph/statechart_changes.py:140 (StructureCounterparts.substitute_counterparts)`
- Test references: `test/cramph_test/test_statechart/test_node_rebuild.py:238 (test_a_condition_reads_the_counterpart_of_a_node_it_reads)`, `test/cramph_test/test_statechart/test_node_rebuild.py:256 (test_a_condition_reads_a_node_without_counterpart_as_it_is_now)`, `test/cramph_test/test_statechart/test_node_rebuild.py:259 (test_a_condition_reads_a_node_without_counterpart_as_it_is_now)`

### Class `LifeCyclePredicateVariable`

**Source:** [`cramph/src/cramph/node.py:L710-L752`](../../../../../cramph/src/cramph/node.py#L710-L752) | **Bases:** `DerivedConditionVariable` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False, init=False)` | **Class references:** 10 prod, 0 test

A symbol representing a binary test on the life cycle state of a node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `predicate` | `LifeCyclePredicate` | `field(kw_only=True)` | The test this variable holds the value of. |

#### `LifeCyclePredicateVariable.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L720-L727`](../../../../../cramph/src/cramph/node.py#L720-L727) (8 LOC)

```python
def __init__(self, name: str, statechart_node: StatechartNode, predicate: LifeCyclePredicate) -> None
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `name`: `str` — The name of the variable.
- `statechart_node`: `StatechartNode`
- `predicate`: `LifeCyclePredicate`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.predicate`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.NodeStateVariable.__init__, krrood.symbolic_math.symbolic_math.FloatVariable.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.NodeStateVariable.__init__`, `krrood.symbolic_math.symbolic_math.FloatVariable.__init__`, `krrood.symbolic_math.symbolic_math.Scalar.__init__`

#### `LifeCyclePredicateVariable.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L729-L732`](../../../../../cramph/src/cramph/node.py#L729-L732) (4 LOC)

```python
def resolve(self) -> ObservationStateValue
```

**Explanation (Inherited from `cramph.node.ConditionVariable.resolve`):** Narrows `NodeStateVariable.resolve` to a two-valued answer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue` — True or false, whichever this variable currently stands for.

**Implementation Details:**
- Key calls: `self.predicate.truth_value`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.NodeStateVariable.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.ConditionVariable.resolve`, `cramph.node.NodeStateVariable.resolve`

#### `LifeCyclePredicateVariable.for_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L734-L735`](../../../../../cramph/src/cramph/node.py#L734-L735) (2 LOC)

```python
def for_node(self, *, node: StatechartNode) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to apply this variable's test to.

**Returns:** `Self` — The variable holding the same test on `node`.

**Implementation Details:**
- Key calls: `node._life_cycle_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.node.DerivedConditionVariable.for_node`
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:702 (DerivedConditionVariable.reading_counterparts)`

#### `LifeCyclePredicateVariable.truth_value_at_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L737-L744`](../../../../../cramph/src/cramph/node.py#L737-L744) (8 LOC)

```python
def truth_value_at_tick(self, *, history: StateHistory, tick: int) -> ObservationStateValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `history`: `StateHistory` — The history of the statechart this variable's node runs in.
- `tick`: `int` — A tick the history covers.

**Returns:** `ObservationStateValue` — The value this variable held in the state recorded at `tick`.

**Implementation Details:**
- Key calls: `self.predicate.truth_value`, `history.snapshot_at_tick(tick=tick).life_cycle_state_of`, `history.snapshot_at_tick`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.node.DerivedConditionVariable.truth_value_at_tick`
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:320 (TransitionCondition.was_true_at_tick)`

#### `LifeCyclePredicateVariable.expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L746-L752`](../../../../../cramph/src/cramph/node.py#L746-L752) (7 LOC)

```python
def expression(self) -> Scalar
```

**Explanation:** Implementation defined in source.

**Returns:** `Scalar` — The truth table of this predicate over the life cycle state of its node.

**Implementation Details:**
- Key calls: `self.statechart_node.life_cycle_predicate_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overrides: `cramph.node.DerivedConditionVariable.expression`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiled_tick.py:325 (CompiledTick._create_pass)`, `cramph/src/cramph/compiled_tick.py:368 (CompiledTick._create_observation)`, `cramph/src/cramph/compiled_tick.py:371 (CompiledTick._create_observation)`, `cramph/src/cramph/composites.py:909 (StoppedWhenTrue._monitored_node_observing_true_or_succeeded)`, `cramph/src/cramph/node.py:676 (DerivedConditionVariable.substitute_in)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:3761 (TestObservationPredicates.test_a_predicate_is_true_only_for_the_value_it_asks_about)`

### Class `ObservationPredicateVariable`

**Source:** [`cramph/src/cramph/node.py:L756-L816`](../../../../../cramph/src/cramph/node.py#L756-L816) | **Bases:** `DerivedConditionVariable` | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False, init=False)` | **Class references:** 6 prod, 0 test

A symbol representing a binary test whether one of a node's observations is a
particular value.

It reads the same observation as `ObservationVariable` or
`LastObservationVariable`, but answers false where they would be unknown.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `predicate` | `ObservationPredicate` | `field(kw_only=True)` | The test this variable holds the value of. |

#### `ObservationPredicateVariable.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L770-L777`](../../../../../cramph/src/cramph/node.py#L770-L777) (8 LOC)

```python
def __init__(self, name: str, statechart_node: StatechartNode, predicate: ObservationPredicate) -> None
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `name`: `str` — The name of the variable.
- `statechart_node`: `StatechartNode`
- `predicate`: `ObservationPredicate`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.predicate`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.NodeStateVariable.__init__, krrood.symbolic_math.symbolic_math.FloatVariable.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.NodeStateVariable.__init__`, `krrood.symbolic_math.symbolic_math.FloatVariable.__init__`, `krrood.symbolic_math.symbolic_math.Scalar.__init__`

#### `ObservationPredicateVariable.observation`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L780-L788`](../../../../../cramph/src/cramph/node.py#L780-L788) (9 LOC)

```python
@property
def observation(self) -> NodeStateVariable
```

**Explanation:** Implementation defined in source.

**Returns:** `NodeStateVariable` — The variable holding the observation this test reads.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 20, tests: 11)
- Intra-package callers: `cramph/src/cramph/node.py:792 (ObservationPredicateVariable.resolve)`, `cramph/src/cramph/node.py:816 (ObservationPredicateVariable.expression)`
- Test references: `test/cramph_test/test_statechart/node_rebuild.py:72 (NodeSucceedingOnObservingAnExpression.build_artifacts)`, `test/cramph_test/test_statechart/test_function_call.py:114 (SwitchSetByTheTest.on_tick)`, `test/cramph_test/test_statechart/test_function_call.py:262 (test_the_outcome_of_a_superseded_call_is_discarded)`, `test/cramph_test/test_statechart/test_function_call.py:267 (test_the_outcome_of_a_superseded_call_is_discarded)`, `test/cramph_test/test_statechart/test_monitor_templates.py:88 (observation_for)` (+6 more)

#### `ObservationPredicateVariable.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L790-L793`](../../../../../cramph/src/cramph/node.py#L790-L793) (4 LOC)

```python
def resolve(self) -> ObservationStateValue
```

**Explanation (Inherited from `cramph.node.ConditionVariable.resolve`):** Narrows `NodeStateVariable.resolve` to a two-valued answer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue` — True or false, whichever this variable currently stands for.

**Implementation Details:**
- Key calls: `self.predicate.truth_value`, `ObservationStateValue`, `self.observation.resolve`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.NodeStateVariable.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.ConditionVariable.resolve`, `cramph.node.NodeStateVariable.resolve`

#### `ObservationPredicateVariable.for_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L795-L796`](../../../../../cramph/src/cramph/node.py#L795-L796) (2 LOC)

```python
def for_node(self, *, node: StatechartNode) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to apply this variable's test to.

**Returns:** `Self` — The variable holding the same test on `node`.

**Implementation Details:**
- Key calls: `node._observation_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.node.DerivedConditionVariable.for_node`
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:702 (DerivedConditionVariable.reading_counterparts)`

#### `ObservationPredicateVariable.truth_value_at_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L798-L810`](../../../../../cramph/src/cramph/node.py#L798-L810) (13 LOC)

```python
def truth_value_at_tick(self, *, history: StateHistory, tick: int) -> ObservationStateValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `history`: `StateHistory` — The history of the statechart this variable's node runs in.
- `tick`: `int` — A tick the history covers.

**Returns:** `ObservationStateValue` — The value this variable held in the state recorded at `tick`.

**Implementation Details:**
- Key calls: `self.predicate.truth_value`, `history.snapshot_at_tick(tick=tick).observation_state_of`, `history.snapshot_at_tick`, `history.last_known_observation_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.node.DerivedConditionVariable.truth_value_at_tick`
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:320 (TransitionCondition.was_true_at_tick)`

#### `ObservationPredicateVariable.expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L812-L816`](../../../../../cramph/src/cramph/node.py#L812-L816) (5 LOC)

```python
def expression(self) -> Scalar
```

**Explanation:** Implementation defined in source.

**Returns:** `Scalar` — The test of this predicate on the observation it reads.

**Implementation Details:**
- Key calls: `self.predicate.expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overrides: `cramph.node.DerivedConditionVariable.expression`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiled_tick.py:325 (CompiledTick._create_pass)`, `cramph/src/cramph/compiled_tick.py:368 (CompiledTick._create_observation)`, `cramph/src/cramph/compiled_tick.py:371 (CompiledTick._create_observation)`, `cramph/src/cramph/composites.py:909 (StoppedWhenTrue._monitored_node_observing_true_or_succeeded)`, `cramph/src/cramph/node.py:676 (DerivedConditionVariable.substitute_in)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:3761 (TestObservationPredicates.test_a_predicate_is_true_only_for_the_value_it_asks_about)`

### Class `ConditionVariableReference`

**Source:** [`cramph/src/cramph/node.py:L820-L870`](../../../../../cramph/src/cramph/node.py#L820-L870) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 0 test

How a serialized condition names a variable: by the id of its node in the JSON
document and by the attribute the variable is reached under on that node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_id` | `str` | *(required)* | The id the node of the variable was serialized with. |
| `attribute_name` | `str` | *(required)* | The name of the variable on its node, see `cramph.data_types.LifeCyclePredicate.attribute_name`. |

#### `ConditionVariableReference.separator`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L838-L843`](../../../../../cramph/src/cramph/node.py#L838-L843) (6 LOC)

```python
@classproperty
def separator(cls) -> str
```

**Explanation:** Class-level property returning `'.'`.

**Returns:** `str` — What separates the node id from the attribute name in the written reference.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:852 (ConditionVariableReference.parse)`, `cramph/src/cramph/node.py:854 (ConditionVariableReference.parse)`, `cramph/src/cramph/node.py:870 (ConditionVariableReference.__str__)`

#### `ConditionVariableReference.parse`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L846-L855`](../../../../../cramph/src/cramph/node.py#L846-L855) (10 LOC)

```python
@classmethod
def parse(cls, *, written_reference: str) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `written_reference`: `str` — A reference as `__str__` writes it.

**Returns:** `Self` — The reference.

**Implementation Details:**
- Key calls: `cls`, `written_reference.split`, `UnknownConditionVariableError`
- Raises: `UnknownConditionVariableError` (If the name is not a reference at all.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:490 (TransitionCondition._from_json)`

#### `ConditionVariableReference.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L857-L867`](../../../../../cramph/src/cramph/node.py#L857-L867) (11 LOC)

```python
def resolve(self, *, nodes: DeserializedNodeTracker) -> DerivedConditionVariable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `nodes`: `DeserializedNodeTracker` — The nodes of the JSON document.

**Returns:** `DerivedConditionVariable` — The variable this reference names.

**Implementation Details:**
- Key calls: `UnknownConditionVariableError`, `str`, `nodes.get`
- Raises: `UnknownConditionVariableError` (If the node offers no variable of that name.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:490 (TransitionCondition._from_json)`

#### `ConditionVariableReference.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/node.py:L869-L870`](../../../../../cramph/src/cramph/node.py#L869-L870) (2 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats the serialized variable reference as `"<node_id>.<attribute_name>"` using `self.separator`, matching the format parsed back by `ConditionVariableReference.parse` during JSON deserialization.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `NodeArtifacts`

**Source:** [`cramph/src/cramph/node.py:L874-L887`](../../../../../cramph/src/cramph/node.py#L874-L887) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 28 test

Represents the artifacts produced by the `build_artifacts` method of a node.
It makes explicit what artifacts are produced by a node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `observation` | `Scalar \| None` | `field(default=None)` | A symbolic expression that describes the observation state of this node. Instead of setting this attribute directly, you may also implement the `on_tick` method of a node. The advantage of using observation is that you can reuse expressions the node builds anyway. > **Warning:** the result of `on_tick` takes precedence over the observation expression. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LifeCycleTransitions`

**Source:** [`cramph/src/cramph/node.py:L891-L926`](../../../../../cramph/src/cramph/node.py#L891-L926) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The next life cycle state of one node, as an expression per state it can be in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `not_started` | `sm.Scalar` | *(required)* | Where the node goes while it has not started. |
| `running` | `sm.Scalar` | *(required)* | Where the node goes while it is running. |
| `paused` | `sm.Scalar` | *(required)* | Where the node goes while it is paused. |
| `terminal` | `sm.Scalar` | *(required)* | Where the node goes while it has ended. Shared by every terminal state, because a outcome is only left by a reset. |

#### `LifeCycleTransitions.as_cases`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L914-L926`](../../../../../cramph/src/cramph/node.py#L914-L926) (13 LOC)

```python
def as_cases(self) -> list[tuple[LifeCycleValue, sm.Scalar]]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[tuple[LifeCycleValue, sm.Scalar]]` — (current state, next state) pairs covering every life cycle state.

**Implementation Details:**
- Key calls: `sorted`, `LifeCycleValue.terminal_states`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:447 (CompiledTick._create_next_life_cycle)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:2407 (TestLifeCycleForcedByParent.test_a_child_reaches_its_transitions_without_its_own_ones)`, `test/cramph_test/test_statechart/test_statechart.py:2425 (TestLifeCycleForcedByParent.test_a_top_level_node_reaches_its_transitions_without_its_own_ones)`

### Class `StatechartNode`

**Source:** [`cramph/src/cramph/node.py:L930-L2428`](../../../../../cramph/src/cramph/node.py#L930-L2428) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 50 prod, 50 test

A node of a statechart.

Every node class says how it succeeds by inheriting `EndedByOwner` or
`SucceedsOnObservingTrue`, and may inherit `FailsOnObservingFalse`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `None` | A name for the node within a statechart. The name is not unique, use `unique_name`, if you need a unique identifier. |
| `ticking_framework` | `Framework \| None` | `None` | The framework that ticks this node, None if every framework that reads it builds it. Any other framework reads it as a stand-in, see `ReadingFramework`. |
| `_statechart` | `Statechart` | `field(init=False, default=None)` | Back reference to the statechart that owns this node. |
| `index` | `int \| None` | `field(default=None, init=False)` | The index of this node in the statechart. |
| `_node_id` | `str` | `field(init=False, default=None)` | Process-unique identifier assigned at construction and used to name this node's state variables. Unlike `index` it exists before the node is added to a statechart, so variable names are unique from construction time. A deserialized node gets a new one: the serialized identifier only tells apart the nodes of one JSON document, which is also how a serialized condition names its nodes. |
| `parent_node_index` | `int \| None` | `field(default=None, init=False, metadata=JSONMetadata(serialize=True).as_dict())` | The index of the parent node in the statechart, if None, it is on the top layer of a statechart. |
| `_life_cycle_variable` | `LifeCycleVariable` | `field(init=False, default=None)` | A variable referring to the life cycle state of this node. |
| `_observation_variable` | `ObservationVariable` | `field(init=False, default=None)` | A variable referring to the observation state of this node. |
| `_last_observation_variable` | `LastObservationVariable` | `field(init=False, default=None)` | A variable referring to the observation this node took most recently. |
| `_artifacts` | `NodeArtifacts \| None` | `field(init=False, repr=False, default=None)` | What `build` returned, set by `apply_artifacts`. |
| `_set_up_context` | `StatechartContext \| None` | `field(init=False, repr=False, default=None)` | The context `set_up` last ran in, which it does once per context, on the first `build` in it. |
| `_observation_expression` | `Scalar` | `field(init=False, repr=False)` | The parameter is set after build() using its NodeArtifacts. |
| `_start_condition` | `TransitionCondition` | `field(init=False, default=None)` | Decides when this node transitions from life cycle state NOT_STARTED to RUNNING. |
| `_pause_condition` | `TransitionCondition` | `field(init=False, default=None)` | Decides when this node transitions from RUNNING to PAUSED or back. |
| `_success_condition` | `TransitionCondition` | `field(init=False, default=None)` | Decides when this node ends as SUCCEEDED. |
| `_interrupt_condition` | `TransitionCondition` | `field(init=False, default=None)` | Decides when this node ends as INTERRUPTED. |
| `_reset_condition` | `TransitionCondition` | `field(init=False, default=None)` | Decides when this transitions to NOT_STARTED. |
| `_fail_condition` | `TransitionCondition` | `field(init=False, default=None)` | Decides when this node declares that it cannot continue and transitions to FAILED. |
| `_life_cycle_predicate_variables` | `dict[LifeCyclePredicate, LifeCyclePredicateVariable]` | `field(init=False, default_factory=dict, repr=False)` | The predicate variables handed out so far, so each one is created only once. |
| `_life_cycle_predicate_expression_cache` | `dict[LifeCyclePredicate, Scalar]` | `field(init=False, default_factory=dict, repr=False)` | The expressions handed out by `life_cycle_predicate_expression` so far. |
| `_observation_predicate_variables` | `dict[ObservationPredicate, ObservationPredicateVariable]` | `field(init=False, default_factory=dict, repr=False)` | The observation predicate variables handed out so far, so each one is created only once. |
| `plot_specifications` | `NodePlotSpec` | `plot_specification_field(NodePlotSpec.create_monitor_style)` | Describes how this node is plotted during a Statechart.draw call or in a statechart inspector. |

#### `StatechartNode.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1055-L1077`](../../../../../cramph/src/cramph/node.py#L1055-L1077) (23 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes core identity and transition state on every node: defaults `self.name` to the class name if omitted, generates a process-unique UUID `_node_id`, allocates symbolic state variables via `_create_state_variables()`, and initializes all six `TransitionCondition` objects (`START` defaulting to constant true; `PAUSE`, `SUCCEED`, `INTERRUPT`, `RESET`, and `FAIL` defaulting to constant false). Called via `super().__post_init__()` by subclasses across `cramph`, `giskardpy`, `coraplex`, and `robokudo`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._fail_condition`, `self._interrupt_condition`, `self._node_id`, `self._pause_condition`, `self._reset_condition`, `self._start_condition`, `self._success_condition`, `self.name`
- Key calls: `TransitionCondition.create_false`, `TransitionCondition.create_true`, `self._create_state_variables`, `str`, `uuid.uuid4`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.composite.tool_based.WipingAction.__post_init__`, `cramph.composites.ControlStructureNode.__post_init__`, `cramph.failure_handling.FailureHandlingNode.__post_init__`, `cramph.node.ThreadPayloadMonitor.__post_init__`, `cramph.node.TerminalNode.__post_init__`, `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkFlexActionServerTask.__post_init__`, `giskardpy.motion_statechart.ros2_nodes.topics.PublishOnStart.__post_init__`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:347 (WipingAction.__post_init__)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:396 (GriplinkFlexActionServerTask.__post_init__)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:171 (PublishOnStart.__post_init__)`
- Intra-package callers: `cramph/src/cramph/composites.py:136 (ControlStructureNode.__post_init__)`, `cramph/src/cramph/failure_handling.py:78 (FailureHandlingNode.__post_init__)`, `cramph/src/cramph/node.py:3047 (ThreadPayloadMonitor.__post_init__)`, `cramph/src/cramph/node.py:3112 (TerminalNode.__post_init__)`

#### `StatechartNode._create_state_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1079-L1098`](../../../../../cramph/src/cramph/node.py#L1079-L1098) (20 LOC)

```python
def _create_state_variables(self) -> None
```

**Explanation:** Creates the observation, life cycle and last observation variables for this node,
named from `_node_id` so they are available before the node is added to a
statechart.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._last_observation_variable`, `self._life_cycle_predicate_expression_cache`, `self._life_cycle_variable`, `self._observation_variable`
- Key calls: `LastObservationVariable`, `str`, `PrefixedName`, `LifeCycleVariable`, `ObservationVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1059 (StatechartNode.__post_init__)`, `cramph/src/cramph/node.py:1339 (StatechartNode._take_over_node_id)`

#### `StatechartNode.parent_node`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1101-L1107`](../../../../../cramph/src/cramph/node.py#L1101-L1107) (7 LOC)

```python
@property
def parent_node(self) -> StatechartNode | None
```

**Explanation:** Resolves and returns this node's enclosing parent `StatechartNode` by looking up `self.parent_node_index` in `self._statechart.get_node_by_index`, or returns `None` if the node sits on the top level of the statechart. Heavily accessed across `cramph` and `coraplex` plan transformations.

**Returns:** `StatechartNode | None` — Reference to the parent node of this node.

**Implementation Details:**
- Key calls: `self._statechart.get_node_by_index`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 25, dynamic: 14, tests: 30)
- Cross-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:165 (SequentialInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:172 (SequentialInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:169 (SequentialInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:190 (ParallelInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:192 (ParallelInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:266 (PlanRewriting.rewrite)` (+4 more)
- Intra-package callers: `cramph/src/cramph/compiler.py:299 (StatechartCompiler._validate_condition_scope)`, `cramph/src/cramph/composites.py:194 (ControlStructureNode.closest_above)`, `cramph/src/cramph/exceptions.py:68 (NodeAlreadyBelongsToDifferentNodeError.error_message)`, `cramph/src/cramph/exceptions.py:67 (NodeAlreadyBelongsToDifferentNodeError.error_message)`, `cramph/src/cramph/exceptions.py:503 (ConditionScopeError._scope_name)`, `cramph/src/cramph/node.py:1177 (StatechartNode.path)` (+19 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1637 (test_moving_the_manipulator_hands_what_accompanies_it_to_its_pose)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1183 (step_before)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:629 (held_orientations_of)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:651 (test_stretch_holds_the_orientation_of_its_base_while_it_reaches)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:671 (test_stretch_holds_the_orientation_of_its_base_once_for_nested_tool_motions)` (+25 more)

#### `StatechartNode.artifacts`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1110-L1117`](../../../../../cramph/src/cramph/node.py#L1110-L1117) (8 LOC)

```python
@property
def artifacts(self) -> NodeArtifacts
```

**Explanation:** Returns the `NodeArtifacts` object stored by `apply_artifacts` during compilation, raising `NodeNotBuiltError` if `self._artifacts` is still `None`. Read by `compute_world_access`, downstream motion tasks, and diagnostic tools.

**Returns:** `NodeArtifacts` — What this node built.

**Implementation Details:**
- Key calls: `NodeNotBuiltError`
- Raises: `NodeNotBuiltError` (If this node has not been built yet.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.artifacts`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:163 (MotionStatechartNode.artifacts)`
- Intra-package callers: `cramph/src/cramph/node.py:1792 (StatechartNode.compute_world_access)`

#### `StatechartNode.apply_artifacts`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1119-L1132`](../../../../../cramph/src/cramph/node.py#L1119-L1132) (14 LOC)

```python
def apply_artifacts(self, *, artifacts: NodeArtifacts) -> None
```

**Explanation:** Stores the `NodeArtifacts` produced by `build()` in `self._artifacts` and sets `self._observation_expression` to `artifacts.observation` (or defaults to `self.observation_variable` when `artifacts.observation is None`, so nodes without a symbolic expression retain their previous observation unless `on_tick` overrides it). Overridden by `giskardpy` motion nodes to extract QP tasks and constraints alongside observations.

**Contract (Docstring):** Keeps what `build` returned, reading the observation from it.

A node without an observation expression keeps the observation of its last
tick, unless `on_tick` overwrites it.

**Parameters:**
- `artifacts`: `NodeArtifacts` — What `build` returned.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._artifacts`, `self._observation_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.apply_artifacts`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:168 (MotionStatechartNode.apply_artifacts)`
- Intra-package callers: `cramph/src/cramph/compiler.py:372 (StatechartCompiler._build_and_apply_artifacts)`

#### `StatechartNode.prerequisite_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1135-L1142`](../../../../../cramph/src/cramph/node.py#L1135-L1142) (8 LOC)

```python
@property
def prerequisite_nodes(self) -> list[StatechartNode]
```

**Explanation:** Nodes that must be expanded and built before this one, because this node reads
artifacts they only produce during expansion or build.

**Returns:** `list[StatechartNode]` — The nodes this node depends on, empty unless a subclass declares any.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Overridden by: `cramph.nodes_for_testing.NodeObservingAWrittenVariable.prerequisite_nodes`, `giskardpy.motion_statechart.monitors.progress_monitors.NoMonitoredTaskApproachingItsGoal.prerequisite_nodes`, `giskardpy.motion_statechart.monitors.progress_monitors.StillProgressing.prerequisite_nodes`
- Intra-package callers: `cramph/src/cramph/compiler.py:358 (StatechartCompiler._build_and_apply_artifacts)`, `cramph/src/cramph/statechart.py:550 (Statechart._check_can_join)`

#### `StatechartNode.parent_node[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1145-L1152`](../../../../../cramph/src/cramph/node.py#L1145-L1152) (8 LOC)

```python
@parent_node.setter
def parent_node(self, parent_node: StatechartNode | None) -> None
```

**Explanation:** Updates `self.parent_node_index` to `None` (placing the node on the top layer) or to `parent_node.index` (attaching it under `parent_node`). Used whenever nodes are adopted, reparented, or replaced inside a statechart.

**Parameters:**
- `parent_node`: `StatechartNode | None` — The node this node becomes a child of, or None to put it on the top layer.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.parent_node_index`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 25, dynamic: 14, tests: 30)
- Cross-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:165 (SequentialInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:172 (SequentialInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:169 (SequentialInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:190 (ParallelInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:192 (ParallelInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:266 (PlanRewriting.rewrite)` (+4 more)
- Intra-package callers: `cramph/src/cramph/compiler.py:299 (StatechartCompiler._validate_condition_scope)`, `cramph/src/cramph/composites.py:194 (ControlStructureNode.closest_above)`, `cramph/src/cramph/exceptions.py:68 (NodeAlreadyBelongsToDifferentNodeError.error_message)`, `cramph/src/cramph/exceptions.py:67 (NodeAlreadyBelongsToDifferentNodeError.error_message)`, `cramph/src/cramph/exceptions.py:503 (ConditionScopeError._scope_name)`, `cramph/src/cramph/node.py:1177 (StatechartNode.path)` (+19 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1637 (test_moving_the_manipulator_hands_what_accompanies_it_to_its_pose)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1183 (step_before)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:629 (held_orientations_of)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:651 (test_stretch_holds_the_orientation_of_its_base_while_it_reaches)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:671 (test_stretch_holds_the_orientation_of_its_base_once_for_nested_tool_motions)` (+25 more)

#### `StatechartNode.children`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1157-L1161`](../../../../../cramph/src/cramph/node.py#L1157-L1161) (5 LOC)

```python
@property
def children(self) -> list[StatechartNode]
```

**Explanation:** Read-only property returning `[]`.

**Returns:** `list[StatechartNode]` — The children of this node, in order, empty for a node without any.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 8, tests: 40)
- Overridden by: `cramph.node.CompositeNode.children`
- Intra-package callers: `cramph/src/cramph/node.py:1168 (StatechartNode.descendants)`, `cramph/src/cramph/node.py:1216 (StatechartNode.is_leaf)`, `cramph/src/cramph/node.py:1271 (StatechartNode._siblings_including_self)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:186 (test_a_sequential_action_is_the_sequence_of_its_steps)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:231 (test_an_action_reaching_a_goal_holds_the_goal_it_created)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:306 (test_a_parallel_action_ends_itself_once_all_its_steps_are_at_their_goals)`, `test/coraplex_test/test_plan/test_language.py:63 (test_parallel_construction)`, `test/coraplex_test/test_plan/test_language.py:101 (test_combination_construction)` (+35 more)

#### `StatechartNode.descendants`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1164-L1168`](../../../../../cramph/src/cramph/node.py#L1164-L1168) (5 LOC)

```python
@property
def descendants(self) -> list[StatechartNode]
```

**Explanation:** Recursively traverses `self.children` in pre-order, returning a flat list containing every child followed immediately by its own `descendants`. Frequently used across `coraplex` (failure diagnosis, plan rewriting, underspecified subtree rebuilds) and `cramph` structure operations.

**Returns:** `list[StatechartNode]` — Every node below this one, each child followed by its own subtree.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 2, dynamic: 6, tests: 30)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:276 (NudgeWhileClosing.anchor)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:267 (FailureDiagnoser.failed_runs_below)`, `coraplex/src/coraplex/plans/plan_transformation.py:290 (PlanRewriting._next_node_to_offer)`, `coraplex/src/coraplex/plans/underspecified.py:267 (SubtreeRebuild.unfinished_nodes)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:109 (DetectBeforeGrasp.final_approach)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:126 (DetectBeforeGrasp._moves_the_tool_center_point)` (+4 more)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:218 (StatechartGraphviz._build_hidden_node_count_block)`, `cramph/src/cramph/statechart.py:649 (Statechart._remove_node)`
- Test references: `test/coraplex_test/conftest.py:275 (motion_nodes_of)`, `test/coraplex_test/conftest.py:286 (nodes_of_type)`, `test/coraplex_test/conftest.py:343 (motion_nodes_in_physics_of)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:844 (test_a_place_reattaches_and_retracts_as_its_own_steps)`, `test/coraplex_test/test_container_actions.py:66 (goals_of)` (+25 more)

#### `StatechartNode.path`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1171-L1181`](../../../../../cramph/src/cramph/node.py#L1171-L1181) (11 LOC)

```python
@property
def path(self) -> list[StatechartNode]
```

**Explanation:** Walks upward via `parent_node` links to return the list of all ancestor nodes from the immediate parent up to and including the top-level root (empty for top-level nodes). Used for tree-depth calculation, ancestor checks, and enclosing-action lookup in `coraplex`.

**Returns:** `list[StatechartNode]` — The ancestors of this node, from its parent up to and including the root, empty for a node on the top layer.

**Implementation Details:**
- Key calls: `ancestors.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 6, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:247 (SubtreeRebuild.root_around)`, `coraplex/src/coraplex/plans/underspecified.py:778 (UnderspecifiedChildChooser.statements_grounded_with)`, `coraplex/src/coraplex/robot_plans/actions/base.py:141 (Action.enclosing_action_of)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:445 (ParkArmsBeforeFirstAction.anchor)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:456 (ParkArmsBeforeFirstAction._first_action_of_the_plan_of)`, `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:129 (KeepStretchFromTurningWhileMovingItsTool.is_applicable)` (+2 more)
- Intra-package callers: `cramph/src/cramph/composites.py:221 (ControlStructureNode.step_holding)`, `cramph/src/cramph/node.py:1188 (StatechartNode.is_ancestor_or_descendant_of)`, `cramph/src/cramph/node.py:1199 (StatechartNode.find_upwards)`, `cramph/src/cramph/node.py:1209 (StatechartNode.depth)`, `cramph/src/cramph/plotters/graphviz.py:452 (StatechartGraphviz._is_drawn)`, `cramph/src/cramph/statechart.py:973 (Statechart.get_preceding_nodes_by_type)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:697 (test_the_perception_precedes_the_final_approach_of_a_straight_reach)`, `test/cramph_test/test_statechart/test_node_navigation.py:137 (test_the_path_leads_from_the_parent_up_to_the_root)`, `test/cramph_test/test_statechart/test_node_navigation.py:144 (test_a_top_level_node_has_an_empty_path)`, `test/cramph_test/test_statechart/test_node_navigation.py:151 (test_the_depth_of_a_node_is_the_length_of_its_path)`

#### `StatechartNode.is_ancestor_or_descendant_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1183-L1188`](../../../../../cramph/src/cramph/node.py#L1183-L1188) (6 LOC)

```python
def is_ancestor_or_descendant_of(self, *, other: StatechartNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `StatechartNode` — Another node.

**Returns:** `bool` — Whether this node is `other`, holds it or is held by it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 4)
- Polymorphic/dynamic production references: `cramph/src/cramph/causal_edges.py:198 (ConditionEdges.find_edges)`, `cramph/src/cramph/causal_edges.py:357 (WorldChanges.latest_unrelated_run_ended_before)`
- Test references: `test/cramph_test/test_statechart/test_causal_edges.py:212 (test_a_node_holds_its_children_and_is_held_by_its_parent)`, `test/cramph_test/test_statechart/test_causal_edges.py:213 (test_a_node_holds_its_children_and_is_held_by_its_parent)`, `test/cramph_test/test_statechart/test_causal_edges.py:214 (test_a_node_holds_its_children_and_is_held_by_its_parent)`, `test/cramph_test/test_statechart/test_causal_edges.py:215 (test_a_node_holds_its_children_and_is_held_by_its_parent)`

#### `StatechartNode.find_upwards`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1190-L1201`](../../../../../cramph/src/cramph/node.py#L1190-L1201) (12 LOC)

```python
def find_upwards(self, *, predicate: Callable[[StatechartNode], bool]) -> StatechartNode | None
```

**Explanation:** Scans `[self, *self.path]` from this node upward to the root and returns the first node satisfying `predicate(node)`, or `None` if no ancestor matches. Used by `ControlStructureNode.closest_above`, `step_holding`, and `coraplex` plan-transformation anchors.

**Parameters:**
- `predicate`: `Callable[[StatechartNode], bool]` — Whether a node is the one looked for.

**Returns:** `StatechartNode | None` — This node, or the closest node above it, for which `predicate` holds, or None if it holds for none of them.

**Implementation Details:**
- Key calls: `next`, `predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:440 (ParkArmsBeforeFirstAction.anchor)`, `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:180 (MoveStretchToolCenterPointInAStraightLine.is_applicable)`
- Intra-package callers: `cramph/src/cramph/composites.py:198 (ControlStructureNode.closest_above)`, `cramph/src/cramph/composites.py:214 (ControlStructureNode.step_holding)`, `cramph/src/cramph/composites.py:285 (ControlStructureNode._position_of)`
- Test references: `test/cramph_test/test_statechart/test_node_navigation.py:163 (test_a_node_that_fits_is_found_upwards_from_itself)`, `test/cramph_test/test_statechart/test_node_navigation.py:172 (test_the_closest_fitting_node_above_is_found_upwards)`, `test/cramph_test/test_statechart/test_node_navigation.py:183 (test_no_node_is_found_upwards_if_none_up_to_the_root_fits)`

#### `StatechartNode.depth`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1204-L1209`](../../../../../cramph/src/cramph/node.py#L1204-L1209) (6 LOC)

```python
@property
def depth(self) -> int
```

**Explanation:** Read-only property returning `len(self.path)`.

**Returns:** `int` — The number of edges between this node and the root, 0 for a node on the top layer.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 7)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:501 (HistoryGanttChartPlotter._make_label)`
- Test references: `test/cramph_test/test_statechart/test_node_navigation.py:151 (test_the_depth_of_a_node_is_the_length_of_its_path)`, `test/cramph_test/test_statechart/test_statechart.py:1165 (TestStatechartLogic.test_nested_goals)`, `test/cramph_test/test_statechart/test_statechart.py:1166 (TestStatechartLogic.test_nested_goals)`, `test/cramph_test/test_statechart/test_statechart.py:1167 (TestStatechartLogic.test_nested_goals)`, `test/cramph_test/test_statechart/test_statechart.py:1168 (TestStatechartLogic.test_nested_goals)` (+2 more)

#### `StatechartNode.is_leaf`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L1212-L1216`](../../../../../cramph/src/cramph/node.py#L1212-L1216) (5 LOC)

```python
@property
def is_leaf(self) -> bool
```

**Explanation:** Read-only property returning `not self.children`.

**Returns:** `bool` — Whether this node has no children.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/cramph_test/test_statechart/test_node_navigation.py:192 (test_a_node_that_runs_nothing_is_a_leaf)`, `test/cramph_test/test_statechart/test_node_navigation.py:196 (test_a_composite_is_not_a_leaf)`

#### `StatechartNode.siblings`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L1219-L1223`](../../../../../cramph/src/cramph/node.py#L1219-L1223) (5 LOC)

```python
@property
def siblings(self) -> list[StatechartNode]
```

**Explanation:** Read-only property returning `[node for node in self._siblings_including_self if node is not self]`.

**Returns:** `list[StatechartNode]` — The other nodes on the same layer, in order.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/cramph_test/test_statechart/test_node_navigation.py:205 (test_the_siblings_of_a_child_are_the_other_children_in_order)`, `test/cramph_test/test_statechart/test_node_navigation.py:217 (test_the_siblings_of_a_top_level_node_are_the_other_top_level_nodes)`, `test/cramph_test/test_statechart/test_node_navigation.py:226 (test_the_only_top_level_node_has_no_siblings)`, `test/cramph_test/test_statechart/test_node_navigation.py:243 (test_siblings_of_the_same_name_are_told_apart_by_identity)`, `test/cramph_test/test_statechart/test_node_navigation.py:244 (test_siblings_of_the_same_name_are_told_apart_by_identity)`

#### `StatechartNode.left_siblings`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1226-L1231`](../../../../../cramph/src/cramph/node.py#L1226-L1231) (6 LOC)

```python
@property
def left_siblings(self) -> list[StatechartNode]
```

**Explanation:** Read-only property returning `siblings[:siblings.index(self)]`.

**Returns:** `list[StatechartNode]` — The siblings before this node, in order.

**Implementation Details:**
- Key calls: `siblings.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 3)
- Intra-package callers: `cramph/src/cramph/node.py:1247 (StatechartNode.left_neighbour)`
- Test references: `test/cramph_test/test_statechart/test_node_navigation.py:255 (test_the_siblings_split_into_those_left_and_right_of_this_node)`, `test/cramph_test/test_statechart/test_node_navigation.py:271 (test_the_leftmost_node_has_no_left_neighbour)`, `test/cramph_test/test_statechart/test_node_navigation.py:318 (test_siblings_that_compare_equal_are_told_apart)`

#### `StatechartNode.right_siblings`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1234-L1239`](../../../../../cramph/src/cramph/node.py#L1234-L1239) (6 LOC)

```python
@property
def right_siblings(self) -> list[StatechartNode]
```

**Explanation:** Read-only property returning `siblings[siblings.index(self) + 1:]`.

**Returns:** `list[StatechartNode]` — The siblings after this node, in order.

**Implementation Details:**
- Key calls: `siblings.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `cramph/src/cramph/node.py:1256 (StatechartNode.right_neighbour)`
- Test references: `test/cramph_test/test_statechart/test_node_navigation.py:256 (test_the_siblings_split_into_those_left_and_right_of_this_node)`, `test/cramph_test/test_statechart/test_node_navigation.py:280 (test_the_rightmost_node_has_no_right_neighbour)`, `test/cramph_test/test_statechart/test_node_navigation.py:319 (test_siblings_that_compare_equal_are_told_apart)`

#### `StatechartNode.left_neighbour`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L1242-L1248`](../../../../../cramph/src/cramph/node.py#L1242-L1248) (7 LOC)

```python
@property
def left_neighbour(self) -> StatechartNode | None
```

**Explanation:** Read-only property returning `left_siblings[-1] if left_siblings else None`.

**Returns:** `StatechartNode | None` — The closest sibling before this node, or None if it is the first on its layer.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/cramph_test/test_statechart/test_node_navigation.py:264 (test_the_neighbours_are_the_closest_sibling_on_either_side)`, `test/cramph_test/test_statechart/test_node_navigation.py:272 (test_the_leftmost_node_has_no_left_neighbour)`

#### `StatechartNode.right_neighbour`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L1251-L1257`](../../../../../cramph/src/cramph/node.py#L1251-L1257) (7 LOC)

```python
@property
def right_neighbour(self) -> StatechartNode | None
```

**Explanation:** Read-only property returning `right_siblings[0] if right_siblings else None`.

**Returns:** `StatechartNode | None` — The closest sibling after this node, or None if it is the last on its layer.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/cramph_test/test_statechart/test_node_navigation.py:265 (test_the_neighbours_are_the_closest_sibling_on_either_side)`, `test/cramph_test/test_statechart/test_node_navigation.py:281 (test_the_rightmost_node_has_no_right_neighbour)`

#### `StatechartNode._siblings_including_self`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1260-L1272`](../../../../../cramph/src/cramph/node.py#L1260-L1272) (13 LOC)

```python
@property
def _siblings_including_self(self) -> list[StatechartNode]
```

**Explanation:** The nodes this one shares a parent with, itself among them. A node on the top
layer shares it with the other top level nodes, which is the same scope a
transition condition may read.

> **Note:** Membership is decided by identity, because a name is not unique.

**Returns:** `list[StatechartNode]` — The nodes on the same layer as this one, in order.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1223 (StatechartNode.siblings)`, `cramph/src/cramph/node.py:1230 (StatechartNode.left_siblings)`, `cramph/src/cramph/node.py:1238 (StatechartNode.right_siblings)`

#### `StatechartNode.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1274-L1298`](../../../../../cramph/src/cramph/node.py#L1274-L1298) (25 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Serializes the node with `DataclassJSONSerializer`, tagging it with `NODE_ID` and `deserialized_type`. If `self.ticking_framework` is set, wraps the serialized payload under `NodeJSONKey.TICKED_NODE` inside a serialized `stand_in_type` copy preserving name, framework ownership, `plot_specifications`, and `parent_node_index`, enabling remote frameworks to deserialize the stand-in without importing the concrete node class.

**Contract (Docstring):** A node that a framework ticks is written as the document of its stand-in, which
carries the document of the node, see `ReadingFramework`.

> **Warning:** A stand-in written again carries only itself, so even the framework
    that ticks its node reads a stand-in from that document.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Key calls: `DataclassJSONSerializer.to_json`, `deepcopy`, `self._name_owners_on`, `self.stand_in_type`, `get_full_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 15)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:1144 (Statechart.nodes_from_to_json)`, `cramph/src/cramph/statechart_changes.py:670 (StatechartChangeBlock.to_json)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:669 (test_an_action_is_sent_with_its_collision_allowances)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2394 (test_a_carry_runs_where_the_statechart_was_received)`, `test/cramph_test/test_statechart/test_extending_from_json.py:72 (test_only_the_conditions_of_the_sent_nodes_are_sent)`, `test/cramph_test/test_statechart/test_extending_from_json.py:84 (test_sent_nodes_join_a_running_statechart_and_read_its_nodes)`, `test/cramph_test/test_statechart/test_nodes_ticked_by_other_frameworks.py:251 (test_a_condition_reading_a_node_another_framework_ticks_reads_its_stand_in)` (+10 more)

#### `StatechartNode._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L1301-L1320`](../../../../../cramph/src/cramph/node.py#L1301-L1320) (20 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Deserializes the node, or returns the instance already deserialized for the same
node of the document, so that nodes referring to it share it. A stand-in becomes
the node it stands in for only if the reading framework ticks that node.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs`: `Any` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `tracker.add`, `node._take_over_node_id`, `DataclassJSONSerializer.from_json`, `ReadingFramework.is_ticked_by_reader`, `from_json`, `data.get`, `tracker.has`, `tracker.get`, `DeserializedNodeTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `StatechartNode._name_owners_on`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1322-L1329`](../../../../../cramph/src/cramph/node.py#L1322-L1329) (8 LOC)

```python
def _name_owners_on(self, *, stand_in: StatechartNode) -> None
```

**Explanation:** Names the frameworks owning this node on `stand_in`, a node standing in for it,
so that it is ticked and changed by the same frameworks.

**Parameters:**
- `stand_in`: `StatechartNode` — The node standing in for this one.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `cramph.node.CompositeNode._name_owners_on`
- Intra-package callers: `cramph/src/cramph/node.py:1291 (StatechartNode.to_json)`, `cramph/src/cramph/node.py:1733 (StatechartNode.create_structure_copy)`, `cramph/src/cramph/node.py:2783 (CompositeNode._name_owners_on)`

#### `StatechartNode._take_over_node_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1331-L1339`](../../../../../cramph/src/cramph/node.py#L1331-L1339) (9 LOC)

```python
def _take_over_node_id(self, *, node_id: str) -> None
```

**Explanation:** Gives this node the id of the node it was deserialized from, so that a later
document referring to that node finds this one.

**Parameters:**
- `node_id`: `str` — The id the node was serialized with.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._node_id`
- Key calls: `self._create_state_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1743 (StatechartNode.create_structure_counterpart)`

#### `StatechartNode._set_transition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1341-L1365`](../../../../../cramph/src/cramph/node.py#L1341-L1365) (25 LOC)

```python
def _set_transition(self, *, transition: TransitionCondition) -> None
```

**Explanation:** Replaces one of the node's six internal `TransitionCondition` slots (`START`, `PAUSE`, `SUCCEED`, `RESET`, `FAIL`, `INTERRUPT`) based on `transition.kind`, raising `UnknownTransitionKindError` for unrecognized kinds, and notifies `_structure_change_recorder._record_changed_condition`. Used during JSON deserialization and structure-change replay.

**Contract (Docstring):** Sets the transition condition for this node, depending on its kind.
Used in json parsing.

**Parameters:**
- `transition`: `TransitionCondition` — The condition to set, whose kind decides which transition it replaces.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._fail_condition`, `self._interrupt_condition`, `self._pause_condition`, `self._reset_condition`, `self._start_condition`, `self._success_condition`
- Key calls: `self._structure_change_recorder._record_changed_condition`, `UnknownTransitionKindError`
- Raises: `UnknownTransitionKindError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:1219 (Statechart._register_nodes_from_json)`

#### `StatechartNode.create_lifecycle_transitions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1367-L1467`](../../../../../cramph/src/cramph/node.py#L1367-L1467) (101 LOC)

```python
def create_lifecycle_transitions(self, *, own_transitions_allowed: sm.Scalar) -> LifeCycleTransitions
```

**Explanation:** Constructs the symbolic `LifeCycleTransitions` state machine (`not_started`, `running`, `paused`, `terminal`) evaluated during each tick pass. Enforces transition priority—reset first (own or parent `NOT_STARTED`), then own ending conditions in `TransitionKind.ending_kinds()` order (`SUCCEED`, `FAIL`, `INTERRUPT`), then parent termination (`INTERRUPTED`), then pause/unpause, then start (starting directly into `PAUSED` if `PAUSE` already holds)—while gating own transitions on `own_transitions_allowed` and keeping parent-forced transitions unconditional.

**Contract (Docstring):** Builds the state machine of this node for one pass through the statechart.

A transition triggered by this node's own conditions only happens while
`own_transitions_allowed` is true. A transition its parent forces on it always
happens: the node is reset while its parent has not started, interrupted once its
parent has ended and paused while its parent is paused. It only starts or
unpauses while its parent is running, and a node whose pause condition holds
when it starts starts paused. The parent is read through its
`life_cycle_variable`.

If several transitions are possible, a reset comes first, then this node's own
ending conditions in the order of
`cramph.data_types.TransitionKind.ending_kinds`, then
its parent having ended, then pausing, then starting.

**Parameters:**
- `own_transitions_allowed`: `sm.Scalar` — Whether this node may still take a transition triggered by its own conditions.

**Returns:** `LifeCycleTransitions` — The next life cycle state of this node, per state it can currently be in.

**Implementation Details:**
- Key calls: `LifeCycleTransitions`, `sm.if_cases`, `sm.Scalar`, `sm.logic_and`, `self.get_condition`, `sm.logic_or`, `self._own_trigger`, `self._parent_is`, `sm.logic_not`, `self._is_top_level_or_parent_running` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:447 (CompiledTick._create_next_life_cycle)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:2407 (TestLifeCycleForcedByParent.test_a_child_reaches_its_transitions_without_its_own_ones)`, `test/cramph_test/test_statechart/test_statechart.py:2425 (TestLifeCycleForcedByParent.test_a_top_level_node_reaches_its_transitions_without_its_own_ones)`

#### `StatechartNode.create_life_cycle_forced_by_parent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1469-L1508`](../../../../../cramph/src/cramph/node.py#L1469-L1508) (40 LOC)

```python
def create_life_cycle_forced_by_parent(self) -> sm.Scalar
```

**Explanation:** Builds the symbolic `sm.Scalar` representing the next life-cycle state driven solely by parent-forced transitions (ignoring this node's own conditions): forces `NOT_STARTED` if the parent is `NOT_STARTED`, `INTERRUPTED` if the parent is terminated while this node is `RUNNING` or `PAUSED`, and `PAUSED` if the parent is `PAUSED` while this node is `RUNNING`. Used by `CompiledTick` to detect whether a pass took an own transition (`next_life_cycle != forced_life_cycle`).

**Returns:** `sm.Scalar` — The life cycle state this node reaches in a pass through the transitions its parent forces on it alone, the same as `create_lifecycle_transitions` reaches while no transition triggered by this node's own conditions may happen. The parent is read through its `life_cycle_variable`.

**Implementation Details:**
- Key calls: `sm.if_cases`, `self._parent_is`, `sm.Scalar`, `sm.logic_and`, `sm.logic_or`, `self.life_cycle_predicate_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `cramph/src/cramph/compiled_tick.py:424 (CompiledTick._create_next_life_cycles)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:2412 (TestLifeCycleForcedByParent.test_a_child_reaches_its_transitions_without_its_own_ones)`, `test/cramph_test/test_statechart/test_statechart.py:2430 (TestLifeCycleForcedByParent.test_a_top_level_node_reaches_its_transitions_without_its_own_ones)`

#### `StatechartNode._create_end_cases`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1510-L1541`](../../../../../cramph/src/cramph/node.py#L1510-L1541) (32 LOC)

```python
def _create_end_cases(self, *, own_transitions_allowed: sm.Scalar) -> list[tuple[sm.Scalar, sm.Scalar]]
```

**Explanation:** Builds the prioritized list of `(condition, outcome)` pairs by which a `RUNNING` or `PAUSED` node terminates: first iterates `TransitionKind.ending_kinds()` (`SUCCEED`, `FAIL`, `INTERRUPT`) gating each `effective_condition` with `own_transitions_allowed`, and appends `(parent_is(IS_TERMINATED), INTERRUPTED)` last so a node's own success or failure takes precedence over simultaneous parent termination.

**Contract (Docstring):** Every way this node leaves RUNNING or PAUSED, and the outcome each yields.

Each of this node's own ending conditions yields its own outcome. A parent that
has ended takes this node down with it, which interrupts it however the parent
ended.

**Parameters:**
- `own_transitions_allowed`: `sm.Scalar` — Whether this node may still take a transition triggered by its own conditions.

**Returns:** `list[tuple[sm.Scalar, sm.Scalar]]` — The (condition, resulting life cycle state) pairs, most decisive first.

**Implementation Details:**
- Key calls: `self._own_trigger`, `self.effective_condition`, `sm.Scalar`, `TransitionKind.ending_kinds`, `self._parent_is`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1404 (StatechartNode.create_lifecycle_transitions)`

#### `StatechartNode._own_trigger`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1544-L1553`](../../../../../cramph/src/cramph/node.py#L1544-L1553) (10 LOC)

```python
@staticmethod
def _own_trigger(*, trigger: sm.Scalar, own_transitions_allowed: sm.Scalar) -> sm.Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `trigger`: `sm.Scalar` — When one of this node's own transitions would happen.
- `own_transitions_allowed`: `sm.Scalar` — Whether this node may still take such a transition.

**Returns:** `sm.Scalar` — When that transition happens.

**Implementation Details:**
- Key calls: `sm.logic_and`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1391 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1398 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1447 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1428 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1527 (StatechartNode._create_end_cases)`

#### `StatechartNode._parent_is`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1555-L1563`](../../../../../cramph/src/cramph/node.py#L1555-L1563) (9 LOC)

```python
def _parent_is(self, *, predicate: LifeCyclePredicate) -> sm.Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `predicate`: `LifeCyclePredicate` — The test on the parent's life cycle state.

**Returns:** `sm.Scalar` — The test on the life cycle state of this node's parent, false for a top level node.

**Implementation Details:**
- Key calls: `self.parent_node.life_cycle_predicate_expression`, `sm.Scalar.const_false`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1395 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1434 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1499 (StatechartNode.create_life_cycle_forced_by_parent)`, `cramph/src/cramph/node.py:1485 (StatechartNode.create_life_cycle_forced_by_parent)`, `cramph/src/cramph/node.py:1480 (StatechartNode.create_life_cycle_forced_by_parent)`, `cramph/src/cramph/node.py:1538 (StatechartNode._create_end_cases)`

#### `StatechartNode._is_top_level_or_parent_running`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1565-L1573`](../../../../../cramph/src/cramph/node.py#L1565-L1573) (9 LOC)

```python
def _is_top_level_or_parent_running(self) -> sm.Scalar
```

**Explanation:** Implementation defined in source.

**Returns:** `sm.Scalar` — True for a top level node, otherwise whether its parent is running.

**Implementation Details:**
- Key calls: `self.parent_node.life_cycle_predicate_expression`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1402 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1455 (StatechartNode.create_lifecycle_transitions)`

#### `StatechartNode.get_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1575-L1581`](../../../../../cramph/src/cramph/node.py#L1575-L1581) (7 LOC)

```python
def get_condition(self, *, transition_kind: TransitionKind) -> Scalar
```

**Explanation:** Get the condition for the given transition kind.

**Parameters:**
- `transition_kind`: `TransitionKind` — The kind of transition whose condition to get.

**Returns:** `Scalar` — The condition for the given transition kind.

**Implementation Details:**
- Key calls: `self._get_transition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 2, tests: 2)
- Intra-package callers: `cramph/src/cramph/node.py:1392 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1399 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1449 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1429 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1414 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:2057 (StatechartNode.effective_condition)` (+1 more)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:626 (test_asking_for_a_condition_of_no_transition_kind_raises)`, `test/cramph_test/test_statechart/test_statechart.py:1680 (TestTemplates.test_sequence_gives_a_terminal_step_no_ending_condition)`

#### `StatechartNode.set_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1583-L1595`](../../../../../cramph/src/cramph/node.py#L1583-L1595) (13 LOC)

```python
def set_condition(self, *, transition_kind: TransitionKind, expression: Scalar) -> None
```

**Explanation:** Set the condition for the given transition kind.

**Parameters:**
- `transition_kind`: `TransitionKind` — The kind of transition whose condition to set.
- `expression`: `Scalar` — The expression deciding when that transition happens.

**Returns:** `None`

**Implementation Details:**
- Key calls: `transition.update_expression`, `NotInStatechartError`, `self._get_transition`
- Raises: `NotInStatechartError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 4)
- Intra-package callers: `cramph/src/cramph/node.py:1603 (StatechartNode._clear_owner_wiring)`, `cramph/src/cramph/statechart_changes.py:434 (ConditionChange.apply)`
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:91 (test_ending_condition_round_trip)`, `test/cramph_test/test_statechart/test_json_parsing.py:172 (test_structure_copy_keeps_every_condition)`, `test/cramph_test/test_statechart/test_statechart.py:2296 (TestLifeCycleTransitions.test_a_child_does_not_start_under_a_parent_ending_on_the_same_tick)`, `test/cramph_test/test_statechart/test_statechart.py:2543 (TestLifeCycleOutcomes.test_an_ending_ancestor_interrupts_a_child_at_its_goal)`

#### `StatechartNode._clear_owner_wiring`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1597-L1606`](../../../../../cramph/src/cramph/node.py#L1597-L1606) (10 LOC)

```python
def _clear_owner_wiring(self) -> None
```

**Explanation:** Gives every transition the owner of this node wires back the condition it was
created with, so that another owner can wire it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `TransitionKind.owner_wired_kinds`, `self.set_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2928 (CompositeNode.take_over)`

#### `StatechartNode._get_transition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1608-L1629`](../../../../../cramph/src/cramph/node.py#L1608-L1629) (22 LOC)

```python
def _get_transition(self, *, transition_kind: TransitionKind) -> TransitionCondition
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `transition_kind`: `TransitionKind` — The kind of transition to look up.

**Returns:** `TransitionCondition` — This node's transition of that kind.

**Implementation Details:**
- Key calls: `UnknownTransitionKindError`
- Raises: `UnknownTransitionKindError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1581 (StatechartNode.get_condition)`, `cramph/src/cramph/node.py:1592 (StatechartNode.set_condition)`, `cramph/src/cramph/statechart_changes.py:582 (PendingConditionChange.named_nodes)`, `cramph/src/cramph/statechart_changes.py:590 (PendingConditionChange.create_change)`

#### `StatechartNode.life_cycle_variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1632-L1636`](../../../../../cramph/src/cramph/node.py#L1632-L1636) (5 LOC)

```python
@property
def life_cycle_variable(self) -> LifeCycleVariable
```

**Explanation:** Returns this node's symbolic `LifeCycleVariable`, created at construction using `_node_id` so symbolic expressions can reference the node's life-cycle state before it joins a statechart.

**Returns:** `LifeCycleVariable` — The variable representing the life cycle state of this node.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 8, dynamic: 5, tests: 5)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:203 (NoMonitoredTaskApproachingItsGoal._not_approaching)`, `giskardpy/src/giskardpy/qp/constraint_collection.py:143 (ConstraintCollection.link_to_motion_statechart_node)`
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:450 (CompiledTick._create_next_life_cycle)`, `cramph/src/cramph/compiled_tick.py:446 (CompiledTick._create_next_life_cycle)`, `cramph/src/cramph/composites.py:910 (StoppedWhenTrue._monitored_node_observing_true_or_succeeded)`, `cramph/src/cramph/node.py:1465 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1507 (StatechartNode.create_life_cycle_forced_by_parent)`, `cramph/src/cramph/node.py:2078 (StatechartNode.life_cycle_predicate_expression)` (+2 more)
- Test references: `test/cramph_test/test_statechart/test_monitor_templates.py:93 (observation_for)`, `test/cramph_test/test_statechart/test_statechart.py:795 (TestStatechartLogic.test_live_state_requires_statechart_membership)`, `test/cramph_test/test_statechart/test_statechart.py:2382 (_evaluate_in)`, `test/cramph_test/test_statechart/test_statechart.py:3619 (TestLifeCyclePredicates.test_a_raw_life_cycle_variable_is_rejected_in_a_condition)`, `test/cramph_test/test_statechart/test_statechart.py:3878 (TestEagerStateVariables.test_state_variables_available_before_adding_to_statechart)`

#### `StatechartNode.belongs_to_statechart`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1638-L1642`](../../../../../cramph/src/cramph/node.py#L1638-L1642) (5 LOC)

```python
def belongs_to_statechart(self) -> bool
```

**Explanation:** Returns `True` if `self._statechart is not None`, indicating the node has been added to a `Statechart` and has access to its context and state arrays.

**Returns:** `bool` — Whether this node has been added to a statechart.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 0, tests: 6)
- Cross-package callers: `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:60 (AbstractInteractionDetector.runs_beside)`
- Intra-package callers: `cramph/src/cramph/composites.py:312 (ControlStructureNode._insert_at)`, `cramph/src/cramph/node.py:2409 (StatechartNode.replace_statechart_variables)`, `cramph/src/cramph/node.py:2687 (CompositeNode.check_may_change_children)`, `cramph/src/cramph/node.py:2983 (CompositeNode._check_node_doesnt_belong_to_different_parent)`
- Test references: `test/cramph_test/test_statechart/test_control_structure_node.py:190 (test_a_sequence_that_did_not_join_yet_only_changes_its_list)`, `test/cramph_test/test_statechart/test_control_structure_node.py:395 (test_a_replaced_top_level_node_leaves_the_statechart)`, `test/cramph_test/test_statechart/test_control_structure_node.py:509 (test_a_failed_replacement_by_a_node_holding_the_step_leaves_it_where_it_was)`, `test/cramph_test/test_statechart/test_control_structure_node.py:527 (test_a_failed_replacement_by_another_node_leaves_the_step_where_it_was)`, `test/cramph_test/test_statechart/test_growing_a_compiled_statechart.py:430 (test_a_child_a_compiled_composite_node_rejects_does_not_join_the_statechart)` (+1 more)

#### `StatechartNode.observation_variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1645-L1649`](../../../../../cramph/src/cramph/node.py#L1645-L1649) (5 LOC)

```python
@property
def observation_variable(self) -> ObservationVariable
```

**Explanation:** Returns this node's symbolic `ObservationVariable`, used inside observation expressions (such as custom monitors and `giskardpy` tasks) to read the node's trinary observation value.

**Returns:** `ObservationVariable` — The variable representing the observation state of this node.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 9, dynamic: 4, tests: 10)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:272 (InsertCylinder.build_artifacts)`
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:387 (CompiledTick._create_observation)`, `cramph/src/cramph/node.py:786 (ObservationPredicateVariable.observation)`, `cramph/src/cramph/node.py:1130 (StatechartNode.apply_artifacts)`, `cramph/src/cramph/nodes_for_testing.py:167 (CompositeNodeWithChainedChildren.build_artifacts)`, `cramph/src/cramph/nodes_for_testing.py:203 (CompositeNodeWithNestedCompositeChild.build_artifacts)`, `cramph/src/cramph/nodes_for_testing.py:252 (CompositeNodeCancellingIfChildRunsAfterItsEnd.build_artifacts)` (+3 more)
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:629 (test_node_state_variable_is_not_json_serializable)`, `test/cramph_test/test_statechart/test_monitor_templates.py:94 (observation_for)`, `test/cramph_test/test_statechart/test_monitor_templates.py:91 (observation_for)`, `test/cramph_test/test_statechart/test_statechart.py:314 (TestConditions.test_a_condition_may_not_read_a_trinary_observation)`, `test/cramph_test/test_statechart/test_statechart.py:487 (_BuildCountingCompositeNode.build_artifacts)` (+5 more)

#### `StatechartNode.statechart`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1652-L1658`](../../../../../cramph/src/cramph/node.py#L1652-L1658) (7 LOC)

```python
@property
def statechart(self) -> Statechart
```

**Explanation:** Returns the owning `Statechart` (`self._statechart`), raising `NotInStatechartError` if the node has not yet been added to any statechart. Widely used across `cramph` and `coraplex`.

**Returns:** `Statechart` — The statechart this node belongs to.

**Implementation Details:**
- Key calls: `NotInStatechartError`
- Raises: `NotInStatechartError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (11 sites) (cross-pkg: 11, intra-pkg: 24, dynamic: 141, tests: 124)
- Cross-package callers: `coraplex/src/coraplex/garmi_franka_grippers.py:138 (DriveGarmiGripperStatesWithTheirFrankaDriver.apply)`, `coraplex/src/coraplex/garmi_franka_grippers.py:158 (CloseGarmiFingersToWidthWithTheirFrankaDriver.apply)`, `coraplex/src/coraplex/plans/plan_transformation.py:166 (SequentialInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:191 (ParallelInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:358 (RecoveryByInsertion.recover)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:501 (CloseFingersToObjectWidth.apply)` (+5 more)
- Intra-package callers: `cramph/src/cramph/composites.py:321 (ControlStructureNode._insert_at)`, `cramph/src/cramph/composites.py:320 (ControlStructureNode._insert_at)`, `cramph/src/cramph/composites.py:1263 (CompositeNodeChoosingItsChild.adopt_chosen_child)`, `cramph/src/cramph/composites.py:1310 (CompositeNodeChoosingItsChild.give_up)`, `cramph/src/cramph/composites.py:1331 (CompositeNodeChoosingItsChild.on_reset)`, `cramph/src/cramph/composites.py:1325 (CompositeNodeChoosingItsChild.on_reset)` (+18 more)
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:617 (_child_chooser_of)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:783 (test_every_candidate_that_failed_its_trial_is_kept_with_its_statechart)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:808 (test_a_failed_trial_records_the_statement_it_tried_and_when)`, `test/coraplex_test/test_grasp_choice.py:23 (_reach_of)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:171 (RecoveryByRootCause.recover)` (+119 more)

#### `StatechartNode.statechart[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1661-L1665`](../../../../../cramph/src/cramph/node.py#L1661-L1665) (5 LOC)

```python
@statechart.setter
def statechart(self, statechart: Statechart) -> None
```

**Explanation:** Binds `self._statechart` to the given `Statechart` instance when the node is added to or moved into a statechart.

**Parameters:**
- `statechart`: `Statechart` — The statechart this node now belongs to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (11 sites) (cross-pkg: 11, intra-pkg: 24, dynamic: 141, tests: 124)
- Cross-package callers: `coraplex/src/coraplex/garmi_franka_grippers.py:138 (DriveGarmiGripperStatesWithTheirFrankaDriver.apply)`, `coraplex/src/coraplex/garmi_franka_grippers.py:158 (CloseGarmiFingersToWidthWithTheirFrankaDriver.apply)`, `coraplex/src/coraplex/plans/plan_transformation.py:166 (SequentialInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:191 (ParallelInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:358 (RecoveryByInsertion.recover)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:501 (CloseFingersToObjectWidth.apply)` (+5 more)
- Intra-package callers: `cramph/src/cramph/composites.py:321 (ControlStructureNode._insert_at)`, `cramph/src/cramph/composites.py:320 (ControlStructureNode._insert_at)`, `cramph/src/cramph/composites.py:1263 (CompositeNodeChoosingItsChild.adopt_chosen_child)`, `cramph/src/cramph/composites.py:1310 (CompositeNodeChoosingItsChild.give_up)`, `cramph/src/cramph/composites.py:1331 (CompositeNodeChoosingItsChild.on_reset)`, `cramph/src/cramph/composites.py:1325 (CompositeNodeChoosingItsChild.on_reset)` (+18 more)
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:617 (_child_chooser_of)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:783 (test_every_candidate_that_failed_its_trial_is_kept_with_its_statechart)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:808 (test_a_failed_trial_records_the_statement_it_tried_and_when)`, `test/coraplex_test/test_grasp_choice.py:23 (_reach_of)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:171 (RecoveryByRootCause.recover)` (+119 more)

#### `StatechartNode._structure_change_recorder`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1668-L1675`](../../../../../cramph/src/cramph/node.py#L1668-L1675) (8 LOC)

```python
@property
def _structure_change_recorder(self) -> StructureChangeRecorder
```

**Explanation:** Computes and returns the `_structure_change_recorder` value via `StructureChangeRecorderOutsideStatechart`.

**Returns:** `StructureChangeRecorder` — The recorder of the statechart this node belongs to, or a recorder that records nothing if it belongs to none.

**Implementation Details:**
- Key calls: `StructureChangeRecorderOutsideStatechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:1261 (CompositeNodeChoosingItsChild.adopt_chosen_child)`, `cramph/src/cramph/composites.py:1273 (CompositeNodeChoosingItsChild.restore_chosen_children)`, `cramph/src/cramph/node.py:210 (TransitionCondition.update_expression)`, `cramph/src/cramph/node.py:1363 (StatechartNode._set_transition)`, `cramph/src/cramph/node.py:2709 (CompositeNode._hold_children)`

#### `StatechartNode._record_structure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1677-L1685`](../../../../../cramph/src/cramph/node.py#L1677-L1685) (9 LOC)

```python
def _record_structure(self, *, recorder: StructureChangeRecorder) -> None
```

**Explanation:** Records with `recorder` every part of the structure of this node that a copy of
its statechart has to repeat: the condition of every transition.

**Parameters:**
- `recorder`: `StructureChangeRecorder`

**Returns:** `None`

**Implementation Details:**
- Key calls: `recorder._record_changed_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `cramph.composites.CompositeNodeChoosingItsChild._record_structure`, `cramph.node.CompositeNode._record_structure`
- Intra-package callers: `cramph/src/cramph/composites.py:1279 (CompositeNodeChoosingItsChild._record_structure)`, `cramph/src/cramph/node.py:2727 (CompositeNode._record_structure)`, `cramph/src/cramph/statechart.py:595 (Statechart._register_node)`

#### `StatechartNode.context`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1688-L1693`](../../../../../cramph/src/cramph/node.py#L1688-L1693) (6 LOC)

```python
@property
def context(self) -> StatechartContext
```

**Explanation:** Convenience property returning `self.statechart.context`, giving nodes direct access to the shared `StatechartContext` (world, tick variable, float variables, and framework extensions). The single most frequently accessed `cramph` property across all downstream packages (`coraplex`, `giskardpy`, `robokudo`, `segmind`).

**Returns:** `StatechartContext` — The context of the statechart this node belongs to.

**Implementation Details:**
- Raises: `NotInStatechartError` (If this node belongs to no statechart yet.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (165 sites) (cross-pkg: 165, intra-pkg: 10, dynamic: 116, tests: 642)
- Cross-package callers: `coraplex/src/coraplex/perception.py:508 (PerceptionTask.set_up)`, `coraplex/src/coraplex/plans/plan_transformation.py:355 (RecoveryByInsertion.recover)`, `coraplex/src/coraplex/plans/underspecified.py:125 (CandidateHandOver.prepare_chosen_child)`, `coraplex/src/coraplex/plans/underspecified.py:682 (UnderspecifiedChildChooser.choose_child)`, `coraplex/src/coraplex/robot_plans/actions/base.py:121 (Action.robot)`, `coraplex/src/coraplex/robot_plans/actions/base.py:129 (Action.controlled_root)` (+159 more)
- Intra-package callers: `cramph/src/cramph/composites.py:1227 (CompositeNodeChoosingItsChild.choose_child)`, `cramph/src/cramph/monitors.py:26 (CheckTickCount.build_artifacts)`, `cramph/src/cramph/monitors.py:137 (CountSimulationTimeSeconds._reached_target)`, `cramph/src/cramph/node.py:1701 (StatechartNode.world)`, `cramph/src/cramph/node.py:1773 (StatechartNode._set_up_once)`, `cramph/src/cramph/node.py:1776 (StatechartNode._set_up_once)` (+4 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:165 (_run_until)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:280 (test_an_action_whose_body_its_owner_decides_waits_while_the_body_is_away)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:328 (test_a_parallel_action_waits_while_a_step_is_away)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:557 (_in_force)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:581 (test_an_action_keeps_its_collision_allowances_in_force_while_it_runs)` (+637 more)

#### `StatechartNode.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1696-L1701`](../../../../../cramph/src/cramph/node.py#L1696-L1701) (6 LOC)

```python
@property
def world(self) -> World
```

**Explanation:** Convenience property returning `self.context.world` (the `semantic_digital_twin` `World` instance), raising `NotInStatechartError` if the node is not yet attached to a statechart. Extensively used across `coraplex` actions and `giskardpy` motion tasks.

**Returns:** `World` — The world the statechart this node belongs to runs in.

**Implementation Details:**
- Raises: `NotInStatechartError` (If this node belongs to no statechart yet.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (30 sites) (cross-pkg: 30, intra-pkg: 0, dynamic: 132, tests: 56)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:163 (Action.keep_base_still)`, `coraplex/src/coraplex/robot_plans/actions/composite/carrying.py:51 (CarryAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:90 (FullBodyControlledAction.controlled_root)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:146 (ToolMotionAction._waypoints)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:384 (WipingAction._path_frame)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:408 (WipingAction.create_steps)` (+24 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:557 (_in_force)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2483 (CupForEachArm.places)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2478 (CupForEachArm.places)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2543 (test_a_gripper_closes_at_its_grasp_although_the_other_arm_is_moving)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2611 (allowances_while_reattaching)` (+51 more)

#### `StatechartNode.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1704-L1710`](../../../../../cramph/src/cramph/node.py#L1704-L1710) (7 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Classproperty returning a tuple of `ContextExtension` subclasses that this node class requires in `StatechartContext` during compilation and execution (empty by default). Checked by `StatechartCompiler._compile_nodes` and overridden across `giskardpy` monitors, `coraplex` perception tasks, and `CompositeNodeChoosingItsChild`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (13 sites) (cross-pkg: 13, intra-pkg: 1, dynamic: 1, tests: 1)
- Overridden by: `coraplex.perception.PerceptionTask.required_context_extensions`, `cramph.composites.CompositeNodeChoosingItsChild.required_context_extensions`, `giskardpy.motion_statechart.monitors.collision_monitors.ExternalCollisionDistanceMonitor.required_context_extensions`, `giskardpy.motion_statechart.monitors.collision_monitors.SelfCollisionDistanceMonitor.required_context_extensions`, `giskardpy.motion_statechart.monitors.monitors.LocalMinimumReached.required_context_extensions`, `giskardpy.motion_statechart.monitors.progress_monitors.NoMonitoredTaskApproachingItsGoal.required_context_extensions`, `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.required_context_extensions`, `giskardpy.motion_statechart.ros2_nodes.topics.TopicNode.required_context_extensions` (+6 more)
- Cross-package callers: `coraplex/src/coraplex/perception.py:498 (PerceptionTask.required_context_extensions)`, `giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py:56 (ExternalCollisionDistanceMonitor.required_context_extensions)`, `giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py:116 (SelfCollisionDistanceMonitor.required_context_extensions)`, `giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:87 (LocalMinimumReached.required_context_extensions)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:142 (NoMonitoredTaskApproachingItsGoal.required_context_extensions)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:172 (ActionServerTask.required_context_extensions)` (+7 more)
- Intra-package callers: `cramph/src/cramph/composites.py:1116 (CompositeNodeChoosingItsChild.required_context_extensions)`
- Test references: `test/cramph_test/test_statechart/test_required_context_extensions.py:122 (test_a_node_requires_no_extension_unless_it_declares_one)`

#### `StatechartNode.deserialized_type`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1713-L1717`](../../../../../cramph/src/cramph/node.py#L1713-L1717) (5 LOC)

```python
@classproperty
def deserialized_type(cls) -> type[StatechartNode]
```

**Explanation:** Class-level property returning `cls`.

**Returns:** `type[StatechartNode]` — The class a reader builds from the document of a node of this class.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.composites.StatementNode.deserialized_type`
- Intra-package callers: `cramph/src/cramph/node.py:1285 (StatechartNode.to_json)`

#### `StatechartNode.stand_in_type`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1720-L1725`](../../../../../cramph/src/cramph/node.py#L1720-L1725) (6 LOC)

```python
@classproperty
def stand_in_type(cls) -> type[StatechartNode]
```

**Explanation:** Class-level property returning `StructureCopyNode`.

**Returns:** `type[StatechartNode]` — The class of the node read in place of a node of this class, which every framework can import, see `ReadingFramework`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `cramph.node.CompositeNode.stand_in_type`
- Intra-package callers: `cramph/src/cramph/node.py:1290 (StatechartNode.to_json)`, `cramph/src/cramph/node.py:1732 (StatechartNode.create_structure_copy)`

#### `StatechartNode.create_structure_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1727-L1734`](../../../../../cramph/src/cramph/node.py#L1727-L1734) (8 LOC)

```python
def create_structure_copy(self) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Returns:** `StatechartNode` — A node of the base class of this node's kind, with the same name and owners, see `cramph.statechart.Statechart.create_structure_copy`.

**Implementation Details:**
- Key calls: `self._name_owners_on`, `self.stand_in_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 6)
- Overridden by: `cramph.node.EndStatechart.create_structure_copy`, `cramph.node.CancelStatechart.create_structure_copy`, `cramph.nodes_for_testing.NodeWithOwnStructureCopy.create_structure_copy`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.create_structure_copy`, `giskardpy.motion_statechart.graph_node.Task.create_structure_copy`, `giskardpy.motion_statechart.graph_node.EndMotion.create_structure_copy`
- Intra-package callers: `cramph/src/cramph/node.py:1742 (StatechartNode.create_structure_counterpart)`
- Test references: `test/cramph_test/test_statechart/test_failure_handling.py:528 (test_a_structure_copy_holds_the_handler_below_a_composite_stand_in)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:255 (test_structure_copy_keeps_plot_specs)`, `test/cramph_test/test_statechart/test_statechart_changes.py:494 (test_a_structure_copy_follows_the_structure_copies_of_the_blocks)`, `test/cramph_test/test_statechart/test_statechart_changes.py:503 (test_a_structure_copy_follows_the_structure_copies_of_the_blocks)`, `test/cramph_test/test_statechart/test_statechart_changes.py:523 (test_a_structure_copy_of_a_block_leaves_out_the_requests)` (+1 more)

#### `StatechartNode.create_structure_counterpart`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1736-L1745`](../../../../../cramph/src/cramph/node.py#L1736-L1745) (10 LOC)

```python
def create_structure_counterpart(self) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Returns:** `StatechartNode` — The structure copy of this node, see `create_structure_copy`, with the id and the plot specifications of this node, so that a document naming this node by its id names the copy too.

**Implementation Details:**
- Key calls: `deepcopy`, `counterpart._take_over_node_id`, `self.create_structure_copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart_changes.py:124 (StructureCounterparts.get_counterpart)`

#### `StatechartNode.set_up`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1747-L1753`](../../../../../cramph/src/cramph/node.py#L1747-L1753) (7 LOC)

```python
def set_up(self) -> None
```

**Explanation:** One-time-per-context initialization hook called automatically by `_set_up_once()` before the first `build_artifacts()` in a given `StatechartContext`. Subclasses across `giskardpy` and `coraplex` override this to register persistent float variables or context hooks without duplicating them when `build()` reruns after world-structure changes.

**Contract (Docstring):** Called once per context, when this node is first built in it, before
`build_artifacts`. Register what this node reads from `context`
here, such as float variables, because `build` may run more than once.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (13 sites) (cross-pkg: 13, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.perception.PerceptionTask.set_up`, `coraplex.robot_plans.mixins.HasVariablePoses.set_up`, `cramph.nodes_for_testing.NodeWritingAVariableOnStart.set_up`, `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.set_up`, `giskardpy.motion_statechart.monitors.monitors.LocalMinimumReached.set_up`, `giskardpy.motion_statechart.monitors.progress_monitors.NoMonitoredTaskApproachingItsGoal.set_up`, `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.set_up`, `giskardpy.motion_statechart.ros2_nodes.topics.TopicNode.set_up` (+8 more)
- Cross-package callers: `coraplex/src/coraplex/perception.py:505 (PerceptionTask.set_up)`, `coraplex/src/coraplex/robot_plans/mixins.py:694 (HasVariablePoses.set_up)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:471 (BindsGoalReferenceFrame.set_up)`, `giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:101 (LocalMinimumReached.set_up)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:165 (NoMonitoredTaskApproachingItsGoal.set_up)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:185 (ActionServerTask.set_up)` (+7 more)
- Intra-package callers: `cramph/src/cramph/node.py:1775 (StatechartNode._set_up_once)`

#### `StatechartNode.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1755-L1767`](../../../../../cramph/src/cramph/node.py#L1755-L1767) (13 LOC)

```python
def build(self) -> NodeArtifacts
```

**Explanation:** Compilation entry point called when a node is first compiled and again whenever the world's kinematic `ModelRevision` changes. Invokes `_set_up_once()` (running `set_up()` at most once per context) and returns `self.build_artifacts()`, which the compiler passes to `apply_artifacts()`.

**Contract (Docstring):** Called when the statechart compiles this node, and again every time the
kinematic structure of the world changes, so that expressions reading the
structure follow it. Anything registered in `context` belongs in
`set_up`.
> **Warning:** Don't create other nodes within this function.
> **Warning:** An override must return `super().build()`, otherwise
    `set_up` and `build_artifacts` never run.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `self.build_artifacts`, `self._set_up_once`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 0, tests: 5)
- Overridden by: `giskardpy.motion_statechart.graph_node.ConvergingTask.build`, `giskardpy.motion_statechart.ros2_nodes.topics.PublishOnStart.build`, `giskardpy.motion_statechart.tasks.collision_avoidance._CancelBecauseCollisionViolated.build`, `giskardpy.motion_statechart.tasks.collision_avoidance._ExternalCollisionAvoidanceTask.build`, `giskardpy.motion_statechart.tasks.collision_avoidance._SelfCollisionAvoidanceTask.build`, `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.build`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:354 (ConvergingTask.build)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:175 (PublishOnStart.build)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:377 (_ExternalCollisionAvoidanceTask.build)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:670 (_SelfCollisionAvoidanceTask.build)`
- Intra-package callers: `cramph/src/cramph/compiler.py:372 (StatechartCompiler._build_and_apply_artifacts)`
- Test references: `test/coraplex_test/test_perception.py:796 (build_perception_task)`, `test/cramph_test/test_statechart/test_statechart.py:592 (_SetupThenArtifactsNode.build)`, `test/cramph_test/test_statechart/test_statechart_executor.py:107 (test_generic_nodes_build_plain_node_artifacts)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:617 (test_cancel_node_without_tasks_never_starts)`, `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:314 (test_local_minimum_reached_raises_on_explicitly_empty_degrees_of_freedom)`

#### `StatechartNode._set_up_once`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1769-L1776`](../../../../../cramph/src/cramph/node.py#L1769-L1776) (8 LOC)

```python
def _set_up_once(self) -> None
```

**Explanation:** Calls `set_up` unless it already ran in `context`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._set_up_context`
- Key calls: `self.set_up`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1766 (StatechartNode.build)`

#### `StatechartNode.build_artifacts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1778-L1783`](../../../../../cramph/src/cramph/node.py#L1778-L1783) (6 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Describe this node in terms of its observation.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.base.GoalAction.build_artifacts`, `cramph.composites.Sequence.build_artifacts`, `cramph.composites.Parallel.build_artifacts`, `cramph.composites.RepeatUntil.build_artifacts`, `cramph.composites.TryAll.build_artifacts`, `cramph.composites.TryInOrder.build_artifacts`, `cramph.composites.MonitoredCompositeNode.build_artifacts`, `cramph.composites.StoppedWhenTrue.build_artifacts` (+93 more)
- Intra-package callers: `cramph/src/cramph/node.py:1767 (StatechartNode.build)`

#### `StatechartNode.compute_world_access`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1785-L1794`](../../../../../cramph/src/cramph/node.py#L1785-L1794) (10 LOC)

```python
def compute_world_access(self) -> WorldAccess
```

**Explanation:** Computes the `WorldAccess` summary declaring which world entities this built node reads or modifies; by default extracts `read_degrees_of_freedom` from `self.artifacts.observation` via `WorldAccess.degrees_of_freedom_in_expression`. Overridden by `giskardpy` tasks and `WorldModificationNode` to report moved DOFs and reparented frames for causal-edge analysis.

**Returns:** `WorldAccess` — What this built node changes and reads in the world: here, the degrees of freedom its observation reads.

**Implementation Details:**
- Key calls: `WorldAccess`, `WorldAccess.degrees_of_freedom_in_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.core.placing.PlaceAction.compute_world_access`, `cramph.world_modification_nodes.MoveBranch.compute_world_access`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.compute_world_access`, `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.compute_world_access`, `giskardpy.motion_statechart.monitors.overwrite_state_monitors.SetOdometry.compute_world_access`, `giskardpy.motion_statechart.tasks.cartesian_tasks.HoldLink.compute_world_access`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/placing.py:146 (PlaceAction.compute_world_access)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:204 (MotionStatechartNode.compute_world_access)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:524 (BindsGoalReferenceFrame.compute_world_access)`
- Intra-package callers: `cramph/src/cramph/world_modification_nodes.py:52 (MoveBranch.compute_world_access)`

#### `StatechartNode.on_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1796-L1804`](../../../../../cramph/src/cramph/node.py#L1796-L1804) (9 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation:** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

**Returns:** `ObservationStateValue | None` — An optional observation state overwrite

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `coraplex.demos.coraplex_failure_handling_demo.demo.JointReading.on_tick`, `coraplex.demos.coraplex_failure_handling_demo.demo.GraspCheck.on_tick`, `coraplex.demos.coraplex_failure_handling_demo.demo.Nudge.on_tick`, `coraplex.perception.PerceptionTask.on_tick`, `cramph.monitors.Print.on_tick`, `cramph.monitors.CountSeconds.on_tick`, `cramph.monitors.TickCounter.on_tick`, `cramph.monitors.Pulse.on_tick` (+16 more)
- Polymorphic/dynamic production references: `cramph/src/cramph/compiled_tick.py:625 (CompiledTick._collect_tick_observations)`

#### `StatechartNode.on_start`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1806-L1811`](../../../../../cramph/src/cramph/node.py#L1806-L1811) (6 LOC)

```python
def on_start(self) -> None
```

**Explanation:** Life-cycle callback invoked after a tick settles whenever this node transitions from `NOT_STARTED` to `RUNNING` (or before `on_pause()` when starting directly into `PAUSED`). Overridden across `coraplex`, `giskardpy`, and `robokudo` to bind reference frames, launch worker threads, or capture start-time world state.

**Contract (Docstring):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 2, dynamic: 0, tests: 2)
- Overridden by: `coraplex.demos.coraplex_failure_handling_demo.demo.Nudge.on_start`, `coraplex.perception.PerceptionTask.on_start`, `coraplex.robot_plans.actions.base.Action.on_start`, `coraplex.robot_plans.actions.core.placing.PlaceAction.on_start`, `cramph.failure_handling.FailureHandlingNode.on_start`, `cramph.monitors.CountSeconds.on_start`, `cramph.monitors.TickCounter.on_start`, `cramph.monitors.Pulse.on_start` (+20 more)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:189 (Action.on_start)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:489 (BindsGoalReferenceFrame.on_start)`, `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:175 (KeepHeldBodyUpright.on_start)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:586 (CartesianPositionStraight.on_start)`, `robokudo/src/robokudo/statechart/nodes.py:122 (ThreadedAnnotatorNode.on_start)`
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:131 (LifeCycleChange.run_callback)`, `cramph/src/cramph/compiled_tick.py:129 (LifeCycleChange.run_callback)`
- Test references: `test/coraplex_test/test_perception.py:1115 (test_detection_in_a_chart_corrects_a_reach_planned_before_it)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:1052 (TurnToAGoalSetOnStart.on_start)`

#### `StatechartNode.on_pause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1813-L1818`](../../../../../cramph/src/cramph/node.py#L1813-L1818) (6 LOC)

```python
def on_pause(self) -> None
```

**Explanation:** Triggered when the node transitions from RUNNING to PAUSED.
> **Warning:** This method is called inside a control loop, make sure it is fast.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `cramph.nodes_for_testing.ChangeStateOnEvents.on_pause`, `cramph.nodes_for_testing.NodeRecordingItsCallbacks.on_pause`, `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.on_pause`
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:134 (LifeCycleChange.run_callback)`, `cramph/src/cramph/compiled_tick.py:132 (LifeCycleChange.run_callback)`

#### `StatechartNode.on_unpause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1820-L1825`](../../../../../cramph/src/cramph/node.py#L1820-L1825) (6 LOC)

```python
def on_unpause(self) -> None
```

**Explanation:** Triggered when the node transitions from PAUSED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.nodes_for_testing.ChangeStateOnEvents.on_unpause`, `cramph.nodes_for_testing.NodeRecordingItsCallbacks.on_unpause`, `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.on_unpause`
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:136 (LifeCycleChange.run_callback)`

#### `StatechartNode.on_end`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1827-L1833`](../../../../../cramph/src/cramph/node.py#L1827-L1833) (7 LOC)

```python
def on_end(self) -> None
```

**Explanation:** Life-cycle callback invoked after a tick settles whenever this node transitions from `RUNNING` or `PAUSED` into any terminal state (`SUCCEEDED`, `FAILED`, or `INTERRUPTED`); inspect `self.life_cycle_state` to determine the specific outcome.

**Contract (Docstring):** Triggered when the node transitions from RUNNING or PAUSED into any terminal
state. Read `life_cycle_state` for the outcome.
> **Warning:** This method is called inside a control loop, make sure it is fast.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.base.Action.on_end`, `cramph.nodes_for_testing.ChangeStateOnEvents.on_end`, `cramph.nodes_for_testing.NodeRecordingItsCallbacks.on_end`, `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.on_end`, `giskardpy.motion_statechart.tasks.collision_avoidance.UpdateTemporaryCollisionRules.on_end`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:197 (Action.on_end)`
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:141 (LifeCycleChange.run_callback)`

#### `StatechartNode.on_reset`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1835-L1840`](../../../../../cramph/src/cramph/node.py#L1835-L1840) (6 LOC)

```python
def on_reset(self) -> None
```

**Explanation:** Life-cycle callback invoked after a tick settles whenever this node transitions from any non-initial state back to `NOT_STARTED`. Overridden by stateful nodes such as `CompositeNodeChoosingItsChild` to deactivate previously chosen children and re-arm child selection.

**Contract (Docstring):** Triggered when the node transitions from any state to NOT_STARTED.
> **Warning:** This method is called inside a control loop, make sure it is fast.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `coraplex.robot_plans.actions.base.Action.on_reset`, `cramph.composites.CompositeNodeChoosingItsChild.on_reset`, `cramph.nodes_for_testing.ChangeStateOnEvents.on_reset`, `cramph.nodes_for_testing.NodeRecordingItsCallbacks.on_reset`, `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.on_reset`, `giskardpy.motion_statechart.ros2_nodes.topics.TopicSubscriberNode.on_reset`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:201 (Action.on_reset)`
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:127 (LifeCycleChange.run_callback)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:1304 (test_a_statement_that_chose_is_grounded_alone_until_its_parallel_is_reset)`

#### `StatechartNode.cleanup`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1842-L1847`](../../../../../cramph/src/cramph/node.py#L1842-L1847) (6 LOC)

```python
def cleanup(self) -> None
```

**Explanation:** Teardown hook called on every node by `Statechart.cleanup_nodes()` when a run finishes (normally, via `CancelStatechart`, or on exception). Overridden by `StatementNode`, `ThreadPayloadMonitor`, and `ThreadedNode` to close generators and stop background threads.

**Contract (Docstring):** Triggered after an EndStatechart or CancelStatechart was triggered.
Place code here to clean up after execution.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 2, tests: 2)
- Overridden by: `coraplex.robot_plans.actions.base.Action.cleanup`, `cramph.composites.StatementNode.cleanup`, `cramph.node.ThreadPayloadMonitor.cleanup`, `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.cleanup`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:209 (Action.cleanup)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:235 (ActionServerTask.cleanup)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:693 (test_thread_payload_monitor_cleanup_stops_worker)`, `test/cramph_test/test_statechart/test_statechart.py:718 (test_thread_payload_monitor_surfaces_compute_exception)`

#### `StatechartNode.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/node.py:L1849-L1850`](../../../../../cramph/src/cramph/node.py#L1849-L1850) (2 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Hashes the node by `hash(self.name)` while `__eq__` compares object identity (`self is other`), allowing nodes to be used as dictionary keys and set elements even before receiving a statechart `index`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StatechartNode.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/node.py:L1852-L1856`](../../../../../cramph/src/cramph/node.py#L1852-L1856) (5 LOC)

```python
def __eq__(self, other: object) -> bool
```

**Explanation:** Checks value/structural equality against another object.

**Parameters:**
- `other`: `object`

**Returns:** `bool` — Whether `other` is this very node, whatever parameters the two share.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StatechartNode.life_cycle_state`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1859-L1863`](../../../../../cramph/src/cramph/node.py#L1859-L1863) (5 LOC)

```python
@property
def life_cycle_state(self) -> LifeCycleValue
```

**Explanation:** Reads and returns the node's current `LifeCycleValue` from `self.statechart.life_cycle_state[self]`. Widely queried across `cramph`, `coraplex`, `giskardpy`, and tests.

**Returns:** `LifeCycleValue` — The current life cycle state of this node.

**Implementation Details:**
- Key calls: `LifeCycleValue`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 7, dynamic: 62, tests: 504)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:364 (SubtreeRebuild._rebuild_running_child)`, `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:268 (ChildSentByClient._is_made_after_a_choice_still_to_take)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:246 (ActionServerTask.align_goal_with_life_cycle)`
- Intra-package callers: `cramph/src/cramph/composites.py:1187 (CompositeNodeChoosingItsChild.failure_reasons_of)`, `cramph/src/cramph/composites.py:1214 (CompositeNodeChoosingItsChild.is_waiting_for_a_child)`, `cramph/src/cramph/composites.py:1217 (CompositeNodeChoosingItsChild.is_waiting_for_a_child)`, `cramph/src/cramph/monitors.py:223 (CountNodeResets.on_tick)`, `cramph/src/cramph/node.py:576 (LifeCycleVariable.resolve)`, `cramph/src/cramph/node.py:731 (LifeCyclePredicateVariable.resolve)` (+1 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:245 (test_an_action_reaching_a_goal_succeeds_once_the_goal_did)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:262 (test_an_action_whose_body_its_owner_decides_succeeds_once_the_body_arrives)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:263 (test_an_action_whose_body_its_owner_decides_succeeds_once_the_body_arrives)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:286 (test_an_action_whose_body_its_owner_decides_waits_while_the_body_is_away)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:307 (test_a_parallel_action_ends_itself_once_all_its_steps_are_at_their_goals)` (+499 more)

#### `StatechartNode.observation_state`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1866-L1870`](../../../../../cramph/src/cramph/node.py#L1866-L1870) (5 LOC)

```python
@property
def observation_state(self) -> float
```

**Explanation:** Read-only property returning `self.statechart.observation_state[self]`.

**Returns:** `float` — The current observation state of this node.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 29, tests: 202)
- Intra-package callers: `cramph/src/cramph/node.py:563 (ObservationVariable.resolve)`
- Test references: `test/cramph_test/test_orm/test_orm.py:183 (TestStatechartSurvivesRoundTrip.test_state_history_is_read_back.history)`, `test/cramph_test/test_orm/test_orm.py:199 (TestStatechartSurvivesRoundTrip.test_current_state_is_the_last_one_recorded)`, `test/cramph_test/test_orm/test_orm.py:198 (TestStatechartSurvivesRoundTrip.test_current_state_is_the_last_one_recorded)`, `test/cramph_test/test_statechart/test_control_structure_node.py:240 (test_a_node_inserted_into_a_parallel_counts_towards_its_observation)`, `test/cramph_test/test_statechart/test_control_structure_node.py:260 (test_a_parallel_can_still_arrive_through_a_node_inserted_after_it_joined)` (+197 more)

#### `StatechartNode.last_observation`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1873-L1881`](../../../../../cramph/src/cramph/node.py#L1873-L1881) (9 LOC)

```python
@property
def last_observation(self) -> LastObservationVariable
```

**Explanation:** Unlike `observation_variable`, which turns unknown on the tick after
this node ended, this keeps the reading the transition that ended it saw, until
the tick after a reset clears it.

**Returns:** `LastObservationVariable` — A variable holding the observation this node took most recently.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 4, tests: 4)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:391 (CompiledTick._create_observation)`, `cramph/src/cramph/composites.py:808 (MonitoredCompositeNode.build_artifacts)`, `cramph/src/cramph/composites.py:1343 (CompositeNodeChoosingItsChild.build_artifacts)`, `cramph/src/cramph/node.py:788 (ObservationPredicateVariable.observation)`, `cramph/src/cramph/nodes_for_testing.py:441 (NodeObservingLastObservation.build_artifacts)`
- Test references: `test/cramph_test/test_statechart/test_monitor_templates.py:95 (observation_for)`, `test/cramph_test/test_statechart/test_monitor_templates.py:92 (observation_for)`, `test/cramph_test/test_statechart/test_statechart.py:314 (TestConditions.test_a_condition_may_not_read_a_trinary_observation)`, `test/cramph_test/test_statechart/test_statechart.py:3591 (TestLifeCyclePredicates.test_a_last_observation_variable_resolves_to_what_its_node_observed_last)`

#### `StatechartNode.last_observation_state`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1884-L1888`](../../../../../cramph/src/cramph/node.py#L1884-L1888) (5 LOC)

```python
@property
def last_observation_state(self) -> ObservationStateValue
```

**Explanation:** Read-only property returning `self.statechart.last_observation_state[self]`.

**Returns:** `ObservationStateValue` — The observation this node took most recently.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 11, tests: 47)
- Intra-package callers: `cramph/src/cramph/node.py:602 (LastObservationVariable.resolve)`
- Test references: `test/coraplex_test/test_plan/test_language.py:391 (test_never_firing_cancel_monitor_leaves_the_motion_alone)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:351 (test_the_node_observes_what_its_latest_child_observed)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:766 (test_the_failure_monitors_of_a_child_stop_once_it_ended)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:434 (test_condition_term_is_colored_when_its_node_name_reads_as_an_operator)`, `test/cramph_test/test_statechart/test_node_removal.py:43 (test_removing_a_node_shrinks_the_state_of_the_statechart)` (+42 more)

#### `StatechartNode.start_time`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1891-L1900`](../../../../../cramph/src/cramph/node.py#L1891-L1900) (10 LOC)

```python
@property
def start_time(self) -> float | None
```

**Explanation:** Computes the elapsed time in seconds at which this node most recently started running, by looking up `get_current_run_ticks_of_node(node=self)` in `state_history` and multiplying `run.start_tick` by `context.require_tick_duration()`. Returns `None` if the node has not started since its last reset.

**Returns:** `float | None` — Seconds since the statechart started at which this node most recently started running, None if it has not started since its last reset.

**Implementation Details:**
- Key calls: `self.statechart.context.require_tick_duration`, `self.statechart.state_history.get_current_run_ticks_of_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 10)
- Polymorphic/dynamic production references: `experiments/src/experiments/querying.py:289 (_q_what_did_you_do)`, `experiments/src/experiments/querying.py:304 (_q_walk_through_in_order)`, `experiments/src/experiments/querying.py:318 (_q_total_duration)`, `experiments/src/experiments/querying.py:316 (_q_total_duration)`, `experiments/src/experiments/querying.py:330 (_q_duration_per_step)`
- Test references: `test/cramph_test/test_statechart/test_growing_a_compiled_statechart.py:180 (test_the_history_of_an_added_node_starts_when_it_joined)`, `test/cramph_test/test_statechart/test_node_run_times.py:44 (test_a_node_that_has_not_started_has_no_run_times)`, `test/cramph_test/test_statechart/test_node_run_times.py:61 (test_a_running_node_has_a_start_time_and_no_end_time)`, `test/cramph_test/test_statechart/test_node_run_times.py:75 (test_pausing_and_unpausing_does_not_change_the_start_time)`, `test/cramph_test/test_statechart/test_node_run_times.py:79 (test_pausing_and_unpausing_does_not_change_the_start_time)` (+5 more)

#### `StatechartNode.end_time`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1903-L1912`](../../../../../cramph/src/cramph/node.py#L1903-L1912) (10 LOC)

```python
@property
def end_time(self) -> float | None
```

**Explanation:** Computes the elapsed time in seconds at which this node most recently ended, multiplying `run.end_tick` from `state_history.get_current_run_ticks_of_node(node=self)` by `context.require_tick_duration()`. Returns `None` if the node has not started or has not yet reached a terminal state.

**Returns:** `float | None` — Seconds since the statechart started at which this node most recently ended, None if it has not started since its last reset or has not ended yet.

**Implementation Details:**
- Key calls: `self.statechart.context.require_tick_duration`, `self.statechart.state_history.get_current_run_ticks_of_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 7)
- Polymorphic/dynamic production references: `experiments/src/experiments/querying.py:318 (_q_total_duration)`, `experiments/src/experiments/querying.py:317 (_q_total_duration)`, `experiments/src/experiments/querying.py:329 (_q_duration_per_step)`, `experiments/src/experiments/querying.py:398 (_q_longest_step)`, `experiments/src/experiments/querying.py:397 (_q_longest_step)`
- Test references: `test/cramph_test/test_statechart/test_node_run_times.py:45 (test_a_node_that_has_not_started_has_no_run_times)`, `test/cramph_test/test_statechart/test_node_run_times.py:62 (test_a_running_node_has_a_start_time_and_no_end_time)`, `test/cramph_test/test_statechart/test_node_run_times.py:80 (test_pausing_and_unpausing_does_not_change_the_start_time)`, `test/cramph_test/test_statechart/test_node_run_times.py:85 (test_pausing_and_unpausing_does_not_change_the_start_time)`, `test/cramph_test/test_statechart/test_node_run_times.py:103 (test_an_ended_node_has_both_a_start_time_and_an_end_time)` (+2 more)

#### `StatechartNode.start_condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1915-L1919`](../../../../../cramph/src/cramph/node.py#L1915-L1919) (5 LOC)

```python
@property
def start_condition(self) -> Scalar
```

**Explanation:** Returns the written symbolic `Scalar` expression of `_start_condition` deciding when this node transitions from `NOT_STARTED` to `RUNNING`.

**Returns:** `Scalar` — The expression deciding when this node transitions from NOT_STARTED to RUNNING.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 14, dynamic: 11, tests: 158)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:279 (PlanExecutor._add_end_of_plan)`, `coraplex/src/coraplex/plans/executors.py:278 (PlanExecutor._add_end_of_plan)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:267 (BenchmarkRobot.teleport_to_configuration)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:614 (StillProgressing.cancel_motion)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:625 (StillProgressing.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:152 (_CancelBecauseCollisionViolated.build)` (+2 more)
- Intra-package callers: `cramph/src/cramph/composites.py:588 (RepeatUntil.expand)`, `cramph/src/cramph/composites.py:618 (RepeatUntil._end_statechart_once_retrying_stops)`, `cramph/src/cramph/composites.py:855 (StartedWhenTrue.wire_monitor)`, `cramph/src/cramph/composites.py:854 (StartedWhenTrue.wire_monitor)`, `cramph/src/cramph/composites.py:947 (CancelledWhenTrue.expand)`, `cramph/src/cramph/failure_handling.py:79 (FailureHandlingNode.__post_init__)` (+8 more)
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:1768 (test_a_trial_keeps_a_start_condition_wired_to_a_node_beside_it)`, `test/coraplex_test/test_plan/test_plan_expansion.py:212 (test_cancel_monitor_ends_the_motion_when_the_monitor_fires)`, `test/cramph_test/test_statechart/test_causal_edges.py:98 (test_a_start_condition_reading_another_node_is_a_control_edge)`, `test/cramph_test/test_statechart/test_causal_edges.py:128 (interrupted_by_a_later_node)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:284 (test_a_node_that_is_not_running_is_not_asked)` (+153 more)

#### `StatechartNode.start_condition[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1922-L1928`](../../../../../cramph/src/cramph/node.py#L1922-L1928) (7 LOC)

```python
@start_condition.setter
def start_condition(self, expression: Scalar) -> None
```

**Explanation:** Validates and updates `_start_condition` via `update_expression` (rejecting self-references, terminal nodes, or non-condition variables) and records the structural change. Raises `NotInStatechartError` if `_start_condition` is unset.

**Parameters:**
- `expression`: `Scalar` — The expression deciding when this node transitions from NOT_STARTED to RUNNING.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._start_condition.update_expression`, `NotInStatechartError`
- Raises: `NotInStatechartError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 14, dynamic: 11, tests: 158)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:279 (PlanExecutor._add_end_of_plan)`, `coraplex/src/coraplex/plans/executors.py:278 (PlanExecutor._add_end_of_plan)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:267 (BenchmarkRobot.teleport_to_configuration)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:614 (StillProgressing.cancel_motion)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:625 (StillProgressing.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:152 (_CancelBecauseCollisionViolated.build)` (+2 more)
- Intra-package callers: `cramph/src/cramph/composites.py:588 (RepeatUntil.expand)`, `cramph/src/cramph/composites.py:618 (RepeatUntil._end_statechart_once_retrying_stops)`, `cramph/src/cramph/composites.py:855 (StartedWhenTrue.wire_monitor)`, `cramph/src/cramph/composites.py:854 (StartedWhenTrue.wire_monitor)`, `cramph/src/cramph/composites.py:947 (CancelledWhenTrue.expand)`, `cramph/src/cramph/failure_handling.py:79 (FailureHandlingNode.__post_init__)` (+8 more)
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:1768 (test_a_trial_keeps_a_start_condition_wired_to_a_node_beside_it)`, `test/coraplex_test/test_plan/test_plan_expansion.py:212 (test_cancel_monitor_ends_the_motion_when_the_monitor_fires)`, `test/cramph_test/test_statechart/test_causal_edges.py:98 (test_a_start_condition_reading_another_node_is_a_control_edge)`, `test/cramph_test/test_statechart/test_causal_edges.py:128 (interrupted_by_a_later_node)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:284 (test_a_node_that_is_not_running_is_not_asked)` (+153 more)

#### `StatechartNode.pause_condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1931-L1935`](../../../../../cramph/src/cramph/node.py#L1931-L1935) (5 LOC)

```python
@property
def pause_condition(self) -> Scalar
```

**Explanation:** Read-only property returning `self._pause_condition.expression`.

**Returns:** `Scalar` — The expression deciding when this node transitions from RUNNING to PAUSED or back.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 32)
- Intra-package callers: `cramph/src/cramph/composites.py:821 (PausedWhileTrue.wire_monitor)`, `cramph/src/cramph/composites.py:819 (PausedWhileTrue.wire_monitor)`, `cramph/src/cramph/composites.py:837 (PausedUntilTrue.wire_monitor)`, `cramph/src/cramph/composites.py:836 (PausedUntilTrue.wire_monitor)`, `cramph/src/cramph/nodes_for_testing.py:347 (CompositeNodeCancellingIfPausedChildResumesAfterItsEnd.expand)`
- Test references: `test/coraplex_test/test_plan/test_plan_expansion.py:137 (test_pause_monitor_pauses_the_children_goal)`, `test/coraplex_test/test_plan/test_plan_expansion.py:161 (test_pause_until_monitor_pauses_the_children_goal)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:268 (test_pause_dependency_may_sit_beside_the_node_reading_it)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:565 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_json_parsing.py:262 (test_start_condition)` (+27 more)

#### `StatechartNode.pause_condition[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1938-L1944`](../../../../../cramph/src/cramph/node.py#L1938-L1944) (7 LOC)

```python
@pause_condition.setter
def pause_condition(self, expression: Scalar) -> None
```

**Explanation:** Setter for property `pause_condition`.

**Parameters:**
- `expression`: `Scalar` — The expression deciding when this node transitions from RUNNING to PAUSED or back.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._pause_condition.update_expression`, `NotInStatechartError`
- Raises: `NotInStatechartError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 32)
- Intra-package callers: `cramph/src/cramph/composites.py:821 (PausedWhileTrue.wire_monitor)`, `cramph/src/cramph/composites.py:819 (PausedWhileTrue.wire_monitor)`, `cramph/src/cramph/composites.py:837 (PausedUntilTrue.wire_monitor)`, `cramph/src/cramph/composites.py:836 (PausedUntilTrue.wire_monitor)`, `cramph/src/cramph/nodes_for_testing.py:347 (CompositeNodeCancellingIfPausedChildResumesAfterItsEnd.expand)`
- Test references: `test/coraplex_test/test_plan/test_plan_expansion.py:137 (test_pause_monitor_pauses_the_children_goal)`, `test/coraplex_test/test_plan/test_plan_expansion.py:161 (test_pause_until_monitor_pauses_the_children_goal)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:268 (test_pause_dependency_may_sit_beside_the_node_reading_it)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:565 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_json_parsing.py:262 (test_start_condition)` (+27 more)

#### `StatechartNode.success_condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1947-L1951`](../../../../../cramph/src/cramph/node.py#L1947-L1951) (5 LOC)

```python
@property
def success_condition(self) -> Scalar
```

**Explanation:** Returns the written symbolic `Scalar` expression of `_success_condition` deciding when this node transitions to `SUCCEEDED` (combined at compile time with `inherent_success_condition` in `effective_condition`).

**Returns:** `Scalar` — The expression deciding when this node ends as SUCCEEDED.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 6, dynamic: 0, tests: 59)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:263 (InsertCylinder.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:264 (InsertCylinder.expand)`
- Intra-package callers: `cramph/src/cramph/composites.py:1262 (CompositeNodeChoosingItsChild.adopt_chosen_child)`, `cramph/src/cramph/node.py:2941 (CompositeNode._succeed_at_its_goal)`, `cramph/src/cramph/nodes_for_testing.py:163 (CompositeNodeWithChainedChildren.expand)`, `cramph/src/cramph/nodes_for_testing.py:289 (CompositeNodeWithChildSucceedingBeforeItStarts.expand)`, `cramph/src/cramph/nodes_for_testing.py:652 (CompositeNodeWithChildSucceedingOnItsOwn.expand)`, `cramph/src/cramph/nodes_for_testing.py:904 (CompositeNodeObservingItsSecondChildRun.expand)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:380 (test_one_arrow_is_drawn_per_dependency)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:566 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_json_parsing.py:232 (test_structure_copy_conditions_read_the_copied_nodes)`, `test/cramph_test/test_statechart/test_json_parsing.py:260 (test_start_condition)`, `test/cramph_test/test_statechart/test_json_parsing.py:519 (test_conditions_of_goal_children_survive_json_round_trip)` (+54 more)

#### `StatechartNode.success_condition[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1954-L1960`](../../../../../cramph/src/cramph/node.py#L1954-L1960) (7 LOC)

```python
@success_condition.setter
def success_condition(self, expression: Scalar) -> None
```

**Explanation:** Validates and updates `_success_condition` via `update_expression` and records the condition change in `_structure_change_recorder`.

**Parameters:**
- `expression`: `Scalar` — The expression deciding when this node ends as SUCCEEDED.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._success_condition.update_expression`, `NotInStatechartError`
- Raises: `NotInStatechartError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 6, dynamic: 0, tests: 59)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:263 (InsertCylinder.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:264 (InsertCylinder.expand)`
- Intra-package callers: `cramph/src/cramph/composites.py:1262 (CompositeNodeChoosingItsChild.adopt_chosen_child)`, `cramph/src/cramph/node.py:2941 (CompositeNode._succeed_at_its_goal)`, `cramph/src/cramph/nodes_for_testing.py:163 (CompositeNodeWithChainedChildren.expand)`, `cramph/src/cramph/nodes_for_testing.py:289 (CompositeNodeWithChildSucceedingBeforeItStarts.expand)`, `cramph/src/cramph/nodes_for_testing.py:652 (CompositeNodeWithChildSucceedingOnItsOwn.expand)`, `cramph/src/cramph/nodes_for_testing.py:904 (CompositeNodeObservingItsSecondChildRun.expand)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:380 (test_one_arrow_is_drawn_per_dependency)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:566 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_json_parsing.py:232 (test_structure_copy_conditions_read_the_copied_nodes)`, `test/cramph_test/test_statechart/test_json_parsing.py:260 (test_start_condition)`, `test/cramph_test/test_statechart/test_json_parsing.py:519 (test_conditions_of_goal_children_survive_json_round_trip)` (+54 more)

#### `StatechartNode.interrupt_condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1963-L1967`](../../../../../cramph/src/cramph/node.py#L1963-L1967) (5 LOC)

```python
@property
def interrupt_condition(self) -> Scalar
```

**Explanation:** Read-only property returning `self._interrupt_condition.expression`.

**Returns:** `Scalar` — The expression deciding when this node ends as INTERRUPTED.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 21)
- Intra-package callers: `cramph/src/cramph/composites.py:590 (RepeatUntil.expand)`, `cramph/src/cramph/composites.py:877 (StoppedWhenTrue.wire_monitor)`, `cramph/src/cramph/composites.py:876 (StoppedWhenTrue.wire_monitor)`, `cramph/src/cramph/nodes_for_testing.py:596 (CompositeNodeWithChildInterruptedBySibling.expand)`
- Test references: `test/coraplex_test/test_plan/test_plan_expansion.py:186 (test_cancel_monitor_ends_the_children_goal)`, `test/cramph_test/test_statechart/test_causal_edges.py:129 (interrupted_by_a_later_node)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:568 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_settling_within_a_tick.py:462 (TestLifeCycleCallbacks.test_a_cancel_statechart_lets_the_tick_it_starts_in_complete)`, `test/cramph_test/test_statechart/test_statechart.py:757 (TestStatechartLogic.test_transition_triggers)` (+16 more)

#### `StatechartNode.interrupt_condition[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1970-L1978`](../../../../../cramph/src/cramph/node.py#L1970-L1978) (9 LOC)

```python
@interrupt_condition.setter
def interrupt_condition(self, expression: Scalar) -> None
```

**Explanation:** Setter for property `interrupt_condition`.

**Parameters:**
- `expression`: `Scalar` — The expression deciding when this node ends as INTERRUPTED.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._interrupt_condition.update_expression`, `NotInStatechartError`
- Raises: `NotInStatechartError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 21)
- Intra-package callers: `cramph/src/cramph/composites.py:590 (RepeatUntil.expand)`, `cramph/src/cramph/composites.py:877 (StoppedWhenTrue.wire_monitor)`, `cramph/src/cramph/composites.py:876 (StoppedWhenTrue.wire_monitor)`, `cramph/src/cramph/nodes_for_testing.py:596 (CompositeNodeWithChildInterruptedBySibling.expand)`
- Test references: `test/coraplex_test/test_plan/test_plan_expansion.py:186 (test_cancel_monitor_ends_the_children_goal)`, `test/cramph_test/test_statechart/test_causal_edges.py:129 (interrupted_by_a_later_node)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:568 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_settling_within_a_tick.py:462 (TestLifeCycleCallbacks.test_a_cancel_statechart_lets_the_tick_it_starts_in_complete)`, `test/cramph_test/test_statechart/test_statechart.py:757 (TestStatechartLogic.test_transition_triggers)` (+16 more)

#### `StatechartNode.reset_condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1981-L1985`](../../../../../cramph/src/cramph/node.py#L1981-L1985) (5 LOC)

```python
@property
def reset_condition(self) -> Scalar
```

**Explanation:** Returns the written symbolic `Scalar` expression of `_reset_condition` deciding when this node transitions back to `NOT_STARTED`.

**Returns:** `Scalar` — The expression deciding when this node transitions to NOT_STARTED.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 32)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:628 (StillProgressing.expand)`
- Intra-package callers: `cramph/src/cramph/composites.py:589 (RepeatUntil.expand)`, `cramph/src/cramph/failure_handling.py:80 (FailureHandlingNode.__post_init__)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:617 (test_a_reset_action_takes_its_collision_allowances_out)`, `test/cramph_test/test_statechart/test_function_call.py:255 (test_the_outcome_of_a_superseded_call_is_discarded)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:303 (test_merged_arrow_keeps_the_largest_distance_its_conditions_ask_for)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:322 (test_reset_dependency_points_at_the_node_reading_it)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:381 (test_one_arrow_is_drawn_per_dependency)` (+27 more)

#### `StatechartNode.reset_condition[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L1988-L1994`](../../../../../cramph/src/cramph/node.py#L1988-L1994) (7 LOC)

```python
@reset_condition.setter
def reset_condition(self, expression: Scalar) -> None
```

**Explanation:** Validates and updates `_reset_condition` via `update_expression` and records the condition change in `_structure_change_recorder`.

**Parameters:**
- `expression`: `Scalar` — The expression deciding when this node transitions to NOT_STARTED.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._reset_condition.update_expression`, `NotInStatechartError`
- Raises: `NotInStatechartError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 32)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:628 (StillProgressing.expand)`
- Intra-package callers: `cramph/src/cramph/composites.py:589 (RepeatUntil.expand)`, `cramph/src/cramph/failure_handling.py:80 (FailureHandlingNode.__post_init__)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:617 (test_a_reset_action_takes_its_collision_allowances_out)`, `test/cramph_test/test_statechart/test_function_call.py:255 (test_the_outcome_of_a_superseded_call_is_discarded)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:303 (test_merged_arrow_keeps_the_largest_distance_its_conditions_ask_for)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:322 (test_reset_dependency_points_at_the_node_reading_it)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:381 (test_one_arrow_is_drawn_per_dependency)` (+27 more)

#### `StatechartNode.fail_condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L1997-L2001`](../../../../../cramph/src/cramph/node.py#L1997-L2001) (5 LOC)

```python
@property
def fail_condition(self) -> Scalar
```

**Explanation:** Read-only property returning `self._fail_condition.expression`.

**Returns:** `Scalar` — The expression by which this node declares that it cannot continue.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 32)
- Intra-package callers: `cramph/src/cramph/composites.py:1299 (CompositeNodeChoosingItsChild.give_up_on_child_when)`, `cramph/src/cramph/composites.py:1298 (CompositeNodeChoosingItsChild.give_up_on_child_when)`, `cramph/src/cramph/nodes_for_testing.py:525 (NodeDeclaringItsOwnFailure.expand)`, `cramph/src/cramph/nodes_for_testing.py:624 (CompositeNodeWithChildFailingOnItsOwn.expand)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:410 (test_a_task_failed_by_a_condition_is_blamed_on_what_its_condition_read)`, `test/cramph_test/test_statechart/test_expansion_on_add.py:184 (test_a_parallel_keeps_failing_on_its_children_after_its_fail_condition_is_set)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:567 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_monitor_templates.py:291 (test_a_template_whose_monitored_node_failed_observing_true_fails_its_sequence)`, `test/cramph_test/test_statechart/test_node_run_times.py:94 (test_an_ended_node_has_both_a_start_time_and_an_end_time)` (+27 more)

#### `StatechartNode.fail_condition[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2004-L2011`](../../../../../cramph/src/cramph/node.py#L2004-L2011) (8 LOC)

```python
@fail_condition.setter
def fail_condition(self, expression: Scalar) -> None
```

**Explanation:** Setter for property `fail_condition`.

**Parameters:**
- `expression`: `Scalar` — The expression by which this node declares that it cannot continue.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._fail_condition.update_expression`, `NotInStatechartError`
- Raises: `NotInStatechartError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 32)
- Intra-package callers: `cramph/src/cramph/composites.py:1299 (CompositeNodeChoosingItsChild.give_up_on_child_when)`, `cramph/src/cramph/composites.py:1298 (CompositeNodeChoosingItsChild.give_up_on_child_when)`, `cramph/src/cramph/nodes_for_testing.py:525 (NodeDeclaringItsOwnFailure.expand)`, `cramph/src/cramph/nodes_for_testing.py:624 (CompositeNodeWithChildFailingOnItsOwn.expand)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:410 (test_a_task_failed_by_a_condition_is_blamed_on_what_its_condition_read)`, `test/cramph_test/test_statechart/test_expansion_on_add.py:184 (test_a_parallel_keeps_failing_on_its_children_after_its_fail_condition_is_set)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:567 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_monitor_templates.py:291 (test_a_template_whose_monitored_node_failed_observing_true_fails_its_sequence)`, `test/cramph_test/test_statechart/test_node_run_times.py:94 (test_an_ended_node_has_both_a_start_time_and_an_end_time)` (+27 more)

#### `StatechartNode.can_fail_on_its_own`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2014-L2024`](../../../../../cramph/src/cramph/node.py#L2014-L2024) (11 LOC)

```python
@property
def can_fail_on_its_own(self) -> bool
```

**Explanation:** Whether this node has a way to fail, written as its `fail_condition` or
brought by itself as its `inherent_fail_condition`.

> **Note:** Complete only once every goal of the statechart has expanded,
    because a template may write a fail condition while expanding.

**Returns:** `bool` — Returns `not self.effective_condition(transition_kind=TransitionKind.FAIL).is_constant_false()`.

**Implementation Details:**
- Key calls: `self.effective_condition(transition_kind=TransitionKind.FAIL).is_constant_false`, `self.effective_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.composites.CompositeNodeChoosingItsChild.can_fail_on_its_own`
- Intra-package callers: `cramph/src/cramph/composites.py:108 (CompositeNodeEndingItsChildren._check_child_can_fail)`

#### `StatechartNode.inherent_success_condition`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2028-L2032`](../../../../../cramph/src/cramph/node.py#L2028-L2032) (5 LOC)

```python
@property
@abstractmethod
def inherent_success_condition(self) -> Scalar
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Scalar` — The expression by which this node succeeds whatever is written as its `success_condition`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.base.ParallelAction.inherent_success_condition`, `coraplex.robot_plans.actions.core.pick_up.FixateObjectAction.inherent_success_condition`, `cramph.node.EndedByOwner.inherent_success_condition`, `cramph.node.SucceedsOnObservingTrue.inherent_success_condition`
- Intra-package callers: `cramph/src/cramph/node.py:2040 (StatechartNode.decides_its_own_success)`, `cramph/src/cramph/node.py:2060 (StatechartNode.effective_condition)`

#### `StatechartNode.decides_its_own_success`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2035-L2040`](../../../../../cramph/src/cramph/node.py#L2035-L2040) (6 LOC)

```python
@property
def decides_its_own_success(self) -> bool
```

**Explanation:** Whether this node succeeds without anything written as its
`success_condition`.

**Returns:** `bool` — Returns `not self.inherent_success_condition.is_constant_false()`.

**Implementation Details:**
- Key calls: `self.inherent_success_condition.is_constant_false`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2939 (CompositeNode._succeed_at_its_goal)`

#### `StatechartNode.inherent_fail_condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2043-L2048`](../../../../../cramph/src/cramph/node.py#L2043-L2048) (6 LOC)

```python
@property
def inherent_fail_condition(self) -> Scalar
```

**Explanation:** Read-only property returning `Scalar.const_false()`.

**Returns:** `Scalar` — The expression by which this node fails whatever is written as its `fail_condition`.

**Implementation Details:**
- Key calls: `Scalar.const_false`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `cramph.composites.Parallel.inherent_fail_condition`, `cramph.composites.MonitoredCompositeNode.inherent_fail_condition`, `cramph.composites.CompositeNodeChoosingItsChild.inherent_fail_condition`, `cramph.node.FailsOnObservingFalse.inherent_fail_condition`
- Intra-package callers: `cramph/src/cramph/composites.py:475 (Parallel.inherent_fail_condition)`, `cramph/src/cramph/composites.py:793 (MonitoredCompositeNode.inherent_fail_condition)`, `cramph/src/cramph/composites.py:1134 (CompositeNodeChoosingItsChild.inherent_fail_condition)`, `cramph/src/cramph/node.py:2062 (StatechartNode.effective_condition)`

#### `StatechartNode.effective_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2050-L2067`](../../../../../cramph/src/cramph/node.py#L2050-L2067) (18 LOC)

```python
def effective_condition(self, *, transition_kind: TransitionKind) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `transition_kind`: `TransitionKind` — The kind of transition whose condition to get.

**Returns:** `Scalar` — The expression deciding when that transition happens: the written condition, see `get_condition`, or for succeeding and failing either that or the inherent one.

**Implementation Details:**
- Key calls: `sm.logic_or`, `inherent_condition.is_constant_false`, `self.get_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1528 (StatechartNode._create_end_cases)`, `cramph/src/cramph/node.py:2022 (StatechartNode.can_fail_on_its_own)`, `cramph/src/cramph/node.py:2149 (StatechartNode.effective_conditions)`, `cramph/src/cramph/node.py:2944 (CompositeNode._succeed_at_its_goal)`

#### `StatechartNode.life_cycle_predicate_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2069-L2080`](../../../../../cramph/src/cramph/node.py#L2069-L2080) (12 LOC)

```python
def life_cycle_predicate_expression(self, *, predicate: LifeCyclePredicate) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `predicate`: `LifeCyclePredicate` — The test to read.

**Returns:** `Scalar` — The truth table of `predicate` over `life_cycle_variable`.

**Implementation Details:**
- Key calls: `predicate.expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/compiled_tick.py:378 (CompiledTick._create_observation)`, `cramph/src/cramph/compiled_tick.py:375 (CompiledTick._create_observation)`, `cramph/src/cramph/node.py:750 (LifeCyclePredicateVariable.expression)`, `cramph/src/cramph/node.py:1500 (StatechartNode.create_life_cycle_forced_by_parent)`, `cramph/src/cramph/node.py:1490 (StatechartNode.create_life_cycle_forced_by_parent)`, `cramph/src/cramph/node.py:1487 (StatechartNode.create_life_cycle_forced_by_parent)` (+2 more)

#### `StatechartNode._life_cycle_predicate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2082-L2104`](../../../../../cramph/src/cramph/node.py#L2082-L2104) (23 LOC)

```python
def _life_cycle_predicate(self, *, predicate: LifeCyclePredicate) -> LifeCyclePredicateVariable
```

**Explanation:** Hands out the variable for one test on this node's life cycle state, creating it
on first use so an unused predicate costs nothing.

**Parameters:**
- `predicate`: `LifeCyclePredicate` — The test to read.

**Returns:** `LifeCyclePredicateVariable` — The variable holding that test's value for this node.

**Implementation Details:**
- Key calls: `LifeCyclePredicateVariable`, `str`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/node.py:735 (LifeCyclePredicateVariable.for_node)`, `cramph/src/cramph/node.py:2116 (StatechartNode.condition_variables)`, `cramph/src/cramph/node.py:2217 (StatechartNode.is_not_started)`, `cramph/src/cramph/node.py:2224 (StatechartNode.is_running)`, `cramph/src/cramph/node.py:2231 (StatechartNode.is_paused)`, `cramph/src/cramph/node.py:2238 (StatechartNode.is_terminated)` (+3 more)
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:559 (test_every_predicate_survives_json_round_trip)`

#### `StatechartNode.condition_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2107-L2123`](../../../../../cramph/src/cramph/node.py#L2107-L2123) (17 LOC)

```python
@property
def condition_variables(self) -> list[DerivedConditionVariable]
```

**Explanation:** Creates the variables not handed out yet, so that a condition read from a string
can refer to any of them.

**Returns:** `list[DerivedConditionVariable]` — Every life cycle predicate and every observation predicate of this node.

**Implementation Details:**
- Key calls: `self._life_cycle_predicate`, `self._observation_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/node.py:864 (ConditionVariableReference.resolve)`

#### `StatechartNode.conditions`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2126-L2137`](../../../../../cramph/src/cramph/node.py#L2126-L2137) (12 LOC)

```python
@property
def conditions(self) -> list[TransitionCondition]
```

**Explanation:** Returns all six written `TransitionCondition` objects on this node in fixed order: `[start, pause, success, fail, interrupt, reset]`. Used by `ConditionEdges`, serialization, and graphviz plotters.

**Returns:** `list[TransitionCondition]` — Every transition condition of this node, as written.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 5, tests: 18)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:348 (FailureDiagnoser.edges_from_conditions_that_ended)`
- Intra-package callers: `cramph/src/cramph/node.py:2146 (StatechartNode.effective_conditions)`
- Test references: `test/cramph_test/test_statechart/test_causal_edges.py:166 (test_a_condition_held_only_at_the_ticks_its_nodes_made_it_true)`, `test/cramph_test/test_statechart/test_extending_from_json.py:72 (test_only_the_conditions_of_the_sent_nodes_are_sent)`, `test/cramph_test/test_statechart/test_json_parsing.py:97 (test_ending_condition_round_trip)`, `test/cramph_test/test_statechart/test_json_parsing.py:179 (test_structure_copy_keeps_every_condition)`, `test/cramph_test/test_statechart/test_json_parsing.py:178 (test_structure_copy_keeps_every_condition)` (+13 more)

#### `StatechartNode.effective_conditions`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2140-L2155`](../../../../../cramph/src/cramph/node.py#L2140-L2155) (16 LOC)

```python
@property
def effective_conditions(self) -> list[TransitionCondition]
```

**Explanation:** Read-only property returning `conditions`.

**Returns:** `list[TransitionCondition]` — Every transition condition of this node as it takes effect, see `effective_condition`, in the order of `conditions`.

**Implementation Details:**
- Key calls: `TransitionCondition`, `condition.update_expression`, `self.effective_condition`, `conditions.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:249 (StatechartGraphviz._build_condition_block)`

#### `StatechartNode._observation_predicate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2157-L2179`](../../../../../cramph/src/cramph/node.py#L2157-L2179) (23 LOC)

```python
def _observation_predicate(self, *, predicate: ObservationPredicate) -> ObservationPredicateVariable
```

**Explanation:** Hands out the variable for one test on this node's observations, creating it on
first use so an unused predicate costs nothing.

**Parameters:**
- `predicate`: `ObservationPredicate` — The test to read.

**Returns:** `ObservationPredicateVariable` — The variable holding that test's value for this node.

**Implementation Details:**
- Key calls: `ObservationPredicateVariable`, `str`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/node.py:796 (ObservationPredicateVariable.for_node)`, `cramph/src/cramph/node.py:2120 (StatechartNode.condition_variables)`, `cramph/src/cramph/node.py:2187 (StatechartNode.observes_true)`, `cramph/src/cramph/node.py:2195 (StatechartNode.observes_false)`, `cramph/src/cramph/node.py:2208 (StatechartNode.last_observed_true)`
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:561 (test_every_predicate_survives_json_round_trip)`

#### `StatechartNode.observes_true`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2182-L2187`](../../../../../cramph/src/cramph/node.py#L2182-L2187) (6 LOC)

```python
@property
def observes_true(self) -> ObservationPredicateVariable
```

**Explanation:** Lazily creates and returns the `ObservationPredicateVariable` for `ObservationPredicate.OBSERVES_TRUE`, which is `True` only while this node's current observation is `TRUE` (and `False` when `FALSE`, `UNKNOWN`, or not running). One of the primary condition-wiring primitives across CRAM.

**Returns:** `ObservationPredicateVariable` — True while this node observes True, false while it observes anything else or is not running.

**Implementation Details:**
- Key calls: `self._observation_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 23, dynamic: 3, tests: 241)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:332 (ParallelAction.inherent_success_condition)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:256 (BenchmarkRobot.teleport_to_configuration)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:672 (StillProgressing.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:707 (Stalled.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:258 (InsertCylinder.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:261 (InsertCylinder.expand)`
- Intra-package callers: `cramph/src/cramph/composites.py:820 (PausedWhileTrue.wire_monitor)`, `cramph/src/cramph/composites.py:838 (PausedUntilTrue.wire_monitor)`, `cramph/src/cramph/composites.py:856 (StartedWhenTrue.wire_monitor)`, `cramph/src/cramph/composites.py:914 (StoppedWhenTrue._monitored_node_observing_true_or_succeeded)`, `cramph/src/cramph/node.py:2494 (SucceedsOnObservingTrue.inherent_success_condition)`, `cramph/src/cramph/node.py:2942 (CompositeNode._succeed_at_its_goal)` (+17 more)
- Test references: `test/coraplex_test/test_plan/test_plan_expansion.py:138 (test_pause_monitor_pauses_the_children_goal)`, `test/coraplex_test/test_plan/test_plan_expansion.py:162 (test_pause_until_monitor_pauses_the_children_goal)`, `test/cramph_test/test_statechart/test_causal_edges.py:98 (test_a_start_condition_reading_another_node_is_a_control_edge)`, `test/cramph_test/test_statechart/test_causal_edges.py:128 (interrupted_by_a_later_node)`, `test/cramph_test/test_statechart/test_causal_edges.py:129 (interrupted_by_a_later_node)` (+236 more)

#### `StatechartNode.observes_false`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2190-L2197`](../../../../../cramph/src/cramph/node.py#L2190-L2197) (8 LOC)

```python
@property
def observes_false(self) -> ObservationPredicateVariable
```

**Explanation:** Lazily creates and returns the `ObservationPredicateVariable` for `ObservationPredicate.OBSERVES_FALSE`, evaluating to `True` only while this node's current observation is `FALSE`.

**Returns:** `ObservationPredicateVariable` — True while this node observes False, false while it observes anything else or is not running.

**Implementation Details:**
- Key calls: `self._observation_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 2, tests: 14)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:614 (StillProgressing.cancel_motion)`
- Intra-package callers: `cramph/src/cramph/node.py:2506 (FailsOnObservingFalse.inherent_fail_condition)`, `cramph/src/cramph/node.py:3188 (EndStatechart.when_false)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:410 (test_a_task_failed_by_a_condition_is_blamed_on_what_its_condition_read)`, `test/cramph_test/test_statechart/test_function_call.py:254 (test_the_outcome_of_a_superseded_call_is_discarded)`, `test/cramph_test/test_statechart/test_json_parsing.py:70 (test_trinary_transition)`, `test/cramph_test/test_statechart/test_statechart.py:748 (TestStatechartLogic.test_transition_triggers)`, `test/cramph_test/test_statechart/test_statechart.py:747 (TestStatechartLogic.test_transition_triggers)` (+9 more)

#### `StatechartNode.last_observed_true`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2200-L2210`](../../../../../cramph/src/cramph/node.py#L2200-L2210) (11 LOC)

```python
@property
def last_observed_true(self) -> ObservationPredicateVariable
```

**Explanation:** Unlike `observes_true`, this keeps its answer once this node has ended,
until the tick after a reset.

**Returns:** `ObservationPredicateVariable` — True if the observation this node took most recently is True, false otherwise.

**Implementation Details:**
- Key calls: `self._observation_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 22)
- Intra-package callers: `cramph/src/cramph/composites.py:605 (RepeatUntil._retrying_stopped)`, `cramph/src/cramph/composites.py:878 (StoppedWhenTrue.wire_monitor)`, `cramph/src/cramph/composites.py:897 (StoppedWhenTrue.build_artifacts)`, `cramph/src/cramph/composites.py:947 (CancelledWhenTrue.expand)`
- Test references: `test/coraplex_test/test_plan/test_plan_expansion.py:185 (test_cancel_monitor_ends_the_children_goal)`, `test/coraplex_test/test_plan/test_plan_expansion.py:212 (test_cancel_monitor_ends_the_motion_when_the_monitor_fires)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:268 (test_pause_dependency_may_sit_beside_the_node_reading_it)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:282 (test_start_dependency_is_drawn_a_row_above_the_node_reading_it)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:302 (test_merged_arrow_keeps_the_largest_distance_its_conditions_ask_for)` (+17 more)

#### `StatechartNode.is_not_started`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2213-L2217`](../../../../../cramph/src/cramph/node.py#L2213-L2217) (5 LOC)

```python
@property
def is_not_started(self) -> LifeCyclePredicateVariable
```

**Explanation:** Read-only property returning `self._life_cycle_predicate(predicate=LifeCyclePredicate.IS_NOT_STARTED)`.

**Returns:** `LifeCyclePredicateVariable` — True while this node has not started, false otherwise.

**Implementation Details:**
- Key calls: `self._life_cycle_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/failure_handling.py:80 (FailureHandlingNode.__post_init__)`

#### `StatechartNode.is_running`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L2220-L2224`](../../../../../cramph/src/cramph/node.py#L2220-L2224) (5 LOC)

```python
@property
def is_running(self) -> LifeCyclePredicateVariable
```

**Explanation:** Read-only property returning `self._life_cycle_predicate(predicate=LifeCyclePredicate.IS_RUNNING)`.

**Returns:** `LifeCyclePredicateVariable` — True while this node is running, false otherwise.

**Implementation Details:**
- Key calls: `self._life_cycle_predicate`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (10 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:617 (test_a_reset_action_takes_its_collision_allowances_out)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:569 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_node_run_times.py:71 (test_pausing_and_unpausing_does_not_change_the_start_time)`, `test/cramph_test/test_statechart/test_node_run_times.py:72 (test_pausing_and_unpausing_does_not_change_the_start_time)`, `test/cramph_test/test_statechart/test_settling_within_a_tick.py:587 (TestLifeCycleCallbacks.test_nodes_pausing_each_other_alternate_once_per_tick)` (+5 more)

#### `StatechartNode.is_paused`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L2227-L2231`](../../../../../cramph/src/cramph/node.py#L2227-L2231) (5 LOC)

```python
@property
def is_paused(self) -> LifeCyclePredicateVariable
```

**Explanation:** Read-only property returning `self._life_cycle_predicate(predicate=LifeCyclePredicate.IS_PAUSED)`.

**Returns:** `LifeCyclePredicateVariable` — True while this node is paused, false otherwise.

**Implementation Details:**
- Key calls: `self._life_cycle_predicate`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:568 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_settling_within_a_tick.py:558 (TestLifeCycleCallbacks.test_a_child_forced_through_pause_end_and_reset_runs_each_callback_once)`

#### `StatechartNode.is_terminated`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2234-L2238`](../../../../../cramph/src/cramph/node.py#L2234-L2238) (5 LOC)

```python
@property
def is_terminated(self) -> LifeCyclePredicateVariable
```

**Explanation:** Read-only property returning `self._life_cycle_predicate(predicate=LifeCyclePredicate.IS_TERMINATED)`.

**Returns:** `LifeCyclePredicateVariable` — True once this node has ended, whatever its outcome, false before that.

**Implementation Details:**
- Key calls: `self._life_cycle_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/composites.py:1303 (CompositeNodeChoosingItsChild.give_up_on_child_when)`, `cramph/src/cramph/failure_handling.py:155 (HandledOnFailure.build_artifacts)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:3442 (TestLifeCyclePredicates.test_a_negated_outcome_predicate_fires_for_an_interrupted_node)`

#### `StatechartNode.is_succeeded`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2241-L2245`](../../../../../cramph/src/cramph/node.py#L2241-L2245) (5 LOC)

```python
@property
def is_succeeded(self) -> LifeCyclePredicateVariable
```

**Explanation:** Lazily creates and returns the `LifeCyclePredicateVariable` for `LifeCyclePredicate.IS_SUCCEEDED`, which is `True` once this node has terminated in `LifeCycleValue.SUCCEEDED` and persists across ticks until reset.

**Returns:** `LifeCyclePredicateVariable` — True once this node ended by succeeding, false otherwise.

**Implementation Details:**
- Key calls: `self._life_cycle_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 8, dynamic: 3, tests: 49)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:268 (GoalAction.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:430 (DrivenBaseGoal.build_artifacts)`
- Intra-package callers: `cramph/src/cramph/composites.py:388 (Sequence._start_condition_after)`, `cramph/src/cramph/composites.py:631 (RepeatUntil.build_artifacts)`, `cramph/src/cramph/composites.py:917 (StoppedWhenTrue._monitored_node_observing_true_or_succeeded)`, `cramph/src/cramph/composites.py:1262 (CompositeNodeChoosingItsChild.adopt_chosen_child)`, `cramph/src/cramph/failure_handling.py:151 (HandledOnFailure.build_artifacts)`, `cramph/src/cramph/node.py:3125 (TerminalNode._observing_true_or_succeeded)` (+2 more)
- Test references: `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:305 (test_choosing_keeps_the_state_and_history_of_the_nodes_already_there)`, `test/cramph_test/test_statechart/test_expansion_on_add.py:73 (test_a_composite_node_expands_when_it_joins_a_statechart)`, `test/cramph_test/test_statechart/test_expansion_on_add.py:97 (test_a_control_structure_node_expanding_on_its_own_adopts_the_nodes_it_was_handed)`, `test/cramph_test/test_statechart/test_expansion_on_add.py:121 (test_a_node_handed_to_a_joined_composite_node_joins_right_away)`, `test/cramph_test/test_statechart/test_extending_from_json.py:40 (_two_node_statechart)` (+44 more)

#### `StatechartNode.is_failed`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2248-L2252`](../../../../../cramph/src/cramph/node.py#L2248-L2252) (5 LOC)

```python
@property
def is_failed(self) -> LifeCyclePredicateVariable
```

**Explanation:** Read-only property returning `self._life_cycle_predicate(predicate=LifeCyclePredicate.IS_FAILED)`.

**Returns:** `LifeCyclePredicateVariable` — True once this node ended by failing, false otherwise.

**Implementation Details:**
- Key calls: `self._life_cycle_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 16)
- Intra-package callers: `cramph/src/cramph/composites.py:589 (RepeatUntil.expand)`, `cramph/src/cramph/failure_handling.py:79 (FailureHandlingNode.__post_init__)`, `cramph/src/cramph/failure_handling.py:154 (HandledOnFailure.build_artifacts)`, `cramph/src/cramph/node.py:2282 (StatechartNode.is_failed_or_interrupted)`, `cramph/src/cramph/node.py:3170 (EndStatechart.when_failed)`, `cramph/src/cramph/node.py:3325 (CancelStatechart.when_failed)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:1768 (test_a_trial_keeps_a_start_condition_wired_to_a_node_beside_it)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:566 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_node_rebuild.py:260 (test_a_condition_reads_a_node_without_counterpart_as_it_is_now)`, `test/cramph_test/test_statechart/test_node_run_times.py:113 (test_resetting_and_restarting_reports_only_the_new_run)`, `test/cramph_test/test_statechart/test_settling_within_a_tick.py:509 (TestLifeCycleCallbacks.test_a_node_that_restarts_after_failing_takes_one_step_per_tick)` (+11 more)

#### `StatechartNode.is_interrupted`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2255-L2260`](../../../../../cramph/src/cramph/node.py#L2255-L2260) (6 LOC)

```python
@property
def is_interrupted(self) -> LifeCyclePredicateVariable
```

**Explanation:** Read-only property returning `self._life_cycle_predicate(predicate=LifeCyclePredicate.IS_INTERRUPTED)`.

**Returns:** `LifeCyclePredicateVariable` — True once this node ended because its interrupt condition held or an ancestor ended, false otherwise.

**Implementation Details:**
- Key calls: `self._life_cycle_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/node.py:2282 (StatechartNode.is_failed_or_interrupted)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:567 (test_conditions_are_grayed_out_when_not_triggerable)`, `test/cramph_test/test_statechart/test_statechart.py:3647 (TestIsFailedOrInterrupted._answer)`

#### `StatechartNode.is_failed_or_interrupted`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2263-L2282`](../../../../../cramph/src/cramph/node.py#L2263-L2282) (20 LOC)

```python
@property
def is_failed_or_interrupted(self) -> sm.Scalar
```

**Explanation:** Returns the symbolic disjunction `sm.logic_or(self.is_failed, self.is_interrupted)`, evaluating to `True` whenever this node ended without succeeding (either `FAILED` or `INTERRUPTED`) and `False` while active or `SUCCEEDED`. Used by `Sequence`, `Parallel`, `TryAll`, `TryInOrder`, and `MonitoredCompositeNode`.

**Contract (Docstring):** Whether this node ended any way but by succeeding. A node that was interrupted is
of no more use than one that failed.

> **Note:** This is not a `cramph.data_types.LifeCyclePredicate`
    but the disjunction of `is_failed` and `is_interrupted`.

================  =====
life cycle state  this
================  =====
before it ends    false
succeeded         false
failed            true
interrupted       true
================  =====

**Returns:** `sm.Scalar` — True once this node ended without succeeding, false before that.

**Implementation Details:**
- Key calls: `sm.logic_or`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 6, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:269 (GoalAction.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:431 (DrivenBaseGoal.build_artifacts)`
- Intra-package callers: `cramph/src/cramph/composites.py:711 (TryInOrder._start_condition_after)`, `cramph/src/cramph/composites.py:794 (MonitoredCompositeNode.inherent_fail_condition)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:3646 (TestIsFailedOrInterrupted._answer)`

#### `StatechartNode.formatted_name`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cramph/src/cramph/node.py:L2284-L2311`](../../../../../cramph/src/cramph/node.py#L2284-L2311) (28 LOC)

```python
def formatted_name(self, *, quoted: bool=False) -> str
```

**Explanation:** Formats a multi-line human-readable block combining `_wrap_text(self.name)` (up to 4 lines of 25 chars) with all six written transition conditions, optionally wrapped in double quotes when `quoted=True`. Currently unreferenced in production code (superseded by rich HTML labels in `plotters/graphviz.py`).

**Contract (Docstring):** Renders the name of this node together with all of its transition conditions.

**Parameters:**
- `quoted`: `bool` = `False` — Whether to wrap the result in double quotes.

**Returns:** `str` — The multi line representation of this node.

**Implementation Details:**
- Key calls: `str`, `self._wrap_text`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StatechartNode._wrap_text`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2314-L2335`](../../../../../cramph/src/cramph/node.py#L2314-L2335) (22 LOC)

```python
@staticmethod
def _wrap_text(*, text: str, max_lines: int, max_line_length: int) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `text`: `str` — The text to wrap.
- `max_lines`: `int` — The most lines the result may have.
- `max_line_length`: `int` — The most characters a line may have.

**Returns:** `str` — `text` split into lines of at most `max_line_length` characters, cut off with "..." after `max_lines` lines.

**Implementation Details:**
- Key calls: `len`, `'\n'.join`, `range`, `lines.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2291 (StatechartNode.formatted_name)`

#### `StatechartNode.unique_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2338-L2342`](../../../../../cramph/src/cramph/node.py#L2338-L2342) (5 LOC)

```python
@property
def unique_name(self) -> str
```

**Explanation:** Returns `f"{self.name}#{self.index}"`, uniquely identifying this node within its statechart for rendered condition strings, logs, plot labels, and cross-process display names.

**Returns:** `str` — The name of this node, made unique by appending its index.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 28, dynamic: 8, tests: 33)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/exceptions.py:182 (MissingErrorSignalError.error_message)`, `giskardpy/src/giskardpy/motion_statechart/exceptions.py:212 (NoProgressError.error_message)`
- Intra-package callers: `cramph/src/cramph/exceptions.py:68 (NodeAlreadyBelongsToDifferentNodeError.error_message)`, `cramph/src/cramph/exceptions.py:71 (NodeAlreadyBelongsToDifferentNodeError.error_message)`, `cramph/src/cramph/exceptions.py:105 (ChildCannotFailError.error_message)`, `cramph/src/cramph/exceptions.py:137 (ChildTransitionAlreadyWiredError.error_message)`, `cramph/src/cramph/exceptions.py:136 (ChildTransitionAlreadyWiredError.error_message)`, `cramph/src/cramph/exceptions.py:193 (CompositeNodeWithoutChildrenError.error_message)` (+22 more)
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:93 (find_cluster_of)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:103 (find_node)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:115 (_drawn_node_or_none)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:137 (find_edges)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:136 (find_edges)` (+28 more)

#### `StatechartNode.rebuilt_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2344-L2385`](../../../../../cramph/src/cramph/node.py#L2344-L2385) (42 LOC)

```python
def rebuilt_by(self, *, rebuild: NodeRebuild) -> Self | None
```

**Explanation:** Reconstructs a detached copy of this node using a `NodeRebuild` strategy: reads all `init=True` dataclass fields, rebuilds any held `StatechartNode` or non-empty `list[StatechartNode]` via `rebuild.rebuilt` / `rebuild.rebuilt_children` (returning `None` if any required child is omitted), freezes statechart float variables in remaining arguments via `replace_statechart_variables`, rebinds references via `rebuild.rebound`, and instantiates `type(self)(...)`. Used in `coraplex` subtree recovery and replanning.

**Parameters:**
- `rebuild`: `NodeRebuild` — Builds the nodes this node holds anew and rebinds what it refers to.

**Returns:** `Self | None` — A node of no statechart constructed like this one, holding every node and every list of nodes among its constructor arguments built anew, or None if `rebuild` leaves out such a node or every node of such a list.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `rebuild.rebound`, `self.replace_statechart_variables`, `arguments.items`, `any`, `held_nodes.values`, `all`, `held_node_lists.values`, `rebuild.rebuilt_children` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `cramph.composites.Parallel.rebuilt_by`
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:343 (SubtreeRebuild._rebuild_anew)`
- Intra-package callers: `cramph/src/cramph/composites.py:449 (Parallel.rebuilt_by)`
- Test references: `test/cramph_test/test_statechart/node_rebuild.py:40 (RebuildLeavingNodesOut.rebuilt)`

#### `StatechartNode.replace_statechart_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2387-L2425`](../../../../../cramph/src/cramph/node.py#L2387-L2425) (39 LOC)

```python
def replace_statechart_variables(self, *, value: Any) -> Any
```

**Explanation:** Recursively traverses dicts, lists, and `sm.SymbolicMathType` constructor arguments, substituting every free variable currently stored in `self.context.float_variable_data.mapping` with its current numeric value (leaving values untouched if the node does not belong to a statechart). Prevents rebuilt nodes from carrying dangling variable references from an old statechart context.

**Contract (Docstring):** > **Warning:** Every float variable of the statechart is replaced, including those
    that change on every tick, such as the tick count or a forward kinematics
    binding: a constructor argument over such a variable is frozen at its value
    now instead of following it.

**Parameters:**
- `value`: `Any` — A constructor argument of this node, or a mapping or list of them.

**Returns:** `Any` — `value` with every float variable of this node's statechart replaced by the value the statechart holds for it now; `value` itself if this node belongs to no statechart.

**Implementation Details:**
- Recursive implementation.
- Key calls: `value.substitute`, `value.free_variables`, `isinstance`, `self.belongs_to_statechart`, `self.replace_statechart_variables`, `value.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2381 (StatechartNode.rebuilt_by)`

#### `StatechartNode.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/node.py:L2427-L2428`](../../../../../cramph/src/cramph/node.py#L2427-L2428) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns `self.unique_name` (`"<name>#<index>"`), providing concise unique identification in tracebacks, logs, and debugger views.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `cramph.composites.StatementNode.__repr__`

### Class `NodeRebuild`

**Source:** [`cramph/src/cramph/node.py:L2438-L2467`](../../../../../cramph/src/cramph/node.py#L2438-L2467) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Builds nodes of a statechart anew, as nodes of no statechart, from the arguments
they were constructed with, see `StatechartNode.rebuilt_by`.

#### `NodeRebuild.rebuilt`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2445-L2450`](../../../../../cramph/src/cramph/node.py#L2445-L2450) (6 LOC)

```python
@abstractmethod
def rebuilt(self, *, node: StatechartNode) -> StatechartNode | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `node`: `StatechartNode` — A node a node being built anew holds or refers to.

**Returns:** `StatechartNode | None` — `node` built anew, the same node each time `node` is asked for, or None if it is left out.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 16)
- Overridden by: `coraplex.plans.underspecified.SubtreeRebuild.rebuilt`
- Intra-package callers: `cramph/src/cramph/composites.py:455 (Parallel.rebuilt_by)`, `cramph/src/cramph/node.py:2359 (StatechartNode.rebuilt_by)`
- Test references: `test/cramph_test/test_statechart/node_rebuild.py:50 (RebuildLeavingNodesOut.rebuilt_children)`, `test/cramph_test/test_statechart/test_node_rebuild.py:79 (test_a_sequence_is_built_anew_holding_its_children_built_anew)`, `test/cramph_test/test_statechart/test_node_rebuild.py:91 (test_a_sequence_holding_no_child_built_anew_is_left_out)`, `test/cramph_test/test_statechart/test_node_rebuild.py:97 (test_a_parallel_built_anew_needs_as_many_successes)`, `test/cramph_test/test_statechart/test_node_rebuild.py:108 (test_a_parallel_needs_one_success_fewer_without_a_child_that_succeeded)` (+11 more)

#### `NodeRebuild.rebuilt_children`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2453-L2460`](../../../../../cramph/src/cramph/node.py#L2453-L2460) (8 LOC)

```python
@abstractmethod
def rebuilt_children(self, *, owner: StatechartNode, children: list[StatechartNode]) -> list[StatechartNode]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `owner`: `StatechartNode` — The node holding `children`.
- `children`: `list[StatechartNode]` — The nodes `owner` holds, in their order.

**Returns:** `list[StatechartNode]` — `children` built anew, without those left out.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.underspecified.SubtreeRebuild.rebuilt_children`
- Intra-package callers: `cramph/src/cramph/node.py:2364 (StatechartNode.rebuilt_by)`

#### `NodeRebuild.rebound`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2463-L2467`](../../../../../cramph/src/cramph/node.py#L2463-L2467) (5 LOC)

```python
@abstractmethod
def rebound(self, *, value: Any) -> Any
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `value`: `Any` — A node of no statechart, or anything it was constructed with.

**Returns:** `Any` — `value` referring to what the nodes built anew refer to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.underspecified.SubtreeRebuild.rebound`
- Intra-package callers: `cramph/src/cramph/node.py:2380 (StatechartNode.rebuilt_by)`

### Class `EndedByOwner`

**Source:** [`cramph/src/cramph/node.py:L2474-L2483`](../../../../../cramph/src/cramph/node.py#L2474-L2483) | **Bases:** `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 50 prod, 25 test

A node whose observation says whether it reached its goal, but which only its owner
ends, because releasing it may undo what it reached, as with a node that keeps
holding a state only while it runs.

#### `EndedByOwner.inherent_success_condition`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L2482-L2483`](../../../../../cramph/src/cramph/node.py#L2482-L2483) (2 LOC)

```python
@property
def inherent_success_condition(self) -> Scalar
```

**Explanation:** Read-only property returning `Scalar.const_false()`.

**Returns:** `Scalar` — The expression by which this node succeeds whatever is written as its `success_condition`.

**Implementation Details:**
- Key calls: `Scalar.const_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.inherent_success_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.inherent_success_condition`
- Overridden by: `coraplex.robot_plans.actions.base.ParallelAction.inherent_success_condition`, `coraplex.robot_plans.actions.core.pick_up.FixateObjectAction.inherent_success_condition`

### Class `SucceedsOnObservingTrue`

**Source:** [`cramph/src/cramph/node.py:L2487-L2494`](../../../../../cramph/src/cramph/node.py#L2487-L2494) | **Bases:** `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 29 prod, 18 test

A node that succeeds once it observes True, because ending it undoes nothing it did.

#### `SucceedsOnObservingTrue.inherent_success_condition`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L2493-L2494`](../../../../../cramph/src/cramph/node.py#L2493-L2494) (2 LOC)

```python
@property
def inherent_success_condition(self) -> Scalar
```

**Explanation:** Read-only property returning `self.observes_true`.

**Returns:** `Scalar` — The expression by which this node succeeds whatever is written as its `success_condition`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.inherent_success_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.inherent_success_condition`

### Class `FailsOnObservingFalse`

**Source:** [`cramph/src/cramph/node.py:L2498-L2506`](../../../../../cramph/src/cramph/node.py#L2498-L2506) | **Bases:** `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 17 prod, 7 test

A node that fails once it observes False, because it can then no longer reach its
goal.

#### `FailsOnObservingFalse.inherent_fail_condition`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L2505-L2506`](../../../../../cramph/src/cramph/node.py#L2505-L2506) (2 LOC)

```python
@property
def inherent_fail_condition(self) -> Scalar
```

**Explanation:** Read-only property returning `self.observes_false`.

**Returns:** `Scalar` — The expression by which this node fails whatever is written as its `fail_condition`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.inherent_fail_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.inherent_fail_condition`

### Class `StructureCopyNode`

**Source:** [`cramph/src/cramph/node.py:L2510-L2514`](../../../../../cramph/src/cramph/node.py#L2510-L2514) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 8 test

Stands in for a node in a structure copy, see
`cramph.statechart.Statechart.create_structure_copy`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DeserializedNodeTracker`

**Source:** [`cramph/src/cramph/node.py:L2521-L2566`](../../../../../cramph/src/cramph/node.py#L2521-L2566) | **Bases:** `DeserializedObjectTracker[str, StatechartNode]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 6 test

The nodes deserialized from one JSON document, by the node id they were serialized
with.

A document holds a node once for every place that refers to it, for example as a node
of a statechart and as the node a monitor watches. A node the document does not
contain is looked up in the statechart the tracker was created with through
`from_statechart`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_statechart` | `Statechart \| None` | `field(init=False, default=None)` | The statechart to look up the nodes in that were not deserialized from the document. |

#### `DeserializedNodeTracker.from_statechart`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2539-L2547`](../../../../../cramph/src/cramph/node.py#L2539-L2547) (9 LOC)

```python
@classmethod
def from_statechart(cls, *, statechart: Statechart) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statechart`: `Statechart` — The statechart whose nodes are found by the id they carry.

**Returns:** `Self` — A new tracker.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `cramph/src/cramph/statechart.py:611 (Statechart.apply_change_block_from_json)`, `cramph/src/cramph/statechart.py:1201 (Statechart.add_nodes_from_json)`
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:78 (test_trinary_transition)`, `test/cramph_test/test_statechart/test_json_parsing.py:103 (test_ending_condition_round_trip)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:155 (test_a_tracker_finds_a_node_of_its_statechart_by_its_id)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:166 (test_a_tracker_does_not_find_a_node_removed_from_its_statechart)`

#### `DeserializedNodeTracker._has_untracked`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L2549-L2550`](../../../../../cramph/src/cramph/node.py#L2549-L2550) (2 LOC)

```python
def _has_untracked(self, *, key: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `key`: `str` — A key no object was added for.

**Returns:** `bool` — Whether `_get_untracked` finds an object for the key.

**Implementation Details:**
- Key calls: `self._find_node_of_statechart`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._has_untracked) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._has_untracked`

#### `DeserializedNodeTracker._get_untracked`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L2552-L2556`](../../../../../cramph/src/cramph/node.py#L2552-L2556) (5 LOC)

```python
def _get_untracked(self, *, key: str, name: Any=None) -> StatechartNode
```

**Explanation (Inherited from `krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._get_untracked`):** Finds an object that was not deserialized from the document, for trackers that
know another source of objects.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `key`: `str` — A key no object was added for.
- `name`: `Any` = `None` — The name the reference to the object went by.

**Returns:** `StatechartNode` — The object for the key.

**Implementation Details:**
- Key calls: `UntrackedObjectError`, `self._find_node_of_statechart`
- Raises: `UntrackedObjectError` (If there is no such object.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._get_untracked) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._get_untracked`

#### `DeserializedNodeTracker._find_node_of_statechart`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2558-L2566`](../../../../../cramph/src/cramph/node.py#L2558-L2566) (9 LOC)

```python
def _find_node_of_statechart(self, *, node_id: str) -> StatechartNode | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_id`: `str` — The id of the node to find.

**Returns:** `StatechartNode | None` — The node of `_statechart` with that id, or None if there is none or no statechart.

**Implementation Details:**
- Key calls: `self._statechart.find_node_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2550 (DeserializedNodeTracker._has_untracked)`, `cramph/src/cramph/node.py:2553 (DeserializedNodeTracker._get_untracked)`

### Class `ReadingFramework`

**Source:** [`cramph/src/cramph/node.py:L2570-L2595`](../../../../../cramph/src/cramph/node.py#L2570-L2595) | **Bases:** `SerializationKeywordArgument` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 7 test

The framework a document of nodes is read by. It builds the nodes it ticks, and
reads a stand-in for every node another framework ticks, without importing the
class of that node. A reader naming no framework builds every node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reader` | `Framework` | *(required)* | The framework that reads the document. |

#### `ReadingFramework.is_ticked_by_reader`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2583-L2595`](../../../../../cramph/src/cramph/node.py#L2583-L2595) (13 LOC)

```python
@classmethod
def is_ticked_by_reader(cls, *, ticking_framework: Framework | None, from_json_kwargs: dict[str, Any]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `ticking_framework`: `Framework | None` — The framework that ticks a node.
- `from_json_kwargs`: `dict[str, Any]` — The keyword arguments of a `from_json` call.

**Returns:** `bool` — Whether the framework reading the document ticks that node, which a reader naming no framework does for every node.

**Implementation Details:**
- Key calls: `from_json_kwargs.get`, `cls._keyword`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1312 (StatechartNode._from_json)`

### Class `CompositeNode`

**Source:** [`cramph/src/cramph/node.py:L2615-L2994`](../../../../../cramph/src/cramph/node.py#L2615-L2994) | **Bases:** `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 50 prod, 14 test

A node that has other nodes as its children.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `accepts_children_after_compile` | `bool` | `field(init=False, default=False)` | Whether children may join this node once the statechart compiled it, rather than only while it expands. |
| `nodes` | `list[StatechartNode]` | `field(default_factory=list, init=False)` | The children of this node. |
| `structuring_framework` | `Framework \| None` | `None` | The framework that may change the children of this node, None to leave it to the framework that ticks it, see `structure_owner`. |
| `plot_specifications` | `NodePlotSpec` | `plot_specification_field(NodePlotSpec.create_composite_node_style)` |  |

#### `CompositeNode.children`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2642-L2646`](../../../../../cramph/src/cramph/node.py#L2642-L2646) (5 LOC)

```python
@property
def children(self) -> list[StatechartNode]
```

**Explanation:** Read-only property returning `list(self.nodes)`.

**Returns:** `list[StatechartNode]` — The children of this node, which is what `nodes` holds.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 16)
- Overrides: `cramph.node.StatechartNode.children`
- Polymorphic/dynamic production references: `cramph/src/cramph/plotters/graphviz.py:485 (StatechartGraphviz._add_nodes)`, `cramph/src/cramph/statechart.py:1064 (Statechart.layers)`, `cramph/src/cramph/statechart_changes.py:349 (ChangeNamingChildren.to_json)`, `cramph/src/cramph/statechart_changes.py:380 (ChildrenChange.apply)`, `cramph/src/cramph/statechart_changes.py:405 (ChosenChildrenChange.apply)`
- Test references: `test/coraplex_test/test_plan/test_language.py:50 (test_factory_construction)`, `test/coraplex_test/test_plan/test_language.py:76 (test_try_in_order_construction)`, `test/coraplex_test/test_plan/test_language.py:89 (test_try_all_construction)`, `test/coraplex_test/test_plan/test_language.py:209 (test_exception_sequential)`, `test/coraplex_test/test_plan/test_language.py:229 (test_exception_try_in_order)` (+11 more)

#### `CompositeNode.structure_owner`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2649-L2657`](../../../../../cramph/src/cramph/node.py#L2649-L2657) (9 LOC)

```python
@property
def structure_owner(self) -> Framework | None
```

**Explanation:** The framework that may change the children of this node once it joined a
statechart: `structuring_framework`, or else the
`ticking_framework`. None if every framework may.

**Returns:** `Framework | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 4)
- Intra-package callers: `cramph/src/cramph/node.py:2686 (CompositeNode.check_may_change_children)`
- Test references: `test/cramph_test/test_statechart/test_node_ownership.py:165 (test_a_composite_node_naming_no_structuring_framework_is_owned_by_its_ticking_framework)`, `test/cramph_test/test_statechart/test_node_ownership.py:175 (test_a_composite_node_naming_a_structuring_framework_is_owned_by_it)`, `test/cramph_test/test_statechart/test_node_ownership.py:190 (test_the_structure_owner_survives_a_trip_through_json)`, `test/cramph_test/test_statechart/test_node_ownership.py:211 (test_a_structure_copy_keeps_the_structure_owner)`

#### `CompositeNode.set_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2659-L2674`](../../../../../cramph/src/cramph/node.py#L2659-L2674) (16 LOC)

```python
def set_children(self, *, children: list[StatechartNode]) -> None
```

**Explanation:** Holds `children` as the children of this node from now on, in that order, and
records the change in the statechart this node belongs to.

> **Warning:** Changing `nodes` in place goes unrecorded once the
    `cramph.statechart.Statechart.modify` block this node joined in has
    ended, so a copy of the statechart repeating its changes misses it.

**Parameters:**
- `children`: `list[StatechartNode]` — The nodes to hold as children.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._hold_children`, `self.check_may_change_children`
- Raises: `ChildrenOwnedByAnotherFrameworkError` (If another framework than the one running the statechart owns the children of this node, see `check_may_change_children`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2739 (CompositeNode.insert_child)`, `cramph/src/cramph/node.py:2915 (CompositeNode.list_in_place_of)`

#### `CompositeNode.check_may_change_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2676-L2700`](../../../../../cramph/src/cramph/node.py#L2676-L2700) (25 LOC)

```python
def check_may_change_children(self) -> None
```

**Explanation:** Enforces framework-level structure ownership before mutating `self.nodes`: allows changes when `structure_owner` is `None`, the node is detached, `context.framework` is `None` or matches `structure_owner`, or the node just joined during the current `modify()` block (`has_joined_since_latest_block`). Otherwise raises `ChildrenOwnedByAnotherFrameworkError`.

**Contract (Docstring):** A node that joins its statechart takes its children from whoever adds it, so
only a node that joined before the open
`cramph.statechart.Statechart.modify` block is checked.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ChildrenOwnedByAnotherFrameworkError`, `self.statechart.structure_change_recorder.has_joined_since_latest_block`, `self.belongs_to_statechart`
- Raises: `ChildrenOwnedByAnotherFrameworkError` (If the statechart this node belongs to runs in a framework that does not own its children, see `structure_owner`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2673 (CompositeNode.set_children)`, `cramph/src/cramph/node.py:2754 (CompositeNode.remove_child)`

#### `CompositeNode._hold_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2702-L2709`](../../../../../cramph/src/cramph/node.py#L2702-L2709) (8 LOC)

```python
def _hold_children(self, *, children: list[StatechartNode]) -> None
```

**Explanation:** Does what `set_children` does, without checking who owns the children.

**Parameters:**
- `children`: `list[StatechartNode]` — The nodes to hold as children.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.nodes`
- Key calls: `self._structure_change_recorder._record_changed_children`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2674 (CompositeNode.set_children)`, `cramph/src/cramph/node.py:2719 (CompositeNode._hold_children_of_owner)`, `cramph/src/cramph/node.py:2763 (CompositeNode._stop_listing_child)`

#### `CompositeNode._hold_children_of_owner`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2711-L2721`](../../../../../cramph/src/cramph/node.py#L2711-L2721) (11 LOC)

```python
def _hold_children_of_owner(self, *, children: list[StatechartNode]) -> None
```

**Explanation:** Holds `children` as the owner of the children of this node set them, wherever
this node runs, and becomes their parent.

**Parameters:**
- `children`: `list[StatechartNode]` — Nodes of the statechart of this node, in the order the owner set them.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._hold_children`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart_changes.py:380 (ChildrenChange.apply)`

#### `CompositeNode._record_structure`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L2723-L2728`](../../../../../cramph/src/cramph/node.py#L2723-L2728) (6 LOC)

```python
def _record_structure(self, *, recorder: StructureChangeRecorder) -> None
```

**Explanation:** Also records the children, see `StatechartNode._record_structure`.

**Parameters:**
- `recorder`: `StructureChangeRecorder`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `recorder._record_changed_children`, `super()._record_structure`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode._record_structure) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode._record_structure`
- Overridden by: `cramph.composites.CompositeNodeChoosingItsChild._record_structure`

#### `CompositeNode.insert_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2730-L2741`](../../../../../cramph/src/cramph/node.py#L2730-L2741) (12 LOC)

```python
def insert_child(self, *, position: int, node: StatechartNode) -> None
```

**Explanation:** Lists `node` among the children at `position`, without adding it to the
statechart, and records the change like `set_children`. See
`_add_listed_child_to_statechart` for adding it.

**Parameters:**
- `position`: `int` — The index among the children `node` takes.
- `node`: `StatechartNode` — The node to list as a child.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.set_children`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/composites.py:313 (ControlStructureNode._insert_at)`, `cramph/src/cramph/composites.py:317 (ControlStructureNode._insert_at)`, `cramph/src/cramph/node.py:2843 (CompositeNode._add_child_to_statechart)`
- Test references: `test/cramph_test/test_statechart/test_statechart_changes.py:329 (test_removing_and_inserting_a_child_records_the_children_as_they_are_then)`

#### `CompositeNode.remove_child`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L2743-L2755`](../../../../../cramph/src/cramph/node.py#L2743-L2755) (13 LOC)

```python
def remove_child(self, *, child: StatechartNode) -> None
```

**Explanation:** Stops listing `child` itself among the children, whatever other child it
compares equal to, without removing it from the statechart, and records the
change like `set_children`.

**Parameters:**
- `child`: `StatechartNode` — One of `nodes`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._stop_listing_child`, `self.check_may_change_children`
- Raises: `ChildrenOwnedByAnotherFrameworkError` (If another framework than the one running the statechart owns the children of this node, see `check_may_change_children`.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/cramph_test/test_statechart/test_statechart_changes.py:327 (test_removing_and_inserting_a_child_records_the_children_as_they_are_then)`, `test/cramph_test/test_statechart/test_statechart_changes.py:346 (test_removing_a_child_keeps_a_child_comparing_equal_to_it)`

#### `CompositeNode._stop_listing_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2757-L2765`](../../../../../cramph/src/cramph/node.py#L2757-L2765) (9 LOC)

```python
def _stop_listing_child(self, *, child: StatechartNode) -> None
```

**Explanation:** Does what `remove_child` does, without checking who owns the children.

**Parameters:**
- `child`: `StatechartNode` — One of `nodes`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._hold_children`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2755 (CompositeNode.remove_child)`

#### `CompositeNode.context_extensions_required_to_expand`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2768-L2776`](../../../../../cramph/src/cramph/node.py#L2768-L2776) (9 LOC)

```python
@classproperty
def context_extensions_required_to_expand(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Classproperty declaring `ContextExtension` types needed exclusively during `expand()` (empty by default). Checked when expanding a node into a statechart, while allowing remote processes that receive the already-expanded statechart over JSON to compile without those extensions.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads only while it expands; a statechart expands such a node only in a context that holds them all, and compiles it without them once it is expanded.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 2)
- Overridden by: `coraplex.robot_plans.actions.base.Action.context_extensions_required_to_expand`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:81 (Action.context_extensions_required_to_expand)`
- Test references: `test/cramph_test/test_statechart/test_required_context_extensions.py:105 (CompositeReadingAnExtensionWhileExpanding.context_extensions_required_to_expand)`, `test/cramph_test/test_statechart/test_required_context_extensions.py:135 (test_a_composite_node_requires_no_extension_to_expand_unless_it_declares_one)`

#### `CompositeNode._name_owners_on`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L2778-L2784`](../../../../../cramph/src/cramph/node.py#L2778-L2784) (7 LOC)

```python
def _name_owners_on(self, *, stand_in: StatechartNode) -> None
```

**Explanation:** Names the `structuring_framework` too, see
`StatechartNode._name_owners_on`.

**Parameters:**
- `stand_in`: `StatechartNode` — The node standing in for this one.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super()._name_owners_on`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode._name_owners_on) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode._name_owners_on`

#### `CompositeNode.stand_in_type`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L2787-L2791`](../../../../../cramph/src/cramph/node.py#L2787-L2791) (5 LOC)

```python
@classproperty
def stand_in_type(cls) -> type[StructureCopyCompositeNode]
```

**Explanation:** Class-level property returning `StructureCopyCompositeNode`.

**Returns:** `type[StructureCopyCompositeNode]` — A composite node class, see `StatechartNode.stand_in_type`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.stand_in_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.stand_in_type`

#### `CompositeNode.adopt_handed_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2793-L2800`](../../../../../cramph/src/cramph/node.py#L2793-L2800) (8 LOC)

```python
def adopt_handed_children(self) -> None
```

**Explanation:** Expansion-phase hook called once when a composite node joins a statechart, immediately before `expand()`, to attach any caller-supplied child nodes into the statechart. No-op by default; overridden by `ControlStructureNode` and custom composites across `coraplex`.

**Contract (Docstring):** Puts the children this node was handed below it in its statechart. Puts none
unless overridden.

Called once, when this node joins a statechart, right before `expand`.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.composites.ControlStructureNode.adopt_handed_children`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:302 (ActionOfSteps._create_children)`
- Intra-package callers: `cramph/src/cramph/statechart.py:570 (Statechart._expand)`

#### `CompositeNode.check_handed_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2802-L2812`](../../../../../cramph/src/cramph/node.py#L2802-L2812) (11 LOC)

```python
def check_handed_children(self, *, taken_over: StatechartNode | None=None) -> None
```

**Explanation:** Rejects the children this node was handed that it cannot adopt, see
`adopt_handed_children`. Rejects none unless overridden.

**Parameters:**
- `taken_over`: `StatechartNode | None` = `None` — A handed child this node takes over before it adopts its children, see `take_over`, which it can adopt then.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.composites.ControlStructureNode.check_handed_children`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:561 (Statechart._check_can_join)`

#### `CompositeNode.expand`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2814-L2823`](../../../../../cramph/src/cramph/node.py#L2814-L2823) (10 LOC)

```python
def expand(self) -> None
```

**Explanation:** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.base.Action.expand`, `cramph.composites.RepeatUntil.expand`, `cramph.composites.MonitoredCompositeNode.expand`, `cramph.composites.CancelledWhenTrue.expand`, `cramph.failure_handling.HandledOnFailure.expand`, `cramph.nodes_for_testing.CompositeNodeWithChainedChildren.expand`, `cramph.nodes_for_testing.SequenceCreatingItsSteps.expand`, `cramph.nodes_for_testing.CompositeNodeWithNestedCompositeChild.expand` (+23 more)
- Intra-package callers: `cramph/src/cramph/statechart.py:571 (Statechart._expand)`

#### `CompositeNode.check_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2825-L2830`](../../../../../cramph/src/cramph/node.py#L2825-L2830) (6 LOC)

```python
def check_children(self) -> None
```

**Explanation:** Rejects children this node cannot have, once the statechart is compiled and the
children's conditions are complete.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.composites.ControlStructureNode.check_children`, `cramph.composites.RepeatUntil.check_children`, `cramph.composites.TryInOrder.check_children`, `cramph.failure_handling.HandledOnFailure.check_children`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiler.py:226 (StatechartCompiler._compile_nodes)`

#### `CompositeNode._add_child_to_statechart`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2832-L2844`](../../../../../cramph/src/cramph/node.py#L2832-L2844) (13 LOC)

```python
def _add_child_to_statechart(self, *, node: StatechartNode) -> None
```

**Explanation:** Validates `node` via `_add_node_sanity_check` and `_check_accepts_children` (raising `StatechartAlreadyCompiledError` if this composite is already compiled and neither `accepts_children_after_compile` nor `may_rewrite_compiled_nodes` holds), appends `node` to `self.nodes` via `insert_child` if absent, and adds it to `self.statechart` via `_add_listed_child_to_statechart`. Core child-registration helper used inside `expand()` across `cramph`, `giskardpy`, and `coraplex`.

**Contract (Docstring):** Adds a node to this node and to the statechart this node belongs to.

**Parameters:**
- `node`: `StatechartNode` — The node to add as a child of this node.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._add_listed_child_to_statechart`, `self.insert_child`, `len`, `self._check_accepts_children`, `self._add_node_sanity_check`
- Raises: `StatechartAlreadyCompiledError` (If this node accepts no children any more, see `_check_accepts_children`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 20, dynamic: 0, tests: 2)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:258 (GoalAction._create_children)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:621 (StillProgressing.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:259 (CollisionAvoidance.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:261 (CollisionAvoidance.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:409 (DrivenBaseGoal.expand)`
- Intra-package callers: `cramph/src/cramph/composites.py:580 (RepeatUntil.expand)`, `cramph/src/cramph/composites.py:582 (RepeatUntil.expand)`, `cramph/src/cramph/composites.py:617 (RepeatUntil._end_statechart_once_retrying_stops)`, `cramph/src/cramph/composites.py:781 (MonitoredCompositeNode.expand)`, `cramph/src/cramph/composites.py:782 (MonitoredCompositeNode.expand)`, `cramph/src/cramph/composites.py:946 (CancelledWhenTrue.expand)` (+14 more)
- Test references: `test/cramph_test/test_statechart/test_required_context_extensions.py:111 (CompositeReadingAnExtensionWhileExpanding.expand)`, `test/cramph_test/test_statechart/test_statechart.py:483 (_BuildCountingCompositeNode.expand)`

#### `CompositeNode._add_listed_child_to_statechart`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2846-L2860`](../../../../../cramph/src/cramph/node.py#L2846-L2860) (15 LOC)

```python
def _add_listed_child_to_statechart(self, *, node: StatechartNode) -> None
```

**Explanation:** Adds `node`, which `nodes` lists already, to the statechart this node
belongs to, as a child of this node, without touching `nodes`.

> **Note:** It does not check `_check_accepts_children`; check that before
    changing `nodes`, so a rejected node leaves this node as it was.

**Parameters:**
- `node`: `StatechartNode` — The node that becomes a child of this node.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.statechart.add_node`, `self._add_node_sanity_check`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:231 (ControlStructureNode.adopt_handed_children)`, `cramph/src/cramph/composites.py:318 (ControlStructureNode._insert_at)`, `cramph/src/cramph/node.py:2844 (CompositeNode._add_child_to_statechart)`

#### `CompositeNode._check_accepts_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2862-L2875`](../../../../../cramph/src/cramph/node.py#L2862-L2875) (14 LOC)

```python
def _check_accepts_children(self) -> None
```

**Explanation:** Implementation defined in source.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.statechart.compiler.latest_compile_covers`, `StatechartAlreadyCompiledError`
- Raises: `StatechartAlreadyCompiledError` (If the latest compile covered this node, which fixed its wiring over its children, it accepts no children after that, and no block of `cramph.statechart.Statechart.modify` rewriting compiled nodes is open.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:228 (ControlStructureNode.adopt_handed_children)`, `cramph/src/cramph/composites.py:316 (ControlStructureNode._insert_at)`, `cramph/src/cramph/node.py:2841 (CompositeNode._add_child_to_statechart)`

#### `CompositeNode._add_node_sanity_check`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2877-L2884`](../../../../../cramph/src/cramph/node.py#L2877-L2884) (8 LOC)

```python
def _add_node_sanity_check(self, *, node: StatechartNode) -> None
```

**Explanation:** Rejects nodes that may not become a child of this node.

**Parameters:**
- `node`: `StatechartNode` — The node to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._check_node_doesnt_belong_to_different_parent`, `self._check_node_does_not_end_statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:160 (ControlStructureNode.add_node)`, `cramph/src/cramph/composites.py:246 (ControlStructureNode.check_handed_children)`, `cramph/src/cramph/node.py:2840 (CompositeNode._add_child_to_statechart)`, `cramph/src/cramph/node.py:2856 (CompositeNode._add_listed_child_to_statechart)`

#### `CompositeNode._check_caller_wired_no_transitions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2886-L2903`](../../../../../cramph/src/cramph/node.py#L2886-L2903) (18 LOC)

```python
def _check_caller_wired_no_transitions(self, *, node: StatechartNode) -> None
```

**Explanation:** Rejects a child whose life cycle the caller already decided, which is this
node's to decide.

The fail condition is exempt: a node declares its own failure, and no owner
supplies one for it.

**Parameters:**
- `node`: `StatechartNode` — The child to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `TransitionKind.owner_wired_kinds`, `node.get_condition`, `str`, `ChildTransitionAlreadyWiredError`
- Raises: `ChildTransitionAlreadyWiredError` (If one of the child's transitions is no longer the one it was constructed with.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:87 (CompositeNodeEndingItsChildren._check_can_decide)`, `cramph/src/cramph/composites.py:379 (Sequence._check_can_be_a_child)`

#### `CompositeNode.list_in_place_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2905-L2919`](../../../../../cramph/src/cramph/node.py#L2905-L2919) (15 LOC)

```python
def list_in_place_of(self, *, child: StatechartNode, substitute: StatechartNode) -> None
```

**Explanation:** Lists `substitute` among `nodes` where `child` itself is listed, leaving
the statechart as it is.

**Parameters:**
- `child`: `StatechartNode` — One of `nodes`.
- `substitute`: `StatechartNode` — The node to list in its place.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.set_children`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:709 (Statechart.replace)`

#### `CompositeNode.take_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2921-L2929`](../../../../../cramph/src/cramph/node.py#L2921-L2929) (9 LOC)

```python
def take_over(self, *, node: StatechartNode) -> None
```

**Explanation:** Becomes the parent of `node`, which forgets the transitions its former parent
decided for it, so that this node decides them anew.

**Parameters:**
- `node`: `StatechartNode` — A node of the statechart this node belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `node._clear_owner_wiring`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:711 (Statechart.replace)`

#### `CompositeNode._succeed_at_its_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2931-L2946`](../../../../../cramph/src/cramph/node.py#L2931-L2946) (16 LOC)

```python
def _succeed_at_its_goal(self, *, child: StatechartNode) -> None
```

**Explanation:** Wires a child node's `success_condition` to `child.observes_true & ~child.effective_condition(FAIL)` when the child does not decide its own success (`not child.decides_its_own_success`). Ensures `EndedByOwner` children terminate as `SUCCEEDED` upon observing `TRUE` unless they simultaneously fail on the same tick.

**Contract (Docstring):** Ends a child whose owner decides its success once it observes True, which is
this node deciding it as its owner. A child that fails on the same tick fails,
and a child that decides its own success is left as it is.

**Parameters:**
- `child`: `StatechartNode` — A child of this node that already joined the statechart.

**Returns:** `None`

**Implementation Details:**
- Key calls: `sm.logic_and`, `sm.logic_not`, `child.effective_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 1, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:259 (GoalAction._create_children)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:410 (DrivenBaseGoal.expand)`
- Intra-package callers: `cramph/src/cramph/composites.py:98 (CompositeNodeEndingItsChildren._succeed_children_at_their_goals)`, `cramph/src/cramph/composites.py:581 (RepeatUntil.expand)`, `cramph/src/cramph/failure_handling.py:128 (HandledOnFailure.expand)`

#### `CompositeNode._check_has_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2948-L2958`](../../../../../cramph/src/cramph/node.py#L2948-L2958) (11 LOC)

```python
def _check_has_children(self) -> None
```

**Explanation:** Rejects a node that was built without the child nodes it exists to hold.

Call this at the start of `expand`, while `nodes` still holds only
what the caller passed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `CompositeNodeWithoutChildrenError`
- Raises: `CompositeNodeWithoutChildrenError` (If this node has no child nodes.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:252 (ControlStructureNode.check_children)`

#### `CompositeNode._check_node_does_not_end_statechart`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2960-L2967`](../../../../../cramph/src/cramph/node.py#L2960-L2967) (8 LOC)

```python
def _check_node_does_not_end_statechart(self, *, node: StatechartNode) -> None
```

**Explanation:** Rejects nodes that end the whole statechart.

**Parameters:**
- `node`: `StatechartNode` — The node to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `EndInCompositeNodeError`
- Raises: `EndInCompositeNodeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2883 (CompositeNode._add_node_sanity_check)`

#### `CompositeNode._check_node_doesnt_belong_to_different_parent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L2969-L2984`](../../../../../cramph/src/cramph/node.py#L2969-L2984) (16 LOC)

```python
def _check_node_doesnt_belong_to_different_parent(self, *, node: StatechartNode) -> None
```

**Explanation:** Rejects a node that is already a child of another node of this statechart.

> **Note:** A node held by a *different* statechart is allowed, because it is
    moved into this node's statechart; only two parents within one statechart are
    an error.

**Parameters:**
- `node`: `StatechartNode` — The node about to become a child of this node.

**Returns:** `None`

**Implementation Details:**
- Key calls: `node.belongs_to_statechart`, `NodeAlreadyBelongsToDifferentNodeError`
- Raises: `NodeAlreadyBelongsToDifferentNodeError` (If another node of this statechart holds `node`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:86 (CompositeNodeEndingItsChildren._check_can_decide)`, `cramph/src/cramph/node.py:2884 (CompositeNode._add_node_sanity_check)`

#### `CompositeNode._add_children_to_statechart`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L2986-L2994`](../../../../../cramph/src/cramph/node.py#L2986-L2994) (9 LOC)

```python
def _add_children_to_statechart(self, *, nodes: list[StatechartNode]) -> None
```

**Explanation:** Iterates over `nodes` and registers each as a child of this composite in the statechart via `_add_child_to_statechart`. Used by composites such as `CompositeNodeChoosingItsChild` and `giskardpy` goals to attach batches of child tasks or monitors.

**Contract (Docstring):** Adds multiple nodes to this node and to the statechart this node belongs
to, see `_add_child_to_statechart`.

**Parameters:**
- `nodes`: `list[StatechartNode]` — The nodes to add as children of this node.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._add_child_to_statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 10, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:659 (StillProgressing._expand_stall_detection)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:247 (InsertCylinder.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py:110 (ArticulateGraspedMechanism.expand)`
- Intra-package callers: `cramph/src/cramph/composites.py:1297 (CompositeNodeChoosingItsChild.give_up_on_child_when)`, `cramph/src/cramph/nodes_for_testing.py:242 (CompositeNodeCancellingIfChildRunsAfterItsEnd.expand)`, `cramph/src/cramph/nodes_for_testing.py:286 (CompositeNodeWithChildSucceedingBeforeItStarts.expand)`, `cramph/src/cramph/nodes_for_testing.py:343 (CompositeNodeCancellingIfPausedChildResumesAfterItsEnd.expand)`, `cramph/src/cramph/nodes_for_testing.py:595 (CompositeNodeWithChildInterruptedBySibling.expand)`, `cramph/src/cramph/nodes_for_testing.py:623 (CompositeNodeWithChildFailingOnItsOwn.expand)` (+4 more)

### Class `StructureCopyCompositeNode`

**Source:** [`cramph/src/cramph/node.py:L2998-L3002`](../../../../../cramph/src/cramph/node.py#L2998-L3002) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 13 test

Stands in for a composite node in a structure copy, see
`cramph.statechart.Statechart.create_structure_copy`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ThreadPayloadMonitor`

**Source:** [`cramph/src/cramph/node.py:L3006-L3094`](../../../../../cramph/src/cramph/node.py#L3006-L3094) | **Bases:** `EndedByOwner`, `StatechartNode`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 4 test

A monitor whose observation is computed by `_compute_observation` in a
background thread, so that a slow computation never blocks a tick.

`compute_observation` returns at once with the latest finished observation,
which is unknown until the first computation finished.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_request_event` | `threading.Event` | `field(default_factory=threading.Event, init=False, repr=False)` | Set to ask the worker thread for a fresh observation. |
| `_stop_event` | `threading.Event` | `field(default_factory=threading.Event, init=False, repr=False)` | Set to end the worker thread. |
| `_thread` | `threading.Thread` | `field(init=False, repr=False)` | The worker thread computing the observations. |
| `_has_result` | `bool` | `field(default=False, init=False, repr=False)` | Whether a computation has finished since this node was created. |
| `_last_result` | `float` | `field(default=ObservationStateValue.UNKNOWN, init=False, repr=False)` | The observation the latest finished computation returned. |

#### `ThreadPayloadMonitor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L3046-L3053`](../../../../../cramph/src/cramph/node.py#L3046-L3053) (8 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Calls `super().__post_init__()` and spawns a daemon background `threading.Thread` (`<ClassName>-worker`) running `_worker_loop()` so slow observation computations execute asynchronously without stalling the statechart tick loop.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._thread`
- Key calls: `self._thread.start`, `threading.Thread`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.__post_init__`

#### `ThreadPayloadMonitor.compute_observation`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L3055-L3064`](../../../../../cramph/src/cramph/node.py#L3055-L3064) (10 LOC)

```python
def compute_observation(self) -> float
```

**Explanation:** Requests a fresh observation from the worker thread without waiting for it.

**Returns:** `float` — The last successfully computed observation, unknown until the first one finished.

**Implementation Details:**
- Key calls: `self._request_event.set`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:679 (test_thread_payload_monitor_non_blocking_and_caching)`, `test/cramph_test/test_statechart/test_statechart.py:685 (test_thread_payload_monitor_non_blocking_and_caching)`, `test/cramph_test/test_statechart/test_statechart.py:710 (test_thread_payload_monitor_surfaces_compute_exception)`

#### `ThreadPayloadMonitor.cleanup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L3066-L3071`](../../../../../cramph/src/cramph/node.py#L3066-L3071) (6 LOC)

```python
def cleanup(self) -> None
```

**Explanation:** Stops the background worker thread.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._thread.join`, `self._stop_event.set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.cleanup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `cramph.node.StatechartNode.cleanup`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:693 (test_thread_payload_monitor_cleanup_stops_worker)`, `test/cramph_test/test_statechart/test_statechart.py:718 (test_thread_payload_monitor_surfaces_compute_exception)`

#### `ThreadPayloadMonitor._worker_loop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L3073-L3094`](../../../../../cramph/src/cramph/node.py#L3073-L3094) (22 LOC)

```python
def _worker_loop(self) -> None
```

**Explanation:** Computes an observation whenever one is requested, until the node is cleaned up.

A failing computation is logged and keeps the previous observation.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._has_result`, `self._last_result`
- Key calls: `self._stop_event.is_set`, `self._request_event.wait`, `self._request_event.clear`, `self._compute_observation`, `logger.exception`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:3049 (ThreadPayloadMonitor.__post_init__)`

### Class `TerminalNode`

**Source:** [`cramph/src/cramph/node.py:L3098-L3125`](../../../../../cramph/src/cramph/node.py#L3098-L3125) | **Bases:** `EndedByOwner`, `StatechartNode`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 10 prod, 4 test

A node that ends the whole statechart once its observation state turns true.

No transition can happen afterwards, so conditions may not reference such a node.
Every framework builds and ticks terminal nodes, so they name no
`ticking_framework`.

#### `TerminalNode.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L3107-L3116`](../../../../../cramph/src/cramph/node.py#L3107-L3116) (10 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `TerminalNodeTickedByAFrameworkError`, `super().__post_init__`, `super`
- Raises: `TerminalNodeTickedByAFrameworkError` (If this node names a `ticking_framework`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.__post_init__`

#### `TerminalNode._observing_true_or_succeeded`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L3119-L3125`](../../../../../cramph/src/cramph/node.py#L3119-L3125) (7 LOC)

```python
@staticmethod
def _observing_true_or_succeeded(*, node: StatechartNode) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to read.

**Returns:** `Scalar` — A condition that is True while `node` observes True and once it succeeded, and never True for a node that failed or was interrupted.

**Implementation Details:**
- Key calls: `sm.logic_or`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:3157 (EndStatechart.when_true)`, `cramph/src/cramph/node.py:3202 (EndStatechart.when_all_true)`, `cramph/src/cramph/node.py:3217 (EndStatechart.when_any_true)`, `cramph/src/cramph/node.py:3307 (CancelStatechart.when_true)`, `cramph/src/cramph/node.py:3342 (CancelStatechart.when_all_true)`, `cramph/src/cramph/node.py:3360 (CancelStatechart.when_any_true)`

### Class `EndStatechart`

**Source:** [`cramph/src/cramph/node.py:L3129-L3219`](../../../../../cramph/src/cramph/node.py#L3129-L3219) | **Bases:** `TerminalNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 7 prod, 50 test

Ends the statechart once it observes True, which it does as soon as it runs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plot_specifications` | `NodePlotSpec` | `plot_specification_field(NodePlotSpec.create_end_style)` | Draws this node in the style of a node ending the statechart. |

#### `EndStatechart.create_structure_copy`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L3141-L3142`](../../../../../cramph/src/cramph/node.py#L3141-L3142) (2 LOC)

```python
def create_structure_copy(self) -> EndStatechart
```

**Explanation:** Implementation defined in source.

**Returns:** `EndStatechart` — A node of the base class of this node's kind, with the same name and owners, see `cramph.statechart.Statechart.create_structure_copy`.

**Implementation Details:**
- Key calls: `EndStatechart`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.create_structure_copy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `cramph.node.StatechartNode.create_structure_copy`
- Overridden by: `giskardpy.motion_statechart.graph_node.EndMotion.create_structure_copy`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:255 (test_structure_copy_keeps_plot_specs)`, `test/cramph_test/test_statechart/test_node_ownership.py:209 (test_a_structure_copy_keeps_the_structure_owner)`, `test/cramph_test/test_statechart/test_statechart_changes.py:494 (test_a_structure_copy_follows_the_structure_copies_of_the_blocks)`, `test/cramph_test/test_statechart/test_statechart_changes.py:503 (test_a_structure_copy_follows_the_structure_copies_of_the_blocks)`, `test/cramph_test/test_statechart/test_statechart_changes.py:523 (test_a_structure_copy_of_a_block_leaves_out_the_requests)` (+1 more)

#### `EndStatechart.build_artifacts`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L3144-L3145`](../../../../../cramph/src/cramph/node.py#L3144-L3145) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Returns `NodeArtifacts(observation=Scalar.const_true())` so an `EndStatechart` node immediately observes `TRUE` on the first tick it runs, triggering `Statechart.is_ended()`.

**Inherited Contract (`cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `Scalar.const_true`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.build_artifacts`
- Overridden by: `giskardpy.motion_statechart.graph_node.EndMotion.build_artifacts`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:566 (EndMotion.build_artifacts)`
- Test references: `test/cramph_test/test_statechart/test_statechart_executor.py:317 (NodeRequiringACountingContext.build_artifacts)`

#### `EndStatechart.when_true`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L3148-L3158`](../../../../../cramph/src/cramph/node.py#L3148-L3158) (11 LOC)

```python
@classmethod
def when_true(cls, *, node: StatechartNode) -> Self
```

**Explanation:** Factory classmethod creating an `EndStatechart` node whose `start_condition` is `node.observes_true | node.is_succeeded` (`_observing_true_or_succeeded`), ending the statechart as soon as `node` reaches its goal or terminates in `SUCCEEDED`. Widely used in scenarios, benchmarks, and tests.

**Contract (Docstring):** Factory method for creating an EndStatechart node that activates once the given node
observes True or succeeded.

**Parameters:**
- `node`: `StatechartNode` — The node whose goal ends the statechart.

**Returns:** `Self` — The new EndStatechart node.

**Implementation Details:**
- Key calls: `cls._observing_true_or_succeeded`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 0, dynamic: 0, tests: 250)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:374 (CartesianGoalScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:437 (CollisionAvoidanceScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:478 (ApartmentDrivingScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:562 (KitchenPointingScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:608 (LongSequenceScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:669 (DeeplyNestedCascadeScenario.build_motion_statechart)` (+1 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:242 (test_an_action_reaching_a_goal_succeeds_once_the_goal_did)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:259 (test_an_action_whose_body_its_owner_decides_succeeds_once_the_body_arrives)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:279 (test_an_action_whose_body_its_owner_decides_waits_while_the_body_is_away)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:304 (test_a_parallel_action_ends_itself_once_all_its_steps_are_at_their_goals)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:327 (test_a_parallel_action_waits_while_a_step_is_away)` (+245 more)

#### `EndStatechart.when_failed`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L3161-L3171`](../../../../../cramph/src/cramph/node.py#L3161-L3171) (11 LOC)

```python
@classmethod
def when_failed(cls, *, node: StatechartNode) -> Self
```

**Explanation:** Factory method for creating an EndStatechart node that activates once the given node
ended by failing.

**Parameters:**
- `node`: `StatechartNode` — The node whose failure ends the statechart.

**Returns:** `Self` — The new EndStatechart node.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (10 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:351 (test_a_parallel_action_fails_once_a_step_can_no_longer_arrive)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:398 (test_action_fails_once_a_step_ended_without_succeeding)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:191 (_run_repeated_until_decided)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:254 (test_no_child_left_fails_the_node)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:676 (test_a_node_asks_the_chooser_of_its_own_kind)` (+5 more)

#### `EndStatechart.when_false`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L3174-L3189`](../../../../../cramph/src/cramph/node.py#L3174-L3189) (16 LOC)

```python
@classmethod
def when_false(cls, *, node: StatechartNode) -> Self
```

**Explanation:** Factory method for creating an EndStatechart node that activates while the given node
has a false observation state.

Unlike `when_true` this asks only what the node observes now, so it stops
mattering once that node ends rather than latching onto the outcome it earned.

> **Note:** Use `when_failed` to wait for a node to end short of its goal.

**Parameters:**
- `node`: `StatechartNode` — The node whose observation state activates the created node.

**Returns:** `Self` — The new EndStatechart node.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:2248 (TestLifeCycleTransitions.test_long_pause)`, `test/giskardpy_test/test_ros2_stuff/test_franka_gripper_tasks.py:110 (run_until_observed)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:113 (run_until_observed)`, `test/giskardpy_test/test_ros2_stuff/test_robotiqgripper_actionserver.py:111 (run_statechart_until_observed)`

#### `EndStatechart.when_all_true`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L3192-L3204`](../../../../../cramph/src/cramph/node.py#L3192-L3204) (13 LOC)

```python
@classmethod
def when_all_true(cls, *, nodes: list[StatechartNode]) -> Self
```

**Explanation:** Factory classmethod creating an `EndStatechart` node whose `start_condition` is the conjunction of `_observing_true_or_succeeded(node=n)` across all `nodes`, ending the statechart once every specified node observes `TRUE` or has succeeded.

**Contract (Docstring):** Factory method for creating an EndStatechart node that activates once *all* of the
given nodes observe True or succeeded.

**Parameters:**
- `nodes`: `list[StatechartNode]` — The nodes whose goals end the statechart.

**Returns:** `Self` — The new EndStatechart node.

**Implementation Details:**
- Key calls: `sm.logic_and`, `cls._observing_true_or_succeeded`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 13)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:277 (PlanExecutor._add_end_of_plan)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:272 (test_draw_with_invisible_node)`, `test/cramph_test/test_statechart/test_statechart.py:1378 (TestEndStatechart.test_end_statechart_when_all_done1)`, `test/cramph_test/test_statechart/test_statechart.py:1402 (TestEndStatechart.test_end_statechart_when_all_done2)`, `test/cramph_test/test_statechart/test_statechart.py:1468 (TestEndStatechart.test_end_statechart_when_all_true_accepts_a_single_node)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1382 (TestCartesianTasks.test_cart_goal_sequence_at_build)` (+8 more)

#### `EndStatechart.when_any_true`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node.py:L3207-L3219`](../../../../../cramph/src/cramph/node.py#L3207-L3219) (13 LOC)

```python
@classmethod
def when_any_true(cls, *, nodes: list[StatechartNode]) -> Self
```

**Explanation:** Factory classmethod creating an `EndStatechart` node whose `start_condition` is the disjunction of `_observing_true_or_succeeded(node=n)` across all `nodes`, ending the statechart as soon as any specified node observes `TRUE` or succeeds.

**Contract (Docstring):** Factory method for creating an EndStatechart node that activates once *any* of the
given nodes observes True or succeeded.

**Parameters:**
- `nodes`: `list[StatechartNode]` — The nodes whose goals end the statechart.

**Returns:** `Self` — The new EndStatechart node.

**Implementation Details:**
- Key calls: `sm.logic_or`, `cls._observing_true_or_succeeded`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:285 (InteractiveMarkerNode.process_feedback)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:1427 (TestEndStatechart.test_end_statechart_when_any_done1)`, `test/cramph_test/test_statechart/test_statechart.py:1451 (TestEndStatechart.test_end_statechart_when_any_done2)`, `test/cramph_test/test_statechart/test_statechart.py:1479 (TestEndStatechart.test_end_statechart_when_any_true_accepts_a_single_node)`

### Class `CancelStatechart`

**Source:** [`cramph/src/cramph/node.py:L3223-L3362`](../../../../../cramph/src/cramph/node.py#L3223-L3362) | **Bases:** `TerminalNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 22 prod, 50 test

Ends the statechart by raising `exception` at the end of the tick it starts
in, even if it is interrupted again within that tick.

Its factory methods mirror `EndStatechart`'s: they read whether a node reached its
goal, which keeps answering once that node has ended, rather than the observation
behind it, which is gone by then.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `exception` | `DataclassException` | *(required)* | The exception that ends the statechart once this node starts. |
| `_pending_exception` | `Exception \| None` | `field(default=None, init=False, repr=False)` | The exception this node started with in the current tick, raised once that tick is complete. |
| `plot_specifications` | `NodePlotSpec` | `plot_specification_field(NodePlotSpec.create_cancel_style)` | Draws this node in the style of a node cancelling the statechart. |

#### `CancelStatechart.create_structure_copy`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L3251-L3252`](../../../../../cramph/src/cramph/node.py#L3251-L3252) (2 LOC)

```python
def create_structure_copy(self) -> CancelStatechart
```

**Explanation:** Implementation defined in source.

**Returns:** `CancelStatechart` — A node of the base class of this node's kind, with the same name and owners, see `cramph.statechart.Statechart.create_structure_copy`.

**Implementation Details:**
- Key calls: `CancelStatechart`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.create_structure_copy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.create_structure_copy`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:255 (test_structure_copy_keeps_plot_specs)`

#### `CancelStatechart.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L3254-L3255`](../../../../../cramph/src/cramph/node.py#L3254-L3255) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.build_artifacts`
- Test references: `test/cramph_test/test_statechart/test_statechart_executor.py:317 (NodeRequiringACountingContext.build_artifacts)`

#### `CancelStatechart.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/node.py:L3257-L3258`](../../../../../cramph/src/cramph/node.py#L3257-L3258) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._pending_exception`
- Key calls: `self.create_exception`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

#### `CancelStatechart.has_pending_exception`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L3261-L3266`](../../../../../cramph/src/cramph/node.py#L3261-L3266) (6 LOC)

```python
@property
def has_pending_exception(self) -> bool
```

**Explanation:** Read-only property returning `self._pending_exception is not None`.

**Returns:** `bool` — Whether this node started in the current tick, so its exception is still to be raised.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:997 (Statechart._end_if_cancelled)`

#### `CancelStatechart.pending_exception`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L3269-L3274`](../../../../../cramph/src/cramph/node.py#L3269-L3274) (6 LOC)

```python
@property
def pending_exception(self) -> Exception | None
```

**Explanation:** Read-only property returning `self._pending_exception`.

**Returns:** `Exception | None` — The exception this node started with in the current tick and is still to raise, None if there is none.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:1010 (Statechart._end_if_cancelled)`

#### `CancelStatechart.raise_pending_exception`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L3276-L3284`](../../../../../cramph/src/cramph/node.py#L3276-L3284) (9 LOC)

```python
def raise_pending_exception(self) -> None
```

**Explanation:** Raises the exception this node started with in the current tick, if any.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._pending_exception`
- Raises: `exception`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:1014 (Statechart._end_if_cancelled)`

#### `CancelStatechart.create_exception`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node.py:L3286-L3290`](../../../../../cramph/src/cramph/node.py#L3286-L3290) (5 LOC)

```python
def create_exception(self) -> Exception
```

**Explanation:** Implementation defined in source.

**Returns:** `Exception` — The exception that cancels the statechart.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.monitors.progress_monitors._CancelBecauseNoProgress.create_exception`, `giskardpy.motion_statechart.tasks.collision_avoidance._CancelBecauseCollisionViolated.create_exception`
- Intra-package callers: `cramph/src/cramph/node.py:3258 (CancelStatechart.on_start)`

#### `CancelStatechart.when_true`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L3293-L3308`](../../../../../cramph/src/cramph/node.py#L3293-L3308) (16 LOC)

```python
@classmethod
def when_true(cls, *, node: StatechartNode, exception: Exception | None=None) -> Self
```

**Explanation:** Factory method for creating a CancelStatechart node that activates once the given
node observes True or succeeded.

**Parameters:**
- `node`: `StatechartNode` — The node whose goal activates the created node.
- `exception`: `Exception | None` = `None` — The exception raised on activation, defaults to one naming the given node.

**Returns:** `Self` — The new CancelStatechart node.

**Implementation Details:**
- Key calls: `cls._observing_true_or_succeeded`, `cls`, `CancelledByNodeReachingItsGoal`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (16 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 16)
- Test references: `test/cramph_test/test_orm/test_orm.py:104 (cancelled_statechart)`, `test/cramph_test/test_statechart/test_json_parsing.py:206 (test_structure_copy_keeps_the_base_kinds_of_the_statechart_nodes)`, `test/cramph_test/test_statechart/test_json_parsing.py:284 (test_cancel_statechart)`, `test/cramph_test/test_statechart/test_node_json_round_trips.py:125 (_cases)`, `test/cramph_test/test_statechart/test_node_removal.py:93 (test_removing_a_terminal_node_forgets_it_as_a_way_to_end)` (+11 more)

#### `CancelStatechart.when_failed`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L3311-L3326`](../../../../../cramph/src/cramph/node.py#L3311-L3326) (16 LOC)

```python
@classmethod
def when_failed(cls, *, node: StatechartNode, exception: Exception | None=None) -> Self
```

**Explanation:** Factory method for creating a CancelStatechart node that activates once the given
node ended by failing.

**Parameters:**
- `node`: `StatechartNode` — The node whose failure activates the created node.
- `exception`: `Exception | None` = `None` — The exception raised on activation, defaults to one naming the given node.

**Returns:** `Self` — The new CancelStatechart node.

**Implementation Details:**
- Key calls: `cls`, `CancelledByNodeFailing`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:1552 (TestEndStatechart.test_cancel_statechart_when_failed_raises_once_the_node_fails)`, `test/cramph_test/test_statechart/test_statechart.py:1584 (TestEndStatechart.test_cancel_statechart_when_failed_without_exception_names_the_node)`

#### `CancelStatechart.when_all_true`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L3329-L3344`](../../../../../cramph/src/cramph/node.py#L3329-L3344) (16 LOC)

```python
@classmethod
def when_all_true(cls, *, nodes: list[StatechartNode], exception: Exception) -> Self
```

**Explanation:** Factory method for creating a CancelStatechart node that activates once *all* of the
given nodes observe True or succeeded.

**Parameters:**
- `nodes`: `list[StatechartNode]` — The nodes whose goals activate the created node.
- `exception`: `Exception` — The exception raised on activation.

**Returns:** `Self` — The new CancelStatechart node.

**Implementation Details:**
- Key calls: `sm.logic_and`, `cls._observing_true_or_succeeded`, `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:1492 (TestEndStatechart.test_cancel_statechart_when_all_true_accepts_a_single_node)`

#### `CancelStatechart.when_any_true`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/node.py:L3347-L3362`](../../../../../cramph/src/cramph/node.py#L3347-L3362) (16 LOC)

```python
@classmethod
def when_any_true(cls, *, nodes: list[StatechartNode], exception: Exception) -> Self
```

**Explanation:** Factory method for creating a CancelStatechart node that activates once *any* of the
given nodes observes True or succeeded.

**Parameters:**
- `nodes`: `list[StatechartNode]` — The nodes whose goals activate the created node.
- `exception`: `Exception` — The exception raised on activation.

**Returns:** `Self` — The new CancelStatechart node.

**Implementation Details:**
- Key calls: `sm.logic_or`, `cls._observing_true_or_succeeded`, `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:1507 (TestEndStatechart.test_cancel_statechart_when_any_true_accepts_a_single_node)`
