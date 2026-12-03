[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.predicate`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py) (648 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 11 classes, 3 top-level functions, 37 total functions/methods (37 active, 0 test-only, 0 unreferenced)

## Overview

Implements the dual-mode predicate and symbolic function system (648 LOC): `@symbolic_function`, `Verbalizable`, `RenderedFields`/`VerbalizationField`, `SymbolicCallable` (intercepting `__new__` to return `InstantiatedVariable` whenever any argument is symbolic), `Predicate`, `SymbolicFunction`, `Triple` (subject/object relations with automatic CamelCase verbalization), and built-ins `HasType`, `HasTypes`, `Length`, and `Is`.

> **Module docstring:** Predicates and symbolic function utilities for the Entity Query Language.

This module defines predicate classes for boolean checks and a decorator to build
symbolic expressions from regular Python functions when variables are present.

## Contents

- **Top-Level Functions:** [`symbolic_function`](#symbolic_function), [`symbolic_callable_to_function`](#symbolic_callable_to_function), [`_any_argument_is_an_operand`](#_any_argument_is_an_operand)
- **Classes:** [`VerbalizationField`](#class-verbalizationfield) (1 methods), [`RenderedFields`](#class-renderedfields) (3 methods), [`Verbalizable`](#class-verbalizable) (1 methods), [`SymbolicCallable`](#class-symboliccallable) (6 methods), [`Predicate`](#class-predicate) (2 methods), [`SymbolicFunction`](#class-symbolicfunction) (3 methods), [`Triple`](#class-triple) (6 methods), [`HasType`](#class-hastype) (5 methods), [`HasTypes`](#class-hastypes) (1 methods), [`Length`](#class-length) (2 methods), [`Is`](#class-is) (2 methods)

## Top-Level Functions

### `symbolic_function`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L62-L92`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L62-L92) (31 LOC)

```python
def symbolic_function(function: Callable[..., T]) -> Callable[..., Variable[T]] | T
```

**Explanation:** Widely used cross-package decorator (15 cross-package production hits across `semantic_digital_twin` reasoning predicates and queries) that dual-modes a regular Python function into a symbolic EQL constructor. It precomputes `CallSignature.from_callable(callee=function)` once at decoration time and returns a `@wraps(function)` wrapper that either returns a deferred `InstantiatedVariable` when any bound argument is an EQL operand, or invokes `function(*args, **kwargs)` eagerly for plain concrete inputs.

**Contract (Docstring):** Function decorator that constructs a symbolic expression representing the function
call when inside a symbolic_rule context.

When symbolic mode is active, calling the method returns a Call instance which is a
SymbolicExpression bound to representing the method call that is not evaluated until
the evaluate() method is called on the query/rule.

**Parameters:**
- `function`: `Callable[..., T]` — The function to decorate.

**Returns:** `Callable[..., Variable[T]] | T` — The decorated function.

**Implementation Details:**
- Key calls: `CallSignature.from_callable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (15 sites) (cross-pkg: 15, intra-pkg: 2, dynamic: 0, tests: 19)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:118 (compute_euclidean_planar_distance)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:732 (allclose)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:177 (annotation_class_by_label.class_name_lowercased)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:207 (sort_annotations_by_volume.get_volume)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:60 (robot_in_collision)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:100 (robot_holds_body)` (+9 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1183 (type_)`, `krrood/krrood-eql/src/krrood/inheritance_path_length.py:76 (inheritance_distance)`
- Test references: `test/krrood_test/dataset/blocks_world.py:93 (tower_height)`, `test/krrood_test/dataset/blocks_world.py:104 (tallest_tower)`, `test/krrood_test/dataset/blocks_world.py:113 (is_table)`, `test/krrood_test/dataset/instantiated_variable_operations.py:59 (doubled)`, `test/krrood_test/dataset/instantiated_variable_operations.py:68 (repeated)` (+14 more)

#### `symbolic_function.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L80-L90`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L80-L90) (11 LOC)

```python
@wraps(function)
def wrapper(*args, **kwargs) -> Any | None
```

**Explanation:** Runtime wrapper created by `@symbolic_function` that binds incoming `*args`/`**kwargs` by parameter name via `signature.bind_by_name(CallArguments(...))`. If `_any_argument_is_an_operand(all_kwargs)` is `True`, it constructs an `InstantiatedVariable(_factory_=function, _declared_factory_=wrapper, _kwargs_=all_kwargs)` for deferred query evaluation; otherwise it executes `function(*args, **kwargs)` directly.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** `Any | None`

**Implementation Details:**
- Key calls: `function`, `_any_argument_is_an_operand`, `InstantiatedVariable`, `signature.bind_by_name`, `CallArguments`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `symbolic_function` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `symbolic_callable_to_function`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L95-L111`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L95-L111) (17 LOC)

