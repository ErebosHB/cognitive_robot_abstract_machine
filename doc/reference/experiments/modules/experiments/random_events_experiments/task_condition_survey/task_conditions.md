[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.random_events_experiments.task_condition_survey.task_conditions`

- **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py) (792 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 20 classes, 0 top-level functions, 43 total functions/methods (43 active, 0 test-only, 0 unreferenced)

## Overview

Defines the symbolic EQL vocabulary for representing statically extracted task success conditions (`SceneObject`, `PredicateKind`, `StatedRelation` and `MeasuredValue` subclasses, `UnreadCondition`, `ConstantCondition`, `StatedProposition`, `AssertedRelation`, `MeasuredComparison`, `ConditionKind`, `StatedTaskCondition`, `PredicateNameRule`, `PredicateVocabulary`, `ConditionIsNotObservable`). Provides verbalization fragments and structural introspection (`propositions()`, `quantifications()`, `unread_parts()`, `kind`) while raising `ConditionIsNotObservable` if an extracted static predicate is ever invoked directly.

> **Module docstring:** States a task's success condition as an Entity Query Language expression. A task suite
brings its relations and measured values as subclasses of
`krrood.entity_query_language.predicate.Predicate` and
`krrood.entity_query_language.predicate.SymbolicFunction`, named by its `PredicateVocabulary`.

## Contents

- **Classes:** [`ConditionIsNotObservable`](#class-conditionisnotobservable) (2 methods), [`SceneObject`](#class-sceneobject) (3 methods), [`PredicateKind`](#class-predicatekind) (2 methods), [`StatedRelation`](#class-statedrelation) (2 methods), [`DiscreteRelation`](#class-discreterelation) (0 methods), [`ContinuousRelation`](#class-continuousrelation) (0 methods), [`UnclassifiedRelation`](#class-unclassifiedrelation) (0 methods), [`MeasuredValue`](#class-measuredvalue) (2 methods), [`DiscreteValue`](#class-discretevalue) (0 methods), [`ContinuousValue`](#class-continuousvalue) (0 methods), [`UnclassifiedValue`](#class-unclassifiedvalue) (0 methods), [`UnreadCondition`](#class-unreadcondition) (3 methods), [`ConstantCondition`](#class-constantcondition) (2 methods), [`StatedProposition`](#class-statedproposition) (6 methods), [`AssertedRelation`](#class-assertedrelation) (4 methods), [`MeasuredComparison`](#class-measuredcomparison) (7 methods), [`ConditionKind`](#class-conditionkind) (1 methods), [`StatedTaskCondition`](#class-statedtaskcondition) (6 methods), [`PredicateNameRule`](#class-predicatenamerule) (1 methods), [`PredicateVocabulary`](#class-predicatevocabulary) (2 methods)

## Classes

### Class `ConditionIsNotObservable`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L45-L68`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L45-L68) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Raised when a condition read from a suite's source is asked for its truth.

A survey reads what a task states and never runs it, so the objects a condition is
stated of are source text and no scene is at hand to check them against.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stated_under` | `str` | *(required)* | The name the unobservable condition is stated under. |

#### `ConditionIsNotObservable.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L58-L62`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L58-L62) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ConditionIsNotObservable.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L64-L68`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L64-L68) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SceneObject`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L75-L118`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L75-L118) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 10 prod, 16 test

An object a scene provides, identified by the source text a task names it with.

A survey reads a suite's source and never runs it, so the only handle on an object
is how the task writes it. Conditions stated of differently written objects are
therefore different conditions, which is what keeps one relation applied to two
objects from counting as one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `named_as` | `str` | *(required)* | The source text naming the object. |

#### `SceneObject.written_as`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L91-L96`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L91-L96) (6 LOC)

```python
@classmethod
def written_as(cls, source_text: str) -> Literal
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `source_text`: `str` — The objects as the task writes them.

**Returns:** `Literal` — The EQL literal standing for them.

**Implementation Details:**
- Key calls: `Literal`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:577 (ConditionExtractor.condition_of_expression)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:755 (ConditionExtractor.measured_over)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:812 (ConditionExtractor.objects_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:197 (RLBenchConditionSurvey.condition_of_registered)`
- Test references: `test/experiments_test/test_task_condition_survey/test_task_conditions.py:38 (relation)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:52 (measured_value)`

