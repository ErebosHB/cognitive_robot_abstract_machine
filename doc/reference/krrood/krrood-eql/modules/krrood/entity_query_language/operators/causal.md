[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.operators.causal`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py) (141 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 4 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements Pearl-style interventional (`do()`) query constructs: `CausalRoleMarker` (`Cause`, `Confounder`) literal markers placed in `Match` attribute slots and `CausesEffect`, a unary logical operator enforcing equality-comparator/conjunction conditions (`CausesEffectRequiresEqualityComparator`) consumed by `krrood-probabilistic` and verbalization.

> **Module docstring:** Constructs for expressing Pearl-style causal (`do()`) queries in the Entity Query
Language.

## Contents

- **Classes:** [`CausalRoleMarker`](#class-causalrolemarker) (1 methods), [`Cause`](#class-cause) (1 methods), [`Confounder`](#class-confounder) (1 methods), [`CausesEffect`](#class-causeseffect) (2 methods)

## Classes

### Class `CausalRoleMarker`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:L29-L49`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py#L29-L49) | **Bases:** `Literal` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 4 prod, 0 test

Marks a keyword argument of a match pattern as a variable whose value the query
searches for rather than one it observes. Always wraps `Ellipsis`.

Each kind is written as one shared instance with no type of its own, so every
attribute it marks gets a fresh copy carrying that attribute's type, and marking
several attributes never makes them interfere.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_value_` | `Any` | `field(default=Ellipsis, init=False)` |  |

#### `CausalRoleMarker._as_assigned_variable_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:L41-L49`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py#L41-L49) (9 LOC)

```python
def _as_assigned_variable_(self, *, attribute_type: type | None) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `attribute_type`: `type | None` — The type of the attribute this marks.

**Returns:** `Self` — This marker if it already has a type, otherwise a fresh copy of it carrying the attribute's type.

**Implementation Details:**
- Key calls: `type(self)`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._as_assigned_variable_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._as_assigned_variable_`, `krrood.entity_query_language.core.base_expressions.MatchAssignedValue._as_assigned_variable_`

### Class `Cause`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:L53-L66`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py#L53-L66) | **Bases:** `CausalRoleMarker` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 9 prod, 3 test

Marks a `krrood.entity_query_language.query.match.Match` keyword argument as
a `do()`-intervention target searched for by the query, rather than an observed
value.

`arm=cause` means: find the value of `arm` whose intervention (Pearl's
`do(arm=value)`) best explains the effect declared via
`krrood.entity_query_language.query.match.Match.causes_effect`. There is no
pinned-value form; pin a value with a plain assignment (`arm=0.3`) instead.

#### `Cause.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:L65-L66`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py#L65-L66) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns the fixed string `'cause'` as the concise textual representation for the `Cause` causal-role marker used inside `Match` attribute annotations and causal query patterns.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__repr__`

### Class `Confounder`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:L77-L90`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py#L77-L90) | **Bases:** `CausalRoleMarker` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 3 prod, 3 test

Marks a `krrood.entity_query_language.query.match.Match` keyword argument
as a variable to adjust for when searching a `Cause` intervention -- Pearl's
backdoor-criterion adjustment set Z in
`P(effect | do(cause=v)) = sum_z P(effect | cause=v, Z=z) * P(Z=z)`.

`season=confounder` means: season is a common cause of the searched
`Cause` and the declared effect, and must be summed back out rather than
left baked into the correlation between them.

#### `Confounder.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:L89-L90`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py#L89-L90) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns the fixed string `'confounder'` as the concise representation for the `Confounder` causal-role marker distinguishing confounding variables in causal EQL specifications.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__repr__`

### Class `CausesEffect`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:L102-L141`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py#L102-L141) | **Bases:** `LogicalOperator`, `UnaryExpression` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 9 prod, 12 test

Tags a condition as the effect side of a causal query.

Evaluates to the same truth value as its wrapped condition under every backend; a
causal backend additionally reads it to find which variables a `Cause` search
optimizes for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cause_attributes` | `list[Attribute]` | `field(default_factory=list, kw_only=True)` | The `cause`-marked attribute(s) this effect condition explains, so its verbalization can name them (*"the arm causes its outcome to be SUCCESS"*) instead of a generic *"what causes"*.  Empty when built directly rather than through `krrood.entity_query_language.query.match.Match.causes_effect`. |

#### `CausesEffect.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:L121-L127`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py#L121-L127) (7 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates and initializes a `CausesEffect` interventional condition by first calling `super().__post_init__()` and then verifying that `self._child_` is a `BinaryExpression` satisfying `_is_equality_literal_comparator_or_conjunction_()`. Raises `CausesEffectRequiresEqualityComparator` if the intervention condition is not a literal equality comparison or conjunction of them.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `isinstance`, `self._child_._is_equality_literal_comparator_or_conjunction_`, `CausesEffectRequiresEqualityComparator`, `super().__post_init__`, `super`
- Raises: `CausesEffectRequiresEqualityComparator`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__, krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__`

#### `CausesEffect._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:L129-L141`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py#L129-L141) (13 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`):** Evaluate the symbolic expression and set the operands bindings in the result
according to the evaluation logic of this expression.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._evaluate_child_as_condition_`, `self._build_operation_result_with_truth_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