```python
def symbolic_callable_to_function(symbolic_callable: type[SymbolicCallable]) -> Callable[..., Any]
```

**Explanation:** `symbolic_function` decorator.

It returns a symbolic expression when any argument is a variable (so it composes in a query) and
the directly computed value otherwise. Binding an existing function name to
`symbolic_callable_to_function(TheClass)` lets a migration to the class form keep that name's call behaviour
unchanged -- the logic moves into the class's `__call__` and the name just constructs it.

**Parameters:**
- `symbolic_callable`: `type[SymbolicCallable]`

**Returns:** `Callable[..., Any]` — a function that calls *symbolic_callable* -- the class-form counterpart of the

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:931 (<module>)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:959 (<module>)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:987 (<module>)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1015 (<module>)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1043 (<module>)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1071 (<module>)` (+5 more)

#### `symbolic_callable_to_function.<locals>.call`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L107-L109`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L107-L109) (3 LOC)

```python
def call(**kwargs: Any) -> Any
```

**Explanation:** Adapter closure produced by `symbolic_callable_to_function` that instantiates `symbolic_callable(**kwargs)` and, if the returned object is an instance of `symbolic_callable` (a concrete `Predicate`/`SymbolicCallable` object rather than an `InstantiatedVariable`), immediately invokes `result()` to compute its boolean/value result.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `isinstance`, `result`, `symbolic_callable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `symbolic_callable_to_function` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `_any_argument_is_an_operand`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L598-L604`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L598-L604) (7 LOC)

```python
def _any_argument_is_an_operand(arguments: dict[str, Any]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arguments`: `dict[str, Any]` — The arguments of a call, by parameter name.

**Returns:** `bool` — Whether any of *arguments* stands for an expression, such as a variable or a match, so that the call has to be built as an expression instead of computed.

**Implementation Details:**
- Key calls: `any`, `isinstance`, `arguments.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:84 (symbolic_function.wrapper)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:244 (SymbolicCallable.__new__)`

## Classes

### Class `VerbalizationField`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L115-L141`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L115-L141) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 0 test

One predicate field as `_verbalization_fragment_` sees it.

It carries both the field's already-rendered (and source-linked) `fragment`
and the raw `value` bound to it (a `Literal`'s value unwrapped). A
part-of-speech element takes whichever it needs — `Noun` uses the fragment,
`OneOf` uses the value — so the author just passes `fields[name]` and the
right thing happens, never an explicit accessor.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fragment` | `VerbalizationFragment` | *(required)* | The field's rendered, source-linked fragment — what `Noun` uses. |
| `value` | `Any` | *(required)* | The raw Python value bound to the field (a literal's value) — what `OneOf` enumerates. |

#### `VerbalizationField.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L137-L141`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L137-L141) (5 LOC)

```python
def as_fragment(self) -> VerbalizationFragment
```

**Explanation:** the part-of-speech elements — `clause(field)` and `Noun(field)` both work.

**Returns:** `VerbalizationFragment` — the field's rendered fragment, so a `VerbalizationField` is a clause constituent like

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:102 (Noun.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:221 (Copula.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:275 (OneOf.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:359 (ConjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:358 (ConjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:419 (clause)`

### Class `RenderedFields`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L145-L174`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L145-L174) | **Bases:** `Mapping` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 40 prod, 0 test

The arguments passed to `Verbalizable._verbalization_fragment_`.

A mapping of *field name → `VerbalizationField`*. Each `fields["x"]`
carries both the rendered fragment and the raw value, so it can be passed straight
to a part-of-speech element — `Noun` takes the fragment, `OneOf` takes the value
— without the author choosing between them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fragments` | `Mapping[str, VerbalizationFragment]` | *(required)* | The rendered fragment for each field, keyed by field name. |
| `raw` | `Mapping[str, SymbolicExpression]` | *(required)* | The raw child expression for each field, keyed by field name. |

#### `RenderedFields.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L165-L168`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L165-L168) (4 LOC)

```python
def __getitem__(self, field_name: str) -> VerbalizationField
```

**Explanation:** Looks up `field_name` in `self.fragments` and `self.raw`, unwrapping `raw._value_` when the raw argument is a `Literal`, and returns a `VerbalizationField(fragment=..., value=...)` bundle. Enables `_verbalization_fragment_` implementations to access both the rendered phrase fragment and underlying literal value of a predicate field.

**Parameters:**
- `field_name`: `str`

**Returns:** `VerbalizationField`

**Implementation Details:**
- Key calls: `VerbalizationField`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RenderedFields.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L170-L171`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L170-L171) (2 LOC)