#### `SceneObject.provided_by_the_scene`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L99-L107`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L99-L107) (9 LOC)

```python
@classmethod
def provided_by_the_scene(cls) -> Variable
```

**Explanation:** The collection's contents are settled by the scene rather than by the task, so the
variable is declared without a domain: what it ranges over is not in the source.

**Returns:** `Variable` — An EQL variable standing for any one object of a collection the scene provides, which is what a quantified condition is stated of.

**Implementation Details:**
- Key calls: `Variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 11)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:476 (ConditionExtractor.quantify_over)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:840 (ConditionExtractor.quantified_comprehension)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:129 (test_first_order_condition_is_refused_rather_than_instantiated)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:141 (test_first_order_condition_is_refused_wherever_it_is_quantified)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:151 (test_first_order_condition_has_no_fixed_variable_set)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:302 (test_first_order_conditions_are_counted_and_left_out_of_the_representation_cost)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:323 (test_first_order_conditions_still_count_towards_their_kind)` (+6 more)

#### `SceneObject.named_by`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L110-L118`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L110-L118) (9 LOC)

```python
@staticmethod
def named_by(objects: Variable) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `objects`: `Variable` — The EQL variable a condition is stated of.

**Returns:** `str` — The objects it stands for, as the task writes them, which is the quantifier's own naming when the condition is stated of a quantified object.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:526 (AssertedRelation.stated_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:583 (MeasuredComparison.stated_of)`

### Class `PredicateKind`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L124-L174`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L124-L174) | **Bases:** `enum.Enum` | **Class references:** 50 prod, 44 test

What kind of condition a name is stated under, and therefore which question a
`krrood.random_events` representation of it has to answer.

#### `PredicateKind.relation_stated_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L148-L160`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L148-L160) (13 LOC)

```python
def relation_stated_of(self, stated_under: str, objects: Variable) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `stated_under`: `str` — The dotted name the task states the relation under.
- `objects`: `Variable` — The objects it is stated of.

**Returns:** `SymbolicExpression` — The EQL condition asserting that the relation holds of them.

**Implementation Details:**
- Key calls: `{PredicateKind.DISCRETE: DiscreteRelation, PredicateKind.CONTINUOUS: ContinuousRelation, PredicateKind.UNCLASSIFIED: Unc`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:268 (ConditionExtractor.relation_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:196 (RLBenchConditionSurvey.condition_of_registered)`
- Test references: `test/experiments_test/test_task_condition_survey/test_task_conditions.py:38 (relation)`

#### `PredicateKind.value_measured_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L162-L174`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L162-L174) (13 LOC)

```python
def value_measured_over(self, stated_under: str, objects: Variable) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `stated_under`: `str` — The dotted name the task takes the measure under.
- `objects`: `Variable` — The objects it is measured over.

**Returns:** `SymbolicExpression` — The EQL value the task compares, which becomes a condition once compared.

**Implementation Details:**
- Key calls: `{PredicateKind.DISCRETE: DiscreteValue, PredicateKind.CONTINUOUS: ContinuousValue, PredicateKind.UNCLASSIFIED: Unclassif`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:629 (ConditionExtractor.condition_of_comparison)`
- Test references: `test/experiments_test/test_task_condition_survey/test_task_conditions.py:52 (measured_value)`

### Class `StatedRelation`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L181-L221`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L181-L221) | **Bases:** `Predicate`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 0 test

A relation a task's success condition states of the objects a scene provides.

A relation is what a condition applies without writing a bound of its own: a
containment, a contact, or a helper hiding the threshold it thresholds. What the
relation means is left to the suite; what is recorded is the name it is stated
under, the objects it is stated of, and the kind of set it describes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stated_under` | `str` | *(required)* | The dotted name the task states the relation under. |
| `objects` | `Variable` | *(required)* | The objects the relation is stated of. |
| `kind` | `ClassVar[PredicateKind]` | *(required)* | The kind of set this relation describes. |

#### `StatedRelation.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L206-L207`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L206-L207) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `ConditionIsNotObservable`
- Raises: `ConditionIsNotObservable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `StatedRelation._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L210-L221`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L210-L221) (12 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — The clause *"<objects> satisfies <relation>"*, which is all a relation read from source says: the suite names the requirement and the objects meet it.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Verb`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `DiscreteRelation`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L225-L233`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L225-L233) | **Bases:** `StatedRelation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

A relation over a finite domain of states, such as a containment or a contact.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `ClassVar[PredicateKind]` | `PredicateKind.DISCRETE` | A finite domain, so a symbolic variable represents it exactly. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ContinuousRelation`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L237-L247`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L237-L247) | **Bases:** `StatedRelation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

A relation defined by a threshold on a continuous quantity, which the task states by
name rather than by writing the threshold itself.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `ClassVar[PredicateKind]` | `PredicateKind.CONTINUOUS` | A bound on a real quantity, so how exactly it is represented depends on the region it describes. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnclassifiedRelation`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L251-L259`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L251-L259) | **Bases:** `StatedRelation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

A relation whose kind the suite's vocabulary does not establish.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `ClassVar[PredicateKind]` | `PredicateKind.UNCLASSIFIED` | Unestablished, so the survey makes no claim about representing it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MeasuredValue`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L266-L305`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L266-L305) | **Bases:** `SymbolicFunction`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 0 test

A value a task's condition measures over the objects a scene provides, in order to
compare it.

A condition that writes its own bound states a comparison, so what it names is a
value and the bound is EQL's comparison over it. The bound itself stays as the task
writes it, which is a number when the task writes a literal and the source text of
the bound otherwise.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stated_under` | `str` | *(required)* | The dotted name the task takes the measure under. |
| `objects` | `Variable` | *(required)* | The objects the value is measured over. |
| `kind` | `ClassVar[PredicateKind]` | *(required)* | The kind of set a comparison of this value describes. |

