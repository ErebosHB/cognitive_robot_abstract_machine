[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.random_events_experiments.task_condition_survey.rlbench_condition_survey`

- **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py) (268 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Static AST reader (`RLBenchPredicateVocabulary`, `RLBenchConditionSurvey`) for RLBench task success conditions. Instead of control-flow analysis, locates `register_success_conditions([...])` calls (including list variables assigned earlier in the class), expands `ConditionSet` (conjunction), `OrConditions` (disjunction), and `negated=True` flags, and classifies RLBench's closed set of condition classes (`JointCondition`, `FollowCondition`, `DetectedCondition`, `GraspedCondition`, etc.).

> **Module docstring:** This module reads the success condition every RLBench task states.

RLBench does not compute its conditions: a task *registers* them, as a list of condition
objects each standing for one requirement, and the task succeeds when all of them are
met. So the condition is already a composed structure in the source, and reading it
needs no control flow to be followed -- which is why RLBench is the suite where what the
survey recovers is least in doubt.

What each registered condition states is read from that condition class rather than from
the task: a class bounding a quantity the task passes it states a continuous condition,
while one testing a relation states a condition over a finite domain.

The suite is read from source and never imported, so neither RLBench nor the simulator
it drives has to be installed.

## Contents

- **Classes:** [`RLBenchPredicateVocabulary`](#class-rlbenchpredicatevocabulary) (0 methods), [`RLBenchConditionSurvey`](#class-rlbenchconditionsurvey) (10 methods)

## Classes

### Class `RLBenchPredicateVocabulary`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L43-L77`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L43-L77) | **Bases:** `PredicateVocabulary` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

Classifies the conditions RLBench's tasks register.

Every requirement is one of a small set of condition classes, so these are
recognised by name outright rather than by convention. A class the task passes a
threshold to bounds a continuous quantity; one testing whether an object is held,
detected or absent states a condition over a finite domain.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `exact_kinds` | `dict[str, PredicateKind]` | `field(default_factory=lambda: {'JointCondition': PredicateKind.CONTINUOUS, 'FollowCondition': PredicateKind.CONTINUOUS, 'DetectedCondition': PredicateKind.DISCRETE, 'DetectedSeveralCondition': PredicateKind.DISCRETE, 'GraspedCondition': PredicateKind.DISCRETE, 'NothingGrasped': PredicateKind.DISCRETE, 'EmptyCondition': PredicateKind.DISCRETE, 'ColorCondition': PredicateKind.DISCRETE})` | Kind each of RLBench's condition classes states.  > **Note:** `DetectedCondition` asks a proximity sensor whether it detects an object.     The volume that sensor covers is set in the scene rather than by the task, so the     task states a relation and not a bound, and it is read as discrete for the same     reason a contact check is. |
| `name_rules` | `tuple[PredicateNameRule, ...]` | `()` | No naming convention is consulted, since the suite's conditions are a closed set. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RLBenchConditionSurvey`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L84-L268`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L84-L268) | **Bases:** `TaskConditionReader` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Reads every RLBench task's success condition from the conditions it registers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `vocabulary` | `PredicateVocabulary` | `field(default_factory=RLBenchPredicateVocabulary)` | Classifies the conditions RLBench's tasks register. |
| `registration_name` | `ClassVar[str]` | `'register_success_conditions'` | Name of the call a task states its success condition through. |
| `composing_conditions` | `ClassVar[dict[str, Callable[..., SymbolicExpression]]]` | `{'ConditionSet': and_, 'OrConditions': or_}` | Condition classes that compose other conditions, and the condition each one states. |

#### `RLBenchConditionSurvey.condition_of_class`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L107-L130`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L107-L130) (24 LOC)

```python
def condition_of_class(self, task: ast.ClassDef) -> StatedTaskCondition | None
```

**Explanation:** A task registers its conditions while setting itself up, or once its variation is
known, so the registration is looked for anywhere in the class rather than in one
named method.

> **Note:** A task registering its conditions per variation states a condition per
    variation. The first registration read stands for the task, so a suite of
    variations is counted once.

**Parameters:**
- `task`: `ast.ClassDef` — A class that may define a task.

**Returns:** `StatedTaskCondition | None` — The conjunction of the conditions it registers, since a task succeeds only when every registered condition is met, or `None` when it registers none.

**Implementation Details:**
- Key calls: `StatedTaskCondition`, `self.condition_of_all`, `UnreadCondition.found`, `self.registered_conditions`, `self.states_a_condition`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.random_events_experiments.task_condition_survey.condition_extraction.TaskConditionReader.condition_of_class) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.condition_extraction.TaskConditionReader.condition_of_class`

#### `RLBenchConditionSurvey.states_a_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L132-L142`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L132-L142) (11 LOC)

```python
def states_a_condition(self, task: ast.ClassDef) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `task`: `ast.ClassDef` — A class that may define a task.

**Returns:** `bool` — Whether it registers success conditions at all.