```python
def __iter__(self) -> Iterator[str]
```

**Explanation:** Iterates over the field names present in `self.fragments`, implementing the `Mapping` protocol for `RenderedFields`.

**Returns:** `Iterator[str]`

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RenderedFields.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L173-L174`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L173-L174) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of rendered predicate fields in `self.fragments`, completing the `Mapping` protocol on `RenderedFields`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `Verbalizable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L178-L219`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L178-L219) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 8 prod, 0 test

A mixin for classes that want to add custom verbalization, such that when a query
that is using them is verbalized, the final output text is more correct or
intuitivie.

#### `Verbalizable._verbalization_fragment_`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L187-L219`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L187-L219) (33 LOC)

```python
@classmethod
@abstractmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** Abstract classmethod contract implemented by every concrete `Predicate` (including cross-package predicates in `semantic_digital_twin`, `coraplex`, and `experiments`) to describe its affirmative, present-tense English clause using typed part-of-speech fragments (`clause`, `Noun`, `Verb`, `Copula`, `Prepositions`, `Adjective`). Returning structured fragments rather than plain strings allows the verbalization pipeline to inflect verbs, negate clauses via do-support or copula suppletion, and apply coreference reduction automatically.

**Contract (Docstring):** Structured verbalization for this predicate — a required clause (no string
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

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — The predicate's verbalization fragment.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Overridden by: `coraplex.querying.grasp_closeness.GraspsByCloseness._verbalization_fragment_`, `coraplex.querying.predicates.GripperHolds._verbalization_fragment_`, `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedRelation._verbalization_fragment_`, `experiments.random_events_experiments.task_condition_survey.task_conditions.MeasuredValue._verbalization_fragment_`, `experiments.random_events_experiments.task_condition_survey.task_conditions.UnreadCondition._verbalization_fragment_`, `krrood.entity_query_language.factories.NodeId._verbalization_fragment_`, `krrood.entity_query_language.factories.NodeDescendants._verbalization_fragment_`, `krrood.entity_query_language.factories.NodeType._verbalization_fragment_` (+32 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:131 (VerbalizationResultsOfPackage.has_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:120 (InstantiatedPlanner.has_fragment)`

### Class `SymbolicCallable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L223-L311`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L223-L311) | **Bases:** `Symbol`, `Verbalizable`, `HasBoundValue`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 17 prod, 4 test

A user-defined, self-verbalizing symbolic operation.