#### `MeasuredValue.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L292-L293`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L292-L293) (2 LOC)

```python
def __call__(self) -> Any
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `Any`

**Implementation Details:**
- Key calls: `ConditionIsNotObservable`
- Raises: `ConditionIsNotObservable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `MeasuredValue._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L296-L305`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L296-L305) (10 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — The noun phrase naming the value, as *"the <kind> value of <measure> and <objects>"*.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `DiscreteValue`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L309-L318`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L309-L318) | **Bases:** `MeasuredValue` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

A value drawn from a finite domain, such as a mode or a state a task compares by
name.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `ClassVar[PredicateKind]` | `PredicateKind.DISCRETE` | A finite domain, so a symbolic variable represents a comparison of it exactly. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ContinuousValue`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L322-L331`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L322-L331) | **Bases:** `MeasuredValue` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

A real quantity, such as a distance or a displacement a task bounds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `ClassVar[PredicateKind]` | `PredicateKind.CONTINUOUS` | A real quantity, so how exactly a bound on it is represented depends on the region the bound describes. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnclassifiedValue`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L335-L343`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L335-L343) | **Bases:** `MeasuredValue` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

A value whose kind the suite's vocabulary does not establish.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `ClassVar[PredicateKind]` | `PredicateKind.UNCLASSIFIED` | Unestablished, so the survey makes no claim about representing it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnreadCondition`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L350-L385`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L350-L385) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 11 prod, 4 test

A part of a success condition the survey did not read.

Stated rather than dropped, so a survey reports its own coverage instead of
presenting a partial reading as a complete one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `description` | `Variable` | *(required)* | What was found in place of a condition the survey recognises. |

#### `UnreadCondition.found`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L364-L369`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L364-L369) (6 LOC)

```python
@classmethod
def found(cls, description: str) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `description`: `str` — What was found in place of a condition the survey recognises.

**Returns:** `SymbolicExpression` — The EQL condition standing for the part that was not read.

**Implementation Details:**
- Key calls: `cls`, `Literal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:306 (ConditionExtractor.condition_of_return)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:567 (ConditionExtractor.condition_of_expression)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:580 (ConditionExtractor.condition_of_expression)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:607 (ConditionExtractor.condition_of_combined_outcomes)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:701 (ConditionExtractor.bound_stated_by)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:126 (RLBenchConditionSurvey.condition_of_class)` (+2 more)
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:118 (test_unread_condition_is_refused_rather_than_guessed)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:230 (test_unread_part_is_reported_rather_than_dropped)`

