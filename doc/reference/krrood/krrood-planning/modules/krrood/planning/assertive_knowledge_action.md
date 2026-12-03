[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-planning`)](../../../README.md)

# Module `krrood.planning.assertive_knowledge_action`

- **Source:** [`krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py`](../../../../../../../krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py) (111 lines)
- **Package / Subpackage:** `krrood/krrood-planning`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (5 active, 1 test-only, 0 unreferenced)

## Overview

Defines the abstract `AssertiveKnowledgeAction` dataclass representing declarative planning actions whose init fields are action parameters and whose `precondition()` and `effects()` methods are written as EQL symbolic expressions. Provides `applicable_actions()` to synthesize an EQL `an(inference(cls)(...)).where(...)` query enumerating all valid groundings in a given `State`, and `to_symbolic()` to lift a ground action's concrete parameter objects into EQL `Literal` expressions for precondition checking and effect evaluation.

> **Module docstring:** Assertive knowledge actions - actions whose parameters an EQL precondition constrains and whose
effects change a state - and the ground actions they stand for.

## Contents

- **Classes:** [`AssertiveKnowledgeAction`](#class-assertiveknowledgeaction) (6 methods)

## Classes

### Class `AssertiveKnowledgeAction`

**Source:** [`krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:L30-L111`](../../../../../../../krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py#L30-L111) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 7 test

An action whose init dataclass fields are its parameters; an instance whose fields
hold objects is a *ground action*. `precondition` and `effects` read the
parameters as EQL expressions: variables in `applicable_actions`, or the
literals `to_symbolic` gives a ground action, as in this example::

    from dataclasses import dataclass
    from krrood.entity_query_language.factories import a
    from krrood.planning.effect import Assignment
    from krrood.planning.state import State
    from krrood.symbol_graph.symbol_graph import Symbol
    @dataclass(kw_only=True, eq=False)
    class Lamp(Symbol):
        on: bool
    @dataclass(kw_only=True)
    class SwitchOn(AssertiveKnowledgeAction):
        lamp: Lamp
        def precondition(self):
            return self.lamp.on == False
        def effects(self):
            return [Assignment(fact=self.lamp.on == True)]
    lamp = Lamp(on=False)
    (action,) = SwitchOn.applicable_actions().tolist(state=State())
    a(Lamp).on.tolist(state=State().apply_action(action=action))  # [True]

#### `AssertiveKnowledgeAction.precondition`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:L58-L62`](../../../../../../../krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py#L58-L62) (5 LOC)

```python
@abstractmethod
def precondition(self) -> ConditionType
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `ConditionType` — The condition on the parameters a state satisfies where this action is applicable.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:190 (State.apply_action)`
- Test references: `test/krrood_test/test_planning/test_assertive_knowledge_action.py:152 (test_ground_action_whose_precondition_holds_is_applicable)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:160 (test_ground_action_whose_precondition_fails_is_not_applicable)`

#### `AssertiveKnowledgeAction.effects`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:L65-L69`](../../../../../../../krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py#L65-L69) (5 LOC)

```python
@abstractmethod
def effects(self) -> list[Effect]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[Effect]` — What applying this action changes, each effect read in the state the action is applied in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:196 (State.apply_action)`

#### `AssertiveKnowledgeAction.parameters`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:L72-L77`](../../../../../../../krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py#L72-L77) (6 LOC)

```python
@classproperty
def parameters(cls) -> tuple[Field, ...]
```

**Explanation:** Class-level property returning `tuple((parameter for parameter in fields(cls) if parameter.init))`.

**Returns:** `tuple[Field, ...]` — The dataclass fields a ground action is built from: those passed to its constructor.

**Implementation Details:**
- Key calls: `tuple`, `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:87 (AssertiveKnowledgeAction.parameter_values)`, `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:99 (AssertiveKnowledgeAction.applicable_actions)`

#### `AssertiveKnowledgeAction.parameter_values`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:L80-L88`](../../../../../../../krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py#L80-L88) (9 LOC)

```python
@property
def parameter_values(self) -> dict[str, Any]
```

**Explanation:** Read-only property returning `{parameter.name: getattr(self, parameter.name) for parameter in self.parameters}`.

**Returns:** `dict[str, Any]` — The object each parameter of this ground action holds, by parameter name.

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:109 (AssertiveKnowledgeAction.to_symbolic)`, `krrood/krrood-planning/src/krrood/planning/state.py:181 (State.apply_action)`

#### `AssertiveKnowledgeAction.applicable_actions`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:L91-L101`](../../../../../../../krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py#L91-L101) (11 LOC)

```python
@classmethod
def applicable_actions(cls) -> Entity[Self]
```

**Explanation:** Implementation defined in source.

**Returns:** `Entity[Self]` — The query whose results, evaluated in a state, are a ground action for every binding of the parameters that satisfies the precondition there, each parameter ranging over the instances of its field's type that exist there.

**Implementation Details:**
- Key calls: `an(inference(cls)(**variables)).where`, `an`, `inference(cls)`, `inference`, `cls(**variables).precondition`, `cls`, `variable`, `get_field_type_endpoint`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/krrood_test/test_planning/test_assertive_knowledge_action.py:70 (discardable_blocks)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:80 (test_applicable_actions_is_a_query)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:89 (test_applicable_actions_bind_every_parameter_that_satisfies_the_precondition)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:97 (test_applicable_actions_are_evaluated_lazily)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:109 (test_applicable_actions_read_the_state)` (+2 more)

#### `AssertiveKnowledgeAction.to_symbolic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:L103-L111`](../../../../../../../krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py#L103-L111) (9 LOC)

```python
def to_symbolic(self) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — A copy of this ground action whose fields hold a literal of the object each field of this action holds.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `literal`, `self.parameter_values.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:188 (State.apply_action)`
- Test references: `test/krrood_test/test_planning/test_assertive_knowledge_action.py:152 (test_ground_action_whose_precondition_holds_is_applicable)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:160 (test_ground_action_whose_precondition_fails_is_not_applicable)`