It is called with arguments, is represented as an `InstantiatedVariable` in a
query when any argument is symbolic, and renders itself through its required
`Verbalizable._verbalization_fragment_`. `Predicate` (a boolean
operation) and `SymbolicFunction` (a value operation) are its two concrete
kinds, so the symbolic-construction machinery lives here once rather than being
duplicated in each.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_cache_instances_` | `ClassVar[bool]` | `False` | Instances are not cached -- they do not persist. |

#### `SymbolicCallable.__new__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L240-L250`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L240-L250) (11 LOC)

```python
def __new__(cls, **kwargs: Any) -> SymbolicCallable | InstantiatedVariable
```

**Explanation:** Intercepts instantiation of `SymbolicCallable` and `Predicate` dataclasses so the same class serves both eager Python evaluation and deferred symbolic query construction. It binds keyword arguments via `CallSignature.from_callable(callee=cls).bind_by_name(...)`: if any argument is an EQL operand (`_any_argument_is_an_operand`), it returns an `InstantiatedVariable(_type_=cls._bound_value_type_, _factory_=cls, _kwargs_=all_kwargs)` instead of constructing the dataclass; otherwise it allocates the concrete instance via `super().__new__(cls)`.

**Inherited Contract (`krrood.symbol_graph.symbol_graph.Symbol.__new__`):** Updates the cache with the given instance of a symbolic type, unless it is built
with `_persist_instance_=False`.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `SymbolicCallable | InstantiatedVariable`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__new__`, `super`, `_any_argument_is_an_operand`, `InstantiatedVariable`, `CallSignature.from_callable(callee=cls).bind_by_name`, `CallSignature.from_callable`, `CallArguments`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 19, tests: 12)
- Overrides: `krrood.symbol_graph.symbol_graph.Symbol.__new__`
- Polymorphic/dynamic production references: `cramph/src/cramph/data_types.py:83 (LifeCycleValue.__new__)`, `cramph/src/cramph/data_types.py:135 (ObservationStateValue.__new__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:245 (SpatialType._copy_with_data)`, `krrood/krrood-core/src/krrood/patterns/interface.py:30 (Interface.__new__)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:82 (Symbol.__new__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:271 (SymbolicExpression._node_for_new_position_)` (+13 more)
- Test references: `test/living_worlds.py:208 (LivingWorlds.create_and_record)`, `test/robokudo_test/test_camera_interface_observation.py:516 (test_live_reader_rejects_tf_source_for_a_different_optical_frame)`, `test/robokudo_test/test_camera_interface_observation.py:547 (test_live_reader_uses_robot_optical_body_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:588 (test_live_reader_creates_isolated_camera_mount_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:628 (test_rgbd_reader_stores_camera_observation)` (+7 more)

#### `SymbolicCallable._bound_value_type_`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L253-L258`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L253-L258) (6 LOC)

```python
@classproperty
def _bound_value_type_(cls) -> type
```

**Explanation:** The type of the value `_bound_value_` contributes to a query result, the
class itself by default.

**Returns:** `type` — Returns `cls`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.predicate.SymbolicFunction._bound_value_type_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:246 (SymbolicCallable.__new__)`

#### `SymbolicCallable._construct_normally_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L261-L280`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L261-L280) (20 LOC)

```python
@classmethod
def _construct_normally_(cls, **kwargs) -> SymbolicCallable
```

**Explanation:** Construct a concrete instance directly, bypassing the symbolic `__new__`
redirect.

Normally, calling `cls(**kwargs)` when any kwarg is a `Selectable` redirects
construction to an `krrood.entity_query_language.core.variable.InstantiatedVariable`
so the call can be represented as a symbolic expression in a query graph.  During evaluation,
however, the bound values themselves may be `Selectable` objects (e.g. in a
meta-query that reasons about EQL nodes).  In that case the redirect is wrong — we want the
real instance so its `__call__` can be evaluated immediately.

`_construct_normally_` is the escape hatch for that situation.  It calls
`object.__new__` directly (skipping `__new__` entirely) and then `__init__`, so the
caller always receives a fully initialised concrete instance regardless of what the kwargs
contain.

**Parameters:**
- `**kwargs`

**Returns:** `SymbolicCallable` — Returns `instance`.

**Implementation Details:**
- Key calls: `instance.__init__`, `object.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:291 (SymbolicCallable._bound_value_)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:351 (SymbolicFunction._bound_value_)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_symbolic_function_verbalization.py:80 (test_symbolic_function_subclass_evaluates_via_call)`

#### `SymbolicCallable._bound_value_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L283-L291`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L283-L291) (9 LOC)

```python
@classmethod
def _bound_value_(cls, **kwargs) -> Any
```

**Explanation:** concrete values -- the constructed instance itself by default (a `Predicate`'s truth is
then read from that instance). A value operation overrides this to its COMPUTED value.

> **Note:** This is the class-form counterpart of calling a `@symbolic_function`: for a function
    the query binds `function(**values)`; for a callable class it binds this.

**Parameters:**
- `**kwargs`

**Returns:** `Any` — the value this operation contributes to a query result when its arguments have

**Implementation Details:**
- Key calls: `cls._construct_normally_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.core.bound_value.HasBoundValue._bound_value_`
- Overridden by: `krrood.entity_query_language.predicate.SymbolicFunction._bound_value_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:409 (BoundValueTerm.live_value)`

#### `SymbolicCallable.__call__`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L294-L297`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L294-L297) (4 LOC)

```python
@abstractmethod
def __call__(self) -> Any
```

**Explanation:** Evaluate the operation for the supplied values.