#### `UnreadCondition.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L371-L372`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L371-L372) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `ConditionIsNotObservable`
- Raises: `ConditionIsNotObservable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `UnreadCondition._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L375-L385`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L375-L385) (11 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — The clause *"<description> stays unread"*.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Verb`, `Noun.bare`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `ConstantCondition`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L391-L424`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L391-L424) | **Bases:** `enum.Enum` | **Class references:** 14 prod, 8 test

The outcome a bare `return True` or `return False` states, which decides nothing
about a scene but still composes with what surrounds it.

#### `ConstantCondition.expression`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L408-L412`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L408-L412) (5 LOC)

```python
@property
def expression(self) -> Literal
```

**Explanation:** Read-only property returning `Literal(_value_=self.value, _name__=self.name.lower())`.

**Returns:** `Literal` — The EQL literal stating this outcome.

**Implementation Details:**
- Key calls: `Literal`, `self.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 18, tests: 22)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:562 (ConditionExtractor.condition_of_expression)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:203 (test_outcome_settled_outright_costs_nothing_to_require)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:83 (test_named_intermediates_are_resolved_into_the_returned_condition)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:102 (test_guard_clause_returning_false_states_a_conjunction)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:136 (test_condition_stated_of_a_quantified_object_is_stated_of_the_bound_variable)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:213 (test_all_over_a_comprehension_states_a_universal_quantification)` (+17 more)

#### `ConstantCondition.stated_by`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L415-L424`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L415-L424) (10 LOC)

```python
@classmethod
def stated_by(cls, expression: SymbolicExpression) -> ConstantCondition | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression` — An EQL condition.

**Returns:** `ConstantCondition | None` — The outcome it states outright, or `None` when it depends on a scene.

**Implementation Details:**
- Key calls: `cls`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:157 (ConditionEventTranslator.event_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:370 (ConditionExtractor.condition_of_if)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:466 (ConditionExtractor.condition_of_for)`
- Test references: `test/experiments_test/test_task_condition_survey/test_task_conditions.py:254 (test_constant_condition_is_recovered_from_the_condition_it_states)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:258 (test_constant_condition_is_recovered_from_the_condition_it_states)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:268 (test_a_relation_states_no_constant_outcome)`

### Class `StatedProposition`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L431-L507`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L431-L507) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 10 prod, 0 test

One indivisible statement a task's condition makes about a scene.

Everything above it is EQL's own composition, so this is where the survey's
questions -- what kind of set is described, over what objects, and which variable
represents it -- are answered.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicExpression` | *(required)* | The EQL node stating it. |

#### `StatedProposition.stated_by`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L446-L458`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L446-L458) (13 LOC)

```python
@classmethod
def stated_by(cls, expression: SymbolicExpression) -> StatedProposition | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression` — A node of an EQL condition.

**Returns:** `StatedProposition | None` — The proposition it states, or `None` when it composes others rather than stating one of its own.

**Implementation Details:**
- Key calls: `cls.applies`, `AssertedRelation`, `isinstance`, `MeasuredComparison.measure_of`, `MeasuredComparison`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:165 (ConditionEventTranslator.event_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:673 (StatedTaskCondition.propositions)`

#### `StatedProposition.applies`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L461-L478`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L461-L478) (18 LOC)

```python
@staticmethod
def applies(expression: SymbolicExpression, applied: type[Predicate | SymbolicFunction]) -> bool
```

**Explanation:** EQL represents a predicate or a symbolic function applied to variables as an
`krrood.entity_query_language.core.variable.InstantiatedVariable` whose
factory is the class rather than as an instance of it, so what a node applies is
read off that factory.

**Parameters:**
- `expression`: `SymbolicExpression` — A node of an EQL condition.
- `applied`: `type[Predicate | SymbolicFunction]` — The predicate or symbolic function the node may apply.

**Returns:** `bool` — Whether the node applies it.

**Implementation Details:**
- Key calls: `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:456 (StatedProposition.stated_by)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:550 (MeasuredComparison.measure_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:693 (StatedTaskCondition.unread_parts)`

