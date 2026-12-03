[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.backends`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py) (273 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 5 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Defines the pluggable query execution backend hierarchy separating selective filtering (`SelectiveBackend`) from instance synthesis (`GenerativeBackend`) under the common `QueryBackend` interface. Ships the two native in-process implementations: `EntityQueryLanguageBackend` (delegating to `expression._evaluate_natively_()`) and `EntityQueryLanguageGenerativeBackend` (enumerating `Match` attribute bindings, constructing candidate instances, filtering, and quantifying them), while enabling external backends such as `krrood-probabilistic`'s `ProbabilisticBackend` and `krrood-ormatic`'s SQL translator.

> **Module docstring:** The backends that answer entity queries: by evaluating them in this process or by
generating the instances they describe.

## Contents

- **Classes:** [`QueryBackend`](#class-querybackend) (3 methods), [`SelectiveBackend`](#class-selectivebackend) (2 methods), [`GenerativeBackend`](#class-generativebackend) (2 methods), [`EntityQueryLanguageBackend`](#class-entityquerylanguagebackend) (2 methods), [`EntityQueryLanguageGenerativeBackend`](#class-entityquerylanguagegenerativebackend) (5 methods)

## Classes

### Class `QueryBackend`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L41-L98`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L41-L98) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 26 prod, 2 test

Base class for all query backends.

Query backends are objects that answer queries by different means.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `opening_directive` | `ClassVar[Directive \| None]` | `None` | The opening verb a verbalization uses when this backend evaluates the expression (`None` keeps the query-type default).  A backend declares its own performative so the verbalization layer never inspects concrete backend types. |
| `raise_on_unresolvable_cause` | `bool` | `field(default=False, kw_only=True)` | Whether to raise instead of warning when an expression contains a `cause` intervention this backend cannot resolve causally; otherwise the cause is treated as an ordinary unspecified field.  Read only by `SelectiveBackend` and `EntityQueryLanguageGenerativeBackend`. |

#### `QueryBackend.reads_state`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L68-L73`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L68-L73) (6 LOC)

```python
@classproperty
def reads_state(cls) -> bool
```

**Explanation:** Whether this backend's evaluations read the values of ground terms from the
state they are given.

**Returns:** `bool` — Returns `False`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.backends.EntityQueryLanguageBackend.reads_state`, `krrood.entity_query_language.backends.EntityQueryLanguageGenerativeBackend.reads_state`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:60 (Evaluable.evaluate)`

#### `QueryBackend.evaluate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L76-L82`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L76-L82) (7 LOC)

```python
@abstractmethod
def evaluate(self, *, expression: Evaluable) -> Iterable[T]
```

**Explanation:** Abstract entry point of the pluggable backend hierarchy that generates answers satisfying a given `Evaluable` `expression`. Concrete subclasses (`SelectiveBackend` and `GenerativeBackend` families, as well as cross-package probabilistic or external backends) implement how queries or `Match` patterns are evaluated into an `Iterable[T]` of results.

**Contract (Docstring):** Generate answers that match the expression.

**Parameters:**
- `expression`: `Evaluable` — The expression to generate answers for.

**Returns:** `Iterable[T]` — An iterable of answers.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Overridden by: `krrood.entity_query_language.backends.SelectiveBackend.evaluate`, `krrood.entity_query_language.backends.GenerativeBackend.evaluate`, `krrood.parametrization.probabilistic_backend.ProbabilisticBackend.evaluate`
- Cross-package callers: `cramph/src/cramph/composites.py:1415 (StatementNode.next_candidate)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:63 (Evaluable.evaluate)`
- Test references: `test/krrood_test/test_planning/test_state.py:698 (test_results_read_the_state_wherever_they_are_consumed)`, `test/krrood_test/test_planning/test_state.py:712 (test_state_reaches_only_the_evaluation_it_is_given_to)`, `test/krrood_test/test_planning/test_state.py:779 (test_backend_that_cannot_read_a_state_refuses_one)`

#### `QueryBackend._warn_or_raise_on_unresolved_cause_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L84-L98`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L84-L98) (15 LOC)

```python
def _warn_or_raise_on_unresolved_cause_(self, *, expression: Evaluable) -> None
```

**Explanation:** Warn (or, if `raise_on_unresolvable_cause` is set, raise) when
*expression* is a `krrood.entity_query_language.query.match.Match`
containing a `Cause` this backend has no causal graph to resolve.

**Parameters:**
- `expression`: `Evaluable` — The expression about to be evaluated.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.warning`, `BackendCannotEvaluateCause`, `type`, `isinstance`
- Raises: `BackendCannotEvaluateCause`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:117 (SelectiveBackend.evaluate)`, `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:188 (EntityQueryLanguageGenerativeBackend._evaluate)`

### Class `SelectiveBackend`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L102-L121`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L102-L121) | **Bases:** `QueryBackend`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Selective backends are backends that select elements from existing data.

These can take any query as input.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `opening_directive` | `ClassVar[Directive \| None]` | `Directive.FIND` | Selecting from existing data reads as *"Find …"*. |

#### `SelectiveBackend.evaluate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L114-L118`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L114-L118) (5 LOC)