**Returns:** `Any`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `coraplex.querying.grasp_closeness.GraspsByCloseness.__call__`, `coraplex.querying.predicates.GripperHolds.__call__`, `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedRelation.__call__`, `experiments.random_events_experiments.task_condition_survey.task_conditions.MeasuredValue.__call__`, `experiments.random_events_experiments.task_condition_survey.task_conditions.UnreadCondition.__call__`, `krrood.entity_query_language.factories.NodeId.__call__`, `krrood.entity_query_language.factories.NodeDescendants.__call__`, `krrood.entity_query_language.factories.NodeType.__call__` (+38 more)

#### `SymbolicCallable._example_operand_values_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L300-L311`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L300-L311) (12 LOC)

```python
@classmethod
def _example_operand_values_(cls) -> dict[str, Any]
```

**Explanation:** A literal example value for each field that is never bound to a symbolic operand
in real usage -- only ever a literal (e.g. `HasType.types_`, since
`isinstance` needs a concrete type at evaluation time). Consulted only when
generating or verifying a committed verbalization result, never during ordinary
rendering.

**Returns:** `dict[str, Any]` — The example value to substitute for each such field, keyed by field name. Empty by default.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overridden by: `krrood.entity_query_language.predicate.HasType._example_operand_values_`, `krrood.entity_query_language.predicate.HasTypes._example_operand_values_`, `krrood.entity_query_language.role_predicates.IsSubClassOrRole._example_operand_values_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:143 (VerbalizationResultsOfPackage.placeholder_operands)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1362 (test_a_relation_named_for_its_object_still_reads_as_a_sentence)`

### Class `Predicate`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L315-L331`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L315-L331) | **Bases:** `SymbolicCallable`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 36 prod, 34 test

The super predicate class that represents a filtration operation or asserts a
relation.

#### `Predicate.__call__`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L322-L325`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L322-L325) (4 LOC)

```python
@abstractmethod
def __call__(self) -> bool
```

**Explanation:** Evaluate the predicate for the supplied values.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicCallable.__call__`
- Overridden by: `coraplex.querying.predicates.GripperHolds.__call__`, `experiments.random_events_experiments.task_condition_survey.task_conditions.StatedRelation.__call__`, `experiments.random_events_experiments.task_condition_survey.task_conditions.UnreadCondition.__call__`, `krrood.entity_query_language.factories.IsSubclass.__call__`, `krrood.entity_query_language.factories.IsClass.__call__`, `krrood.entity_query_language.predicate.HasType.__call__`, `krrood.entity_query_language.predicate.Is.__call__`, `krrood.entity_query_language.role_predicates.IsSameSemanticEntity.__call__` (+24 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:331 (Predicate.__bool__)`

#### `Predicate.__bool__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L327-L331`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L327-L331) (5 LOC)

```python
def __bool__(self)
```

**Explanation:** Bool casting a predicate evaluates it.

**Returns:** Returns `bool(self.__call__())`.

**Implementation Details:**
- Key calls: `bool`, `self.__call__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `SymbolicFunction`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L335-L370`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L335-L370) | **Bases:** `SymbolicCallable`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 19 prod, 15 test

A user-defined operation that computes a value, with its own verbalization.

Like `Predicate` it is a self-verbalizing symbolic callable, but its `__call__`
returns a value (not a truth value), so its `Verbalizable._verbalization_fragment_` names
that value as a noun phrase rather than a clause. When the class name itself reads as the value
(`Length` → *"the length of a list"*), the fragment is a one-liner over
`…vocabulary.parts_of_speech.FunctionVerbalizationTemplates.possessive` read off `cls.__name__`.

#### `SymbolicFunction._bound_value_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L347-L351`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L347-L351) (5 LOC)

```python
@classmethod
def _bound_value_(cls, **kwargs) -> Any
```

**Explanation:** what it computes (exactly as a `@symbolic_function` is called), not the instance.

**Parameters:**
- `**kwargs`

**Returns:** `Any` — the COMPUTED value -- a value operation is constructed AND called, so a query binds

**Implementation Details:**
- Key calls: `cls._construct_normally_(**kwargs)`, `cls._construct_normally_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.predicate.SymbolicCallable._bound_value_`, `krrood.entity_query_language.core.bound_value.HasBoundValue._bound_value_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:409 (BoundValueTerm.live_value)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_symbolic_function_verbalization.py:135 (test_symbolic_callables_implement_the_bound_value_contract)`

#### `SymbolicFunction._bound_value_type_`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L354-L364`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L354-L364) (11 LOC)