#### `StatedProposition.kind`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L482-L485`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L482-L485) (4 LOC)

```python
@property
@abstractmethod
def kind(self) -> PredicateKind
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `PredicateKind` — The kind of set this proposition describes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 5, tests: 0)
- Overridden by: `experiments.random_events_experiments.task_condition_survey.task_conditions.AssertedRelation.kind`, `experiments.random_events_experiments.task_condition_survey.task_conditions.MeasuredComparison.kind`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:168 (PredicateGeometryVocabulary.geometry_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:170 (PredicateGeometryVocabulary.geometry_of)`

#### `StatedProposition.stated_under`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L489-L492`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L489-L492) (4 LOC)

```python
@property
@abstractmethod
def stated_under(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — The dotted name the task states this proposition under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 0)
- Overridden by: `experiments.random_events_experiments.task_condition_survey.task_conditions.AssertedRelation.stated_under`, `experiments.random_events_experiments.task_condition_survey.task_conditions.MeasuredComparison.stated_under`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:176 (PredicateGeometryVocabulary.geometry_of)`

#### `StatedProposition.stated_of`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L496-L499`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L496-L499) (4 LOC)

```python
@property
@abstractmethod
def stated_of(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — The objects it is stated of, as the task writes them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.random_events_experiments.task_condition_survey.task_conditions.AssertedRelation.stated_of`, `experiments.random_events_experiments.task_condition_survey.task_conditions.MeasuredComparison.stated_of`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:173 (PredicateGeometryVocabulary.geometry_of)`

#### `StatedProposition.variable_name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L503-L507`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L503-L507) (5 LOC)

```python
@property
@abstractmethod
def variable_name(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — What this proposition constrains, which is what two occurrences have to agree on to be represented by one variable.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `experiments.random_events_experiments.task_condition_survey.task_conditions.AssertedRelation.variable_name`, `experiments.random_events_experiments.task_condition_survey.task_conditions.MeasuredComparison.variable_name`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:167 (ConditionEventTranslator.event_of)`

### Class `AssertedRelation`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L511-L534`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L511-L534) | **Bases:** `StatedProposition` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

A relation the condition states of named objects.

#### `AssertedRelation.kind`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L517-L518`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L517-L518) (2 LOC)

```python
@property
def kind(self) -> PredicateKind
```

**Explanation:** Read-only property returning `self.expression._factory_.kind`.

**Returns:** `PredicateKind` — The kind of set this proposition describes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedProposition.kind`
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:575 (MeasuredComparison.kind)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:708 (StatedTaskCondition.kind)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:771 (PredicateVocabulary.classify)`

#### `AssertedRelation.stated_under`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L521-L522`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L521-L522) (2 LOC)

```python
@property
def stated_under(self) -> str
```

**Explanation:** Read-only property returning `self.expression._kwargs_['stated_under']`.

**Returns:** `str` — The dotted name the task states this proposition under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedProposition.stated_under`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:534 (AssertedRelation.variable_name)`

#### `AssertedRelation.stated_of`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L525-L526`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L525-L526) (2 LOC)

```python
@property
def stated_of(self) -> str
```

**Explanation:** Read-only property returning `SceneObject.named_by(self.expression._kwargs_['objects'])`.

**Returns:** `str` — The objects it is stated of, as the task writes them.

**Implementation Details:**
- Key calls: `SceneObject.named_by`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedProposition.stated_of`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:534 (AssertedRelation.variable_name)`

#### `AssertedRelation.variable_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L529-L534`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L529-L534) (6 LOC)

```python
@property
def variable_name(self) -> str
```

**Explanation:** Read-only property returning `f'{self.stated_under}{self.stated_of}'`.

**Returns:** `str` — The relation together with the objects it is stated of, since one relation asserted of two objects states two conditions.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.random_events_experiments.task_condition_survey.task_conditions.StatedProposition.variable_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedProposition.variable_name`

### Class `MeasuredComparison`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L538-L595`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L538-L595) | **Bases:** `StatedProposition` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 0 test

A value the condition measures over named objects and compares against a bound.

#### `MeasuredComparison.measure_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L544-L552`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L544-L552) (9 LOC)