```python
def evaluate(self, *, expression: Evaluable) -> Iterable[T]
```

**Explanation (Inherited from `krrood.entity_query_language.backends.QueryBackend.evaluate`):** Generate answers that match the expression.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `expression`: `Evaluable` — The expression to generate answers for.

**Returns:** `Iterable[T]` — An iterable of answers.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._evaluate`, `self._warn_or_raise_on_unresolved_cause_`, `isinstance`, `SelectiveBackendCannotResolveEllipsisMatch`
- Raises: `SelectiveBackendCannotResolveEllipsisMatch`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.backends.QueryBackend.evaluate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.backends.QueryBackend.evaluate`

#### `SelectiveBackend._evaluate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L121-L121`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L121-L121) (1 LOC)

```python
@abstractmethod
def _evaluate(self, *, expression: Evaluable) -> Iterable[T]
```

**Explanation:** Abstract internal hook implemented by selective query backends to evaluate an `Evaluable` `expression` against existing domain instances. Called by `SelectiveBackend.evaluate` after validating or preparing backend-specific execution context, producing an `Iterable[T]` of matching entities or bindings.

**Parameters:**
- `expression`: `Evaluable`

**Returns:** `Iterable[T]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.backends.EntityQueryLanguageBackend._evaluate`, `krrood.ormatic.eql_interface.SQLAlchemyBackend._evaluate`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:118 (SelectiveBackend.evaluate)`

### Class `GenerativeBackend`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L125-L146`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L125-L146) | **Bases:** `QueryBackend`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Generative backends are backends that generate new elements.

Generative backends have to take match expressions as input, since they need to construct new objects, and currently
{py:class}`~krrood.entity_query_language.query.match.Match` is the only way to do so.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `opening_directive` | `ClassVar[Directive \| None]` | `Directive.GENERATE` | Generating new elements reads as *"Generate …"*. |

#### `GenerativeBackend.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L138-L143`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L138-L143) (6 LOC)

```python
def evaluate(self, *, expression: Evaluable) -> Iterable[T]
```

**Explanation (Inherited from `krrood.entity_query_language.backends.QueryBackend.evaluate`):** Generate answers that match the expression.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `expression`: `Evaluable` — The expression to generate answers for.

**Returns:** `Iterable[T]` — An iterable of answers.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._evaluate`, `isinstance`, `GenerativeBackendQueryIsNotUnderspecifiedVariable`
- Raises: `GenerativeBackendQueryIsNotUnderspecifiedVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 11)
- Overrides: `krrood.entity_query_language.backends.QueryBackend.evaluate`
- Overridden by: `krrood.parametrization.probabilistic_backend.ProbabilisticBackend.evaluate`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:135 (ProbabilisticBackend.evaluate)`
- Test references: `test/coraplex_test/test_bowl_grasping.py:170 (test_transporting_a_bowl_grasps_it_at_its_rim)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:413 (test_underspecified_language)`, `test/coraplex_test/test_plan/test_plan_transformations.py:785 (handle_opened_by)`, `test/coraplex_test/test_transporting.py:592 (test_a_pick_up_of_a_graspable_tries_each_standing_pose_with_its_closest_grasps)`, `test/coraplex_test/test_transporting.py:621 (test_a_pick_up_of_a_graspable_tries_as_many_closest_grasps_as_asked_for)` (+6 more)

#### `GenerativeBackend._evaluate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L146-L146`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L146-L146) (1 LOC)

```python
@abstractmethod
def _evaluate(self, *, expression: Match[T]) -> Iterable[T]
```

**Explanation:** Abstract internal hook implemented by generative backends to synthesize domain instances matching a `Match[T]` specification rather than filtering pre-existing objects. Invoked by `GenerativeBackend.evaluate` to produce an `Iterable[T]` of newly constructed instances satisfying the match constraints.

**Parameters:**
- `expression`: `Match[T]`

**Returns:** `Iterable[T]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.backends.EntityQueryLanguageGenerativeBackend._evaluate`, `krrood.parametrization.probabilistic_backend.ProbabilisticBackend._evaluate`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:143 (GenerativeBackend.evaluate)`

### Class `EntityQueryLanguageBackend`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L150-L166`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L150-L166) | **Bases:** `SelectiveBackend` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 21 test

A backend that selects elements in this python process.

This is just ordinary EQL: each expression evaluates itself natively (queries and matches both select over their domains).
Constructing new instances is the job of a `GenerativeBackend`.

#### `EntityQueryLanguageBackend.reads_state`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L159-L163`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L159-L163) (5 LOC)

```python
@classproperty
def reads_state(cls) -> bool
```

**Explanation:** Unlike `QueryBackend.reads_state`, holds: evaluation runs in this process.