```python
@classproperty
def _bound_value_type_(cls) -> type
```

**Explanation:** The return type of `__call__`.

**Returns:** `type` — Returns `return_type`.

**Implementation Details:**
- Key calls: `ResultTypeCannotBeDetermined`, `InstantiatedVariable._type_built_by_`
- Raises: `ResultTypeCannotBeDetermined` (If `__call__`'s return annotation names no type.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicCallable._bound_value_type_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicCallable._bound_value_type_`

#### `SymbolicFunction.__call__`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L367-L370`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L367-L370) (4 LOC)

```python
@abstractmethod
def __call__(self) -> Any
```

**Explanation:** Compute the value for the supplied arguments.

**Returns:** `Any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicCallable.__call__`
- Overridden by: `coraplex.querying.grasp_closeness.GraspsByCloseness.__call__`, `experiments.random_events_experiments.task_condition_survey.task_conditions.MeasuredValue.__call__`, `krrood.entity_query_language.factories.NodeId.__call__`, `krrood.entity_query_language.factories.NodeDescendants.__call__`, `krrood.entity_query_language.factories.NodeType.__call__`, `krrood.entity_query_language.factories.NodeChildren.__call__`, `krrood.entity_query_language.factories.AttributeOwnerClass.__call__`, `krrood.entity_query_language.factories.NodeParents.__call__` (+4 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:361 (SymbolicFunction._bound_value_type_)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:363 (SymbolicFunction._bound_value_type_)`

### Class `Triple`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L385-L472`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L385-L472) | **Bases:** `Predicate`, `Generic[SubjectType, ObjectType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 9 prod, 3 test

A Triple is a type predicate that represents a relation between two entities.

To know if your predicate is a Triple or not ask yourself can I say
"subject" "predicate_name" "object" and it makes sense? if so then
yes. Check the verbalization function below as a reference.

A Triple binds the types it relates as its parameters, e.g. `Triple[Body, Body]`.

#### `Triple.subject`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L398-L401`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L398-L401) (4 LOC)

```python
@property
@abstractmethod
def subject(self) -> SubjectType
```

**Explanation:** The subject of the predicate.

**Returns:** `SubjectType`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `krrood.entity_query_language.predicate.HasType.subject`, `semantic_digital_twin.reasoning.predicates.InContactWith.subject`, `semantic_digital_twin.reasoning.predicates.SupportedBy.subject`, `semantic_digital_twin.reasoning.predicates.InsideRegion.subject`, `semantic_digital_twin.reasoning.robot_predicates.VisibleTo.subject`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:433 (Triple.subject_field_name)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2267 (test_query_planner_collects_subject_restriction_without_placing)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2278 (test_query_planner_collects_subject_restriction_without_placing)`

#### `Triple.object`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L405-L408`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L405-L408) (4 LOC)

```python
@property
@abstractmethod
def object(self) -> ObjectType
```

**Explanation:** The object of the predicate.

**Returns:** `ObjectType`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.predicate.HasType.object`, `semantic_digital_twin.reasoning.predicates.InContactWith.object`, `semantic_digital_twin.reasoning.predicates.SupportedBy.object`, `semantic_digital_twin.reasoning.predicates.InsideRegion.object`, `semantic_digital_twin.reasoning.robot_predicates.VisibleTo.object`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:442 (Triple.object_field_name)`

#### `Triple.from_subject_object`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L411-L425`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L411-L425) (15 LOC)

```python
@classmethod
def from_subject_object(cls, *, subject: SubjectType, object_: ObjectType) -> Self
```

**Explanation:** Order-independent classmethod constructor for binary `Triple` predicates that maps `subject` and `object_` onto the subclass's declared `cls.subject_field_name()` and `cls.object_field_name()` keyword arguments and calls `cls(...)`. Produces either a concrete `Triple` or a symbolic `InstantiatedVariable` depending on whether either argument is symbolic.

**Contract (Docstring):** Build this relation between a subject and an object, whatever order its fields
are declared in.

**Parameters:**
- `subject`: `SubjectType` — What the relation relates to the object.
- `object_`: `ObjectType` — What the relation relates the subject to.

**Returns:** `Self` — The relation, symbolic when either of them is.