```python
@staticmethod
def measure_of(comparison: Comparator) -> InstantiatedVariable | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `comparison`: `Comparator` — A comparison a condition states.

**Returns:** `InstantiatedVariable | None` — The measured value it compares, or `None` when it compares none.

**Implementation Details:**
- Key calls: `StatedProposition.applies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:452 (StatedProposition.stated_by)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:559 (MeasuredComparison.measure)`

#### `MeasuredComparison.measure`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L555-L559`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L555-L559) (5 LOC)

```python
@property
def measure(self) -> InstantiatedVariable
```

**Explanation:** Read-only property returning `self.measure_of(self.expression)`.

**Returns:** `InstantiatedVariable` — The measured value the comparison bounds.

**Implementation Details:**
- Key calls: `self.measure_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:568 (MeasuredComparison.bound)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:575 (MeasuredComparison.kind)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:579 (MeasuredComparison.stated_under)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:583 (MeasuredComparison.stated_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:593 (MeasuredComparison.variable_name)`

#### `MeasuredComparison.bound`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L562-L571`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L562-L571) (10 LOC)

```python
@property
def bound(self) -> Any
```

**Explanation:** Read-only property returning `compared_against._value_`.

**Returns:** `Any` — What the value is compared against, as the task writes it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:594 (MeasuredComparison.variable_name)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:595 (MeasuredComparison.variable_name)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:346 (test_quantity_bounded_from_both_sides_states_a_bound_each_way)`

#### `MeasuredComparison.kind`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L574-L575`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L574-L575) (2 LOC)

```python
@property
def kind(self) -> PredicateKind
```

**Explanation:** Read-only property returning `self.measure._factory_.kind`.

**Returns:** `PredicateKind` — The kind of set this proposition describes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedProposition.kind`
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:518 (AssertedRelation.kind)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:708 (StatedTaskCondition.kind)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:771 (PredicateVocabulary.classify)`

#### `MeasuredComparison.stated_under`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L578-L579`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L578-L579) (2 LOC)

```python
@property
def stated_under(self) -> str
```

**Explanation:** Read-only property returning `self.measure._kwargs_['stated_under']`.

**Returns:** `str` — The dotted name the task states this proposition under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedProposition.stated_under`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:592 (MeasuredComparison.variable_name)`

#### `MeasuredComparison.stated_of`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L582-L583`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L582-L583) (2 LOC)

```python
@property
def stated_of(self) -> str
```

**Explanation:** Read-only property returning `SceneObject.named_by(self.measure._kwargs_['objects'])`.

**Returns:** `str` — The objects it is stated of, as the task writes them.

**Implementation Details:**
- Key calls: `SceneObject.named_by`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedProposition.stated_of`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:592 (MeasuredComparison.variable_name)`

#### `MeasuredComparison.variable_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L586-L595`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L586-L595) (10 LOC)

```python
@property
def variable_name(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The measured value together with the bound put on it, written in the order the comparison relates them, since bounding one value two ways describes two different sets and a containment does not say the same thing either way round.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.random_events_experiments.task_condition_survey.task_conditions.StatedProposition.variable_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedProposition.variable_name`

### Class `ConditionKind`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L601-L642`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L601-L642) | **Bases:** `enum.Enum` | **Class references:** 5 prod, 21 test

What kinds of proposition a whole success condition combines.

#### `ConditionKind.of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L629-L642`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L629-L642) (14 LOC)

```python
@classmethod
def of(cls, kinds: set[PredicateKind]) -> ConditionKind
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `kinds`: `set[PredicateKind]` — Kinds of the propositions a condition states.

**Returns:** `ConditionKind` — The kind of the condition as a whole.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:707 (StatedTaskCondition.kind)`

### Class `StatedTaskCondition`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L646-L709`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L646-L709) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 25 prod, 12 test

The success condition one task states, as an EQL expression.