**Returns:** `bool` — Returns `True`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.backends.QueryBackend.reads_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.backends.QueryBackend.reads_state`

#### `EntityQueryLanguageBackend._evaluate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L165-L166`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L165-L166) (2 LOC)

```python
def _evaluate(self, *, expression: Evaluable) -> Iterable
```

**Explanation:** Default in-process selective backend implementation that simply delegates execution to `expression._evaluate_natively_()` via `yield from`. Serves as the standard native Python evaluation strategy for EQL queries when no external or probabilistic backend is supplied.

**Parameters:**
- `expression`: `Evaluable`

**Returns:** `Iterable`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `expression._evaluate_natively_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.backends.SelectiveBackend._evaluate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.backends.SelectiveBackend._evaluate`

### Class `EntityQueryLanguageGenerativeBackend`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L170-L273`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L170-L273) | **Bases:** `GenerativeBackend` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 39 test

A generative backend that constructs new instances deterministically: it treats a
match's unspecified leaves as variables, enumerates every combination over their
(discrete) domains, constructs an instance per combination via the type's
constructor, and keeps those that satisfy the match: the values its pattern states
and its `where` conditions.

#### `EntityQueryLanguageGenerativeBackend.reads_state`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L180-L185`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L180-L185) (6 LOC)

```python
@classproperty
def reads_state(cls) -> bool
```

**Explanation:** Unlike `QueryBackend.reads_state`, holds: generation selects in this
process.

**Returns:** `bool` — Returns `True`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.backends.QueryBackend.reads_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.backends.QueryBackend.reads_state`

#### `EntityQueryLanguageGenerativeBackend._evaluate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L187-L209`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L187-L209) (23 LOC)

```python
def _evaluate(self, *, expression: Match[T]) -> Iterable[T]
```

**Explanation:** Native in-process generative backend that enumerates attribute assignments for a `Match[T]` expression and constructs candidate domain instances. It first checks for unresolved causal attributes via `_warn_or_raise_on_unresolved_cause_`, validates each attribute match with `_check_attribute_match_is_suitable_for_generation`, and converts each into an enumerable `Selectable` keyed by `assigned_variable._id_`. It then enumerates binding combinations via `_enumerate_bindings`, constructs each instance with `_construct_instance_from_bindings_`, filters them with `_select_satisfying_`, applies the match's quantifier via `_quantify_`, and streams the final results natively.

**Parameters:**
- `expression`: `Match[T]`

**Returns:** `Iterable[T]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `satisfying._quantify_(quantifier_type=expression._quantifier_type_)._evaluate_natively_`, `satisfying._quantify_`, `expression._select_satisfying_`, `expression._construct_instance_from_bindings_`, `self._enumerate_bindings`, `self._check_attribute_match_is_suitable_for_generation`, `self._convert_attribute_match_to_variable`, `self._warn_or_raise_on_unresolved_cause_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.backends.GenerativeBackend._evaluate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.backends.GenerativeBackend._evaluate`

#### `EntityQueryLanguageGenerativeBackend._check_attribute_match_is_suitable_for_generation`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L212-L230`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L212-L230) (19 LOC)

```python
@staticmethod
def _check_attribute_match_is_suitable_for_generation(*, attribute_match: AttributeMatch) -> None
```

**Explanation:** Raise if an assignment in the match cannot be used to generate solutions.

**Parameters:**
- `attribute_match`: `AttributeMatch` — The attribute match to check.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `type`, `issubclass`, `UnderspecifiedStatementInfeasibleForEntityQueryLanguageGeneration`
- Raises: `UnderspecifiedStatementInfeasibleForEntityQueryLanguageGeneration` (If a non-enum leaf is left fully unspecified (`...` or `cause`), which deterministic generation cannot enumerate (use the `krrood.parametrization.probabilistic_backend.ProbabilisticBackend` instead).)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:191 (EntityQueryLanguageGenerativeBackend._evaluate)`

#### `EntityQueryLanguageGenerativeBackend._convert_attribute_match_to_variable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L233-L256`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L233-L256) (24 LOC)

```python
@staticmethod
def _convert_attribute_match_to_variable(*, attribute_match: AttributeMatch) -> Selectable
```

**Explanation:** Convert an attribute match into a variable to enumerate, handling ellipsis (and,
identically, `cause`) assignments for enum fields and concrete values.

**Parameters:**
- `attribute_match`: `AttributeMatch` — The attribute match to convert.

**Returns:** `Selectable` — A variable (or symbolic expression) representing the attribute match.

**Implementation Details:**
- Key calls: `variable`, `type`, `isinstance`, `issubclass`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:195 (EntityQueryLanguageGenerativeBackend._evaluate)`

#### `EntityQueryLanguageGenerativeBackend._enumerate_bindings`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/backends.py:L259-L273`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/backends.py#L259-L273) (15 LOC)

```python
@staticmethod
def _enumerate_bindings(*, enumerated_variables: dict[uuid.UUID, Selectable]) -> Iterator[Bindings]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `enumerated_variables`: `dict[uuid.UUID, Selectable]` — The variable whose values each pattern variable takes, keyed by the identifier of that pattern variable.

**Returns:** `Iterator[Bindings]` — The bindings of the pattern variables, one per combination of the enumerated values.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `set_of(*enumerated_variables.values())._evaluate_natively_`, `set_of`, `enumerated_variables.values`, `enumerated_variables.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:202 (EntityQueryLanguageGenerativeBackend._evaluate)`