**Implementation Details:**
- Key calls: `cls`, `cls.subject_field_name`, `cls.object_field_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `segmind/src/segmind/detectors/base.py:315 (AbstractDetector.get_relation)`
- Test references: `test/krrood_test/test_eql/test_core/test_triple.py:31 (test_a_triple_takes_its_subject_and_object_whatever_order_its_fields_are_declared_in)`, `test/krrood_test/test_eql/test_core/test_triple.py:42 (test_a_triple_built_from_its_subject_and_object_answers_whether_it_holds)`, `test/krrood_test/test_eql/test_core/test_triple.py:50 (test_a_triple_built_from_a_symbolic_subject_is_symbolic)`

#### `Triple.subject_field_name`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L428-L434`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L428-L434) (7 LOC)

```python
@classmethod
def subject_field_name(cls) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The name of the field `subject` reads.

**Implementation Details:**
- Key calls: `get_accessed_attribute_name_in_return_statement_of_property`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:422 (Triple.from_subject_object)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:468 (Triple._verbalization_fragment_)`
- Test references: `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:48 (<module>)`

#### `Triple.object_field_name`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L437-L443`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L437-L443) (7 LOC)

```python
@classmethod
def object_field_name(cls) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The name of the field `object` reads.

**Implementation Details:**
- Key calls: `get_accessed_attribute_name_in_return_statement_of_property`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:423 (Triple.from_subject_object)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:471 (Triple._verbalization_fragment_)`
- Test references: `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:49 (<module>)`

#### `Triple._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L446-L472`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L446-L472) (27 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: Mapping[str, VerbalizationFragment]) -> VerbalizationFragment
```

**Explanation:** Default structured verbalization for any `Triple` predicate derived directly from its CamelCase class name (e.g., `ConnectsTo` -> `'connects to'`). It lazily imports verbalization fragments to avoid a core-to-verbalization import cycle, splits `camel_case_to_words(cls.__name__)`, emits the leading word as a `VerbForm` (enabling automatic do-support negation) followed by trailing particle `WordFragment`s between the subject and object `Noun` fragments.

**Contract (Docstring):** Verbalization of a Triple is a subject - verb-phrase - object, where the verb phrase is read
off the class name (`ConnectsTo` → *"connects to"*). The leading word is a `VerbForm`,
so a wrapping `Not` negates with do-support (*"does not connect to"*).

**Parameters:**
- `fields`: `Mapping[str, VerbalizationFragment]` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `cls.subject_field_name`, `VerbForm`, `cls.object_field_name`, `WordFragment`, `camel_case_to_words(cls.__name__).split`, `camel_case_to_words`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`
- Overridden by: `krrood.entity_query_language.predicate.HasType._verbalization_fragment_`, `semantic_digital_twin.reasoning.predicates.InContactWith._verbalization_fragment_`, `semantic_digital_twin.reasoning.predicates.SupportedBy._verbalization_fragment_`, `semantic_digital_twin.reasoning.predicates.InsideRegion._verbalization_fragment_`, `semantic_digital_twin.reasoning.robot_predicates.VisibleTo._verbalization_fragment_`

### Class `HasType`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L476-L536`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L476-L536) | **Bases:** `Triple[Any, Type]` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 12 prod, 41 test

Represents a predicate to check if a given variable is an instance of a specified
type.

This class is used to evaluate whether the domain value belongs to a given type by
leveraging Python's built-in `isinstance` functionality. It provides methods to
retrieve the domain and range values and perform direct checks.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Any` | *(required)* | The variable whose type is being checked. |
| `types_` | `type` | *(required)* | The type or tuple of types against which the `variable` is validated. |

#### `HasType.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L496-L497`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L496-L497) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `isinstance(self.variable, self.types_)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `HasType.subject`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L500-L501`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L500-L501) (2 LOC)

```python
@property
def subject(self)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Triple.subject`):** The subject of the predicate.

Read-only property returning `self.variable`.

**Returns:** Returns `self.variable`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Triple.subject) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.entity_query_language.predicate.Triple.subject`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2267 (test_query_planner_collects_subject_restriction_without_placing)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2278 (test_query_planner_collects_subject_restriction_without_placing)`

#### `HasType.object`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L504-L505`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L504-L505) (2 LOC)

```python
@property
def object(self) -> Any
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Triple.object`):** The object of the predicate.

Read-only property returning `self.types_`.

**Returns:** `Any` — Returns `self.types_`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Triple.object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple.object`

#### `HasType._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L508-L532`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L508-L532) (25 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: Mapping[str, VerbalizationFragment]) -> VerbalizationFragment
```