Wrapping the expression is what gives a survey its questions in one place: EQL
composes the condition, and this reads back the propositions, the quantifications
and the coverage that composition holds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicExpression` | *(required)* | The EQL condition the task states. |

#### `StatedTaskCondition.nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L660-L666`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L660-L666) (7 LOC)

```python
def nodes(self) -> Iterator[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterator[SymbolicExpression]` — The condition's expression followed by every node nested in it, each once however many times the condition reaches it.

**Implementation Details:**
- Generator function (`yield`s values lazily).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 3, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:673 (StatedTaskCondition.propositions)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:682 (StatedTaskCondition.quantifications)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:692 (StatedTaskCondition.unread_parts)`

#### `StatedTaskCondition.propositions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L668-L674`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L668-L674) (7 LOC)

```python
def propositions(self) -> list[StatedProposition]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatedProposition]` — Every proposition the condition states, each once however many times the condition states it.

**Implementation Details:**
- Key calls: `StatedProposition.stated_by`, `self.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 26)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:128 (ConditionEventTranslator.variables_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:708 (StatedTaskCondition.kind)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:66 (names_stated_by)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:104 (test_guard_clause_returning_false_states_a_conjunction)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:135 (test_condition_stated_of_a_quantified_object_is_stated_of_the_bound_variable)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:154 (test_quantity_compared_through_named_intermediates_keeps_the_measure_it_came_from)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:234 (test_check_compared_against_false_states_its_negation)` (+21 more)

#### `StatedTaskCondition.quantifications`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L676-L683`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L676-L683) (8 LOC)

```python
def quantifications(self) -> list[QuantifiedConditional]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[QuantifiedConditional]` — Every quantification over the objects a scene provides that the condition states.

**Implementation Details:**
- Key calls: `self.nodes`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 8)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:124 (ConditionEventTranslator.variables_of)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:119 (test_loop_deciding_on_the_first_object_states_an_existential_quantification)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:134 (test_condition_stated_of_a_quantified_object_is_stated_of_the_bound_variable)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:170 (test_loop_rejecting_on_the_first_failure_states_a_universal_quantification)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:185 (test_loop_that_only_names_intermediates_states_no_quantification)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:201 (test_quantifying_over_a_collection_makes_a_condition_first_order)` (+3 more)

#### `StatedTaskCondition.unread_parts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L685-L694`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L685-L694) (10 LOC)

```python
def unread_parts(self) -> list[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[str]` — What was found in place of a condition the survey recognises, once per part it did not read.

**Implementation Details:**
- Key calls: `self.nodes`, `StatedProposition.applies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:103 (ConditionEventTranslator.translate)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:700 (StatedTaskCondition.is_fully_read)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:283 (test_unread_phrasing_is_recorded_rather_than_dropped)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:234 (test_unread_part_is_reported_rather_than_dropped)`

#### `StatedTaskCondition.is_fully_read`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L696-L700`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L696-L700) (5 LOC)

```python
def is_fully_read(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the survey recovered the whole condition, with no part left unread.

**Implementation Details:**
- Key calls: `self.unread_parts`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 14)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:455 (stated_conditions)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:84 (test_named_intermediates_are_resolved_into_the_returned_condition)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:103 (test_guard_clause_returning_false_states_a_conjunction)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:200 (test_name_bound_inside_a_loop_is_still_read_after_it)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:282 (test_unread_phrasing_is_recorded_rather_than_dropped)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:366 (test_membership_states_a_containment_the_way_round_it_is_written)` (+9 more)

#### `StatedTaskCondition.kind`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L703-L709`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L703-L709) (7 LOC)

```python
@property
def kind(self) -> ConditionKind
```

**Explanation:** Read-only property returning `ConditionKind.of({proposition.kind for proposition in self.propositions()})`.

**Returns:** `ConditionKind` — The kind of set the condition as a whole describes.

**Implementation Details:**
- Key calls: `ConditionKind.of`, `self.propositions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 9)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:368 (SetKindSurvey.frequencies_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:518 (AssertedRelation.kind)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:575 (MeasuredComparison.kind)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:771 (PredicateVocabulary.classify)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:314 (test_threshold_written_before_the_quantity_states_the_same_bound)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:342 (test_quantity_bounded_from_both_sides_states_a_bound_each_way)`, `test/experiments_test/test_task_condition_survey/test_mani_skill_condition_survey.py:84 (test_condition_combining_a_distance_and_a_relation_is_hybrid)`, `test/experiments_test/test_task_condition_survey/test_rlbench_condition_survey.py:185 (test_condition_combining_a_bound_and_a_relation_is_hybrid)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:116 (test_comparison_takes_its_kind_from_the_value_it_compares)` (+4 more)