**Implementation Details:**
- Key calls: `any`, `isinstance`, `ast.walk`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:121 (RLBenchConditionSurvey.condition_of_class)`

#### `RLBenchConditionSurvey.registered_conditions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L144-L173`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L144-L173) (30 LOC)

```python
def registered_conditions(self, task: ast.ClassDef) -> list[ast.expr] | None
```

**Explanation:** Locates the list of condition AST nodes passed to `self.register_success_conditions(...)` inside an RLBench task `ClassDef`. Pre-indexes any local `name = [...]` list assignments in the class so both inline list literals and named condition lists resolve to their `ast.List.elts`, returning `None` if no readable list registration exists.

**Contract (Docstring):** A task either registers a list outright or names it first, and naming it states the
same conditions.

**Parameters:**
- `task`: `ast.ClassDef` — The class defining the task.

**Returns:** `list[ast.expr] | None` — The conditions it registers, or `None` when it registers none the survey can read.

**Implementation Details:**
- Key calls: `ast.walk`, `isinstance`, `lists_by_name.get`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:123 (RLBenchConditionSurvey.condition_of_class)`

#### `RLBenchConditionSurvey.condition_of_all`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L175-L180`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L175-L180) (6 LOC)

```python
def condition_of_all(self, conditions: list[ast.expr]) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `conditions`: `list[ast.expr]` — The conditions a task requires together.

**Returns:** `SymbolicExpression` — The condition requiring all of them.

**Implementation Details:**
- Key calls: `and_`, `self.condition_of_registered`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:130 (RLBenchConditionSurvey.condition_of_class)`

#### `RLBenchConditionSurvey.condition_of_registered`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L182-L201`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L182-L201) (20 LOC)

```python
def condition_of_registered(self, condition: ast.expr) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition`: `ast.expr` — One registered condition.

**Returns:** `SymbolicExpression` — The condition it states, which is a composition when it composes others and a relation otherwise.

**Implementation Details:**
- Key calls: `self.is_negated`, `not_`, `self.vocabulary.classify(name).relation_stated_of`, `self.vocabulary.classify`, `SceneObject.written_as`, `self.objects_stated_of`, `self.condition_of_composition`, `self.composing_conditions.get`, `self.condition_class_name`, `isinstance` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:180 (RLBenchConditionSurvey.condition_of_all)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:221 (RLBenchConditionSurvey.condition_of_composition)`

#### `RLBenchConditionSurvey.condition_of_composition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L203-L222`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L203-L222) (20 LOC)

```python
def condition_of_composition(self, condition: ast.Call, composition: Callable[..., SymbolicExpression]) -> SymbolicExpression
```

**Explanation:** > **Note:** A set of conditions may also require that they be met in a given order.
    Ordering is a constraint on the sequence of states rather than on any one state,
    so it is outside what this survey represents and is not recorded: such a set is
    read as requiring its members, which is what its members state.

**Parameters:**
- `condition`: `ast.Call` — A condition composing others.
- `composition`: `Callable[..., SymbolicExpression]` — The condition its composition states.

**Returns:** `SymbolicExpression` — That composition over the conditions it composes.

**Implementation Details:**
- Key calls: `composition`, `self.condition_of_registered`, `isinstance`, `UnreadCondition.found`, `self.condition_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:194 (RLBenchConditionSurvey.condition_of_registered)`

#### `RLBenchConditionSurvey.condition_class_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L225-L234`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L225-L234) (10 LOC)

```python
@staticmethod
def condition_class_name(function: ast.expr) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `function`: `ast.expr` — The expression naming the condition class.

**Returns:** `str` — The class's own name, without the module it was reached through.

**Implementation Details:**
- Key calls: `type`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:191 (RLBenchConditionSurvey.condition_of_registered)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:218 (RLBenchConditionSurvey.condition_of_composition)`

#### `RLBenchConditionSurvey.is_negated`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L237-L247`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L237-L247) (11 LOC)

```python
@staticmethod
def is_negated(condition: ast.Call) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition`: `ast.Call` — A registered condition.

**Returns:** `bool` — Whether it requires its own test to fail.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:199 (RLBenchConditionSurvey.condition_of_registered)`

#### `RLBenchConditionSurvey.objects_stated_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L250-L260`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L250-L260) (11 LOC)

```python
@staticmethod
def objects_stated_of(condition: ast.Call) -> str
```

**Explanation:** > **Note:** Every argument counts here, unlike a computed condition where the scene
    is passed to each predicate and carries nothing: a registered condition is
    constructed from the objects it is about alone.

**Parameters:**
- `condition`: `ast.Call` — A registered condition.

**Returns:** `str` — The objects it is stated of, as written, so that one condition class applied to two objects states two conditions rather than one.

**Implementation Details:**
- Key calls: `', '.join`, `ast.unparse`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:197 (RLBenchConditionSurvey.condition_of_registered)`

#### `RLBenchConditionSurvey.for_installed_rlbench`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:L263-L268`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py#L263-L268) (6 LOC)

```python
@classmethod
def for_installed_rlbench(cls) -> RLBenchConditionSurvey
```

**Explanation:** Implementation defined in source.

**Returns:** `RLBenchConditionSurvey` — A survey reading the task definitions of the installed RLBench.

**Implementation Details:**
- Key calls: `cls`, `cls.installed_source_directory`
- Raises: `SuiteSourceNotFound` (When RLBench is not installed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:484 (main)`