**Explanation:** Structured English verbalization for the built-in `HasType(variable=..., types_=...)` predicate rendering `'<variable> is of type A, B, or C'`. Lazily imports `Prepositions.OF`, `clause`, `Copula`, `Noun`, and `DisjunctivePhrase` so multiple admissible types in `types_` are joined disjunctively ('or') matching Python `isinstance` semantics.

**Inherited Contract (`krrood.entity_query_language.predicate.Triple._verbalization_fragment_`):** Verbalization of a Triple is a subject - verb-phrase - object, where the verb phrase is read
off the class name (`ConnectsTo` → *"connects to"*). The leading word is a `VerbForm`,
so a wrapping `Not` negates with do-support (*"does not connect to"*).

**Parameters:**
- `fields`: `Mapping[str, VerbalizationFragment]`

**Returns:** `VerbalizationFragment`

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `Noun.bare`, `DisjunctivePhrase`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.predicate.Triple._verbalization_fragment_`, `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`
- Test references: `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:46 (<module>)`

#### `HasType._example_operand_values_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L535-L536`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L535-L536) (2 LOC)

```python
@classmethod
def _example_operand_values_(cls) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicCallable._example_operand_values_`):** A literal example value for each field that is never bound to a symbolic operand
in real usage -- only ever a literal (e.g. `HasType.types_`, since
`isinstance` needs a concrete type at evaluation time). Consulted only when
generating or verifying a committed verbalization result, never during ordinary
rendering.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `dict[str, Any]` — The example value to substitute for each such field, keyed by field name. Empty by default.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.predicate.SymbolicCallable._example_operand_values_`
- Overridden by: `krrood.entity_query_language.predicate.HasTypes._example_operand_values_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:143 (VerbalizationResultsOfPackage.placeholder_operands)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1362 (test_a_relation_named_for_its_object_still_reads_as_a_sentence)`

### Class `HasTypes`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L540-L558`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L540-L558) | **Bases:** `HasType` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 9 test

Represents a specialized data structure holding multiple types.

This class is a data container designed to store and manage a tuple of types. It
inherits from the `HasType` class and extends its functionality to handle multiple
types efficiently. The primary goal of this class is to allow structured
representation and access to a collection of type information with equality
comparison explicitly disabled.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `types_` | `tuple[type, ...]` | *(required)* | A tuple containing Type objects that are associated with this instance. |

#### `HasTypes._example_operand_values_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L557-L558`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L557-L558) (2 LOC)

```python
@classmethod
def _example_operand_values_(cls) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicCallable._example_operand_values_`):** A literal example value for each field that is never bound to a symbolic operand
in real usage -- only ever a literal (e.g. `HasType.types_`, since
`isinstance` needs a concrete type at evaluation time). Consulted only when
generating or verifying a committed verbalization result, never during ordinary
rendering.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `dict[str, Any]` — The example value to substitute for each such field, keyed by field name. Empty by default.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.predicate.HasType._example_operand_values_`, `krrood.entity_query_language.predicate.SymbolicCallable._example_operand_values_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:143 (VerbalizationResultsOfPackage.placeholder_operands)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1362 (test_a_relation_named_for_its_object_still_reads_as_a_sentence)`

### Class `Length`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L562-L588`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L562-L588) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 5 test

The number of items in an iterable, as a value operation.

Reads as the name-based noun phrase *"the length of <iterable>"*.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `iterable` | `Sized` | *(required)* | The iterable whose length is computed. |

#### `Length.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L574-L575`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L574-L575) (2 LOC)

```python
def __call__(self) -> int
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `int` — Returns `len(self.iterable)`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `Length._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L578-L588`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L578-L588) (11 LOC)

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

**Returns:** `VerbalizationFragment` — The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`, `fields.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `Is`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L608-L648`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L608-L648) | **Bases:** `Predicate` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 4 test

Predicate asserting that two operands refer to the same object in memory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `first_entity` | `Any` | *(required)* | The first entity. |
| `second_entity` | `Any` | *(required)* | The second entity. |

#### `Is.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L623-L624`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L623-L624) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.first_entity is self.second_entity`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `Is._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:L627-L648`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/predicate.py#L627-L648) (22 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** operands hold when they are the same object in memory.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — the clause *"<first_entity> is the same object as <second_entity>"* — the two

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `Noun.the`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`