### Class `PredicateNameRule`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L713-L736`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L713-L736) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 31 prod, 2 test

Assigns a kind to every name carrying a given marker.

A suite that names its success predicates by convention rather than registering them
has a long tail of per-fixture checks, which is recognised by the marker a name
carries instead of being enumerated one by one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `marker` | `str` | *(required)* | Substring a name carries when this rule applies to it. |
| `kind` | `PredicateKind` | *(required)* | Kind assigned to names carrying the marker. |

#### `PredicateNameRule.applies_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L731-L736`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L731-L736) (6 LOC)

```python
def applies_to(self, name: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — Dotted name to test.

**Returns:** `bool` — Whether this rule assigns that name its kind.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:770 (PredicateVocabulary.classify)`

### Class `PredicateVocabulary`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L740-L792`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L740-L792) | **Decorators:** `@dataclass` | **Class references:** 12 prod, 4 test

Classifies the names a suite's success conditions are stated under.

A suite states which conditions it applies and what they mean, so a suite supplies
its own vocabulary: the frequent names outright, and the long tail by the naming
convention the suite follows. Recognising the tail by convention is what keeps a
name the survey has never seen from being silently dropped.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `exact_kinds` | `dict[str, PredicateKind]` | `field(default_factory=dict)` | Kind of each name the suite states outright, keyed by dotted name. |
| `name_rules` | `tuple[PredicateNameRule, ...]` | `()` | Rules recognising the suite's remaining names by naming convention, consulted in order once no exact name matched. |

#### `PredicateVocabulary.classify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L761-L772`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L761-L772) (12 LOC)

```python
def classify(self, name: str) -> PredicateKind
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — Dotted name to classify.

**Returns:** `PredicateKind` — The kind the name states, or `PredicateKind.UNCLASSIFIED` when neither an exact name nor a naming convention recognises it.

**Implementation Details:**
- Key calls: `rule.applies_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 10)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:268 (ConditionExtractor.relation_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:196 (RLBenchConditionSurvey.condition_of_registered)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:792 (PredicateVocabulary.classify_comparison)`
- Test references: `test/experiments_test/test_task_condition_survey/test_mani_skill_condition_survey.py:114 (test_threshold_written_by_the_task_bounds_a_continuous_quantity)`, `test/experiments_test/test_task_condition_survey/test_mani_skill_condition_survey.py:124 (test_relation_named_without_a_threshold_states_a_finite_domain)`, `test/experiments_test/test_task_condition_survey/test_mani_skill_condition_survey.py:134 (test_position_compared_against_another_quantity_is_continuous)`, `test/experiments_test/test_task_condition_survey/test_mani_skill_condition_survey.py:135 (test_position_compared_against_another_quantity_is_continuous)`, `test/experiments_test/test_task_condition_survey/test_rlbench_condition_survey.py:158 (test_requirement_the_task_passes_a_threshold_to_is_continuous)` (+5 more)

#### `PredicateVocabulary.classify_comparison`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:L774-L792`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py#L774-L792) (19 LOC)

```python
def classify_comparison(self, measure_name: str, compared_values: tuple[object, ...]) -> PredicateKind
```

**Explanation:** What a comparison bounds is settled by the value it is compared against rather than
by what the measure is called: a threshold is a number, whereas a state or a mode is
a string or a truth value. The measure's name decides only when nothing is compared
against a literal.

**Parameters:**
- `measure_name`: `str` — Dotted name of the value being compared.
- `compared_values`: `tuple[object, ...]` — Literal values the value is compared against.

**Returns:** `PredicateKind` — The kind the comparison states.

**Implementation Details:**
- Key calls: `self.classify`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:629 (ConditionExtractor.condition_of_comparison)`
- Test references: `test/experiments_test/test_task_condition_survey/test_task_conditions.py:282 (test_comparison_kind_follows_the_value_compared_against)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:284 (test_comparison_kind_follows_the_value_compared_against)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:285 (test_comparison_kind_follows_the_value_compared_against)`
