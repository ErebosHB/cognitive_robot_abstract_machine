[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.query.match`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py) (1077 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 1 top-level functions, 61 total functions/methods (54 active, 2 test-only, 5 unreferenced)

## Overview

Implements EQL's structural pattern-matching DSL (`AbstractMatchExpression`, `Match`, `AttributeMatch`, `construct_graph_and_get_root`, 1,077 LOC) powering `a(Cls)(attr=val)` / `an(Cls)` / `the(Cls)` syntax. Supports nested patterns, list/tuple sub-matches, `...` (`Ellipsis`) predicted attributes, `.from_(domain=...)` scoping, `.causes_effect(...)` causal markers, callable matched types, and dual lowering for both selective queries and generative instance construction.

> **Module docstring:** Pattern-matching helpers for the Entity Query Language.

This module provides high-level match abstractions that build symbolic expressions for
variables and attributes from concise, readable matching syntax.

The match classes keep their own noun state in underscore-wrapped names (`_type_`,
`_variable_`, ...), following the convention of
`krrood.entity_query_language.core.mapped_variable.CanBehaveLikeAVariable`: the
public attribute namespace of a `Match` belongs to the matched class, whose
fields are reachable directly as symbolic attributes.

## Contents

- **Top-Level Functions:** [`construct_graph_and_get_root`](#construct_graph_and_get_root)
- **Classes:** [`AbstractMatchExpression`](#class-abstractmatchexpression) (11 methods), [`Match`](#class-match) (35 methods), [`AttributeMatch`](#class-attributematch) (14 methods)

## Top-Level Functions

### `construct_graph_and_get_root`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L1062-L1077`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L1062-L1077) (16 LOC)

```python
def construct_graph_and_get_root(node_data: AbstractMatchExpression, graph: rx.PyDAG | None=None) -> RWXNode
```

**Explanation:** Construct a graph representation of the match expression and return the root node.

**Parameters:**
- `node_data`: `AbstractMatchExpression` — The root node of the match expression.
- `graph`: `rx.PyDAG | None` = `None` — The graph to construct the subgraph in.

**Returns:** `RWXNode` — The root node of the constructed subgraph.

**Implementation Details:**
- Recursive implementation.
- Key calls: `construct_graph_and_get_root`, `RWXNode`, `rx.PyDAG`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `AbstractMatchExpression`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L84-L223`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L84-L223) | **Bases:** `MatchAssignedValue`, `Generic[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 3 test

Abstract base class for constructing and handling a match expression.

This class is intended to provide a framework for defining and managing match
expressions, which are used to structural pattern matching in the form of nested
match expressions with keyword arguments.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_declared_type_` | `type[T] \| None` | `field(default=None, kw_only=True)` | The matched type as explicitly given (or inferred from the factory); `None` until known. |
| `_variable_` | `Variable[T] \| None` | `field(default=None, kw_only=True)` | The created variable from the type and keyword arguments. |
| `_conditions_` | `list[ConditionType]` | `field(init=False, default_factory=list)` | The conditions that define the match. |
| `_parent_` | `AbstractMatchExpression \| None` | `field(init=False, default=None)` | The parent match if this is a nested match. |
| `_resolved_` | `bool` | `field(init=False, default=False)` | Whether the match is resolved or not. |
| `_id_` | `uuid.UUID` | `field(init=False, default_factory=uuid.uuid4)` | The unique identifier of the match expression. |
| `_children_` | `list[AttributeMatch]` | `field(init=False, default_factory=list)` | The child matches of this match expression. |

#### `AbstractMatchExpression._symbolic_expression_`

- **Kind:** `abstract_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L131-L136`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L131-L136) (6 LOC)

```python
@property
@abstractmethod
def _symbolic_expression_(self) -> CanBehaveLikeAVariable[T] | T
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `CanBehaveLikeAVariable[T] | T` — The expression this match expression stands for, on which every symbolic operation written on it is built.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.match.Match._symbolic_expression_`, `krrood.entity_query_language.query.match.AttributeMatch._symbolic_expression_`

#### `AbstractMatchExpression._as_assigned_variable_`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L138-L145`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L138-L145) (8 LOC)

```python
def _as_assigned_variable_(self, *, attribute_type: type | None) -> Variable[T] | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `attribute_type`: `type | None` — The type of the attribute this match is assigned to.

**Returns:** `Variable[T] | None` — The variable this match creates, which the attribute's value is bound to.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.MatchAssignedValue._as_assigned_variable_`

#### `AbstractMatchExpression.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L147-L155`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L147-L155) (9 LOC)

```python
def resolve(self, **kwargs: Any) -> Self
```

**Explanation:** Resolve the match by creating the variable and conditions expressions.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `Self`

**Implementation Details:**
- Mutates state: `self._resolved_`
- Key calls: `self._resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:218 (AbstractMatchExpression._matches_with_variables_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:372 (Match._quantifier_operands_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:393 (Match._symbolic_expression_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:457 (Match._create_attribute_match_and_resolve)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:587 (Match._construct_instance_from_bindings_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:913 (AttributeMatch._symbolic_expression_)` (+1 more)

#### `AbstractMatchExpression._resolve`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L158-L165`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L158-L165) (8 LOC)

```python
@abstractmethod
def _resolve(self, **kwargs: Any) -> None
```

**Explanation:** This method serves as an abstract definition to be implemented by subclasses,
aimed at handling specific resolution logic for the derived class.

Subclasses take the arguments of `resolve` as keywords.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.match.Match._resolve`, `krrood.entity_query_language.query.match.AttributeMatch._resolve`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:153 (AbstractMatchExpression.resolve)`

#### `AbstractMatchExpression._name_`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L169-L169`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L169-L169) (1 LOC)

```python
@property
@abstractmethod
def _name_(self) -> str
```

**Explanation:** Abstract property requiring every `Match` / `AttributeMatch` node in the pattern-matching hierarchy to expose a display name for diagnostics, AST rendering, and verbalization.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Overridden by: `krrood.entity_query_language.query.match.Match._name_`, `krrood.entity_query_language.query.match.AttributeMatch._name_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:992 (AttributeMatch._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:1073 (construct_graph_and_get_root)`

#### `AbstractMatchExpression._type_`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L172-L181`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L172-L181) (10 LOC)

```python
@property
def _type_(self) -> type[T] | None
```

**Explanation:** Resolves the effective Python type of a match expression by returning `self._declared_type_` when explicitly provided, otherwise falling back to `self._variable_._type_` if an underlying symbolic `_variable_` has been bound, or `None`. Heavily used across packages and EQL internals for type-safe attribute lookup and match compilation.

**Contract (Docstring):** If the declared type is available return it, else if the variable is available
return its type, else return None.

**Returns:** `type[T] | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 7, dynamic: 101, tests: 51)
- Overridden by: `krrood.entity_query_language.query.match.AttributeMatch._type_`
- Cross-package callers: `cramph/src/cramph/composites.py:1480 (StatementNode.grounded_nodes)`, `cramph/src/cramph/composites.py:1494 (StatementNode.__repr__)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:353 (Match._matched_instances_are_callable_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:513 (Match._create_or_update_variable_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:517 (Match._create_or_update_variable_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:691 (Match._is_kept_out_of_construction_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:719 (Match._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:1045 (AttributeMatch._type_)` (+1 more)
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:802 (is_grounding)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1334 (step_types_of)`, `test/coraplex_test/test_transporting.py:76 (_underspecified_steps)`, `test/coraplex_test/test_transporting.py:248 (test_a_pick_and_place_grounds_the_steps_it_is_given)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:75 (test_kind_decides_which_relation_a_name_is_stated_under)` (+46 more)

#### `AbstractMatchExpression._root_`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L184-L191`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L184-L191) (8 LOC)

```python
@property
def _root_(self) -> Match
```

**Explanation:** Read-only property returning `parent`.

**Returns:** `Match` — The root match expression.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractMatchExpression.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L193-L194`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L193-L194) (2 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `AbstractMatchExpression` objects by hash equality (`hash(self) == hash(other)`), reflecting identity-by-UUID semantics rather than building a symbolic `Comparator`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractMatchExpression.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L196-L197`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L196-L197) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes the hash of an `AbstractMatchExpression` from `hash(self._id_)`, allowing match nodes to be stored as dictionary keys and set members.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractMatchExpression._descendants_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L200-L208`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L200-L208) (9 LOC)

```python
@property
def _descendants_(self) -> Iterator[AbstractMatchExpression]
```

**Explanation:** Computes and returns the `_descendants_` value via `queue.popleft, queue.extend, deque`.

**Returns:** `Iterator[AbstractMatchExpression]` — All descendants of this expression in breadth first order

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `queue.popleft`, `queue.extend`, `deque`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:219 (AbstractMatchExpression._matches_with_variables_)`

#### `AbstractMatchExpression._matches_with_variables_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L211-L223`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L211-L223) (13 LOC)

```python
@property
def _matches_with_variables_(self) -> Iterator[AttributeMatch]
```

**Explanation:** Computes and returns the `_matches_with_variables_` value via `isinstance, self.resolve`.

**Returns:** `Iterator[AttributeMatch]` — All attribute matches where the assigned variable is a variable, or where the pattern assigns an expression derived from one, such as its attribute or its flattened values. These matches are typically the leaves of a match expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `isinstance`, `self.resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 11)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:190 (EntityQueryLanguageGenerativeBackend._evaluate)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:566 (Match._find_assigned_variable_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:628 (Match._conditions_on_stated_values_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:650 (Match._has_ellipsis_attributes_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:677 (Match._has_cause_attributes_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:834 (Match.causes_effect)` (+4 more)
- Test references: `test/krrood_test/test_eql/test_backends.py:93 (test_nested_action)`, `test/krrood_test/test_eql/test_backends.py:600 (test_probabilistic_backend_leaves_the_pattern_unchanged)`, `test/krrood_test/test_eql/test_backends.py:597 (test_probabilistic_backend_leaves_the_pattern_unchanged)`, `test/krrood_test/test_eql/test_causal/test_cause.py:28 (_arm_attribute_match)`, `test/krrood_test/test_eql/test_causal/test_cause.py:61 (test_two_cause_marked_attributes_resolve_to_distinct_objects)` (+6 more)

### Class `Match`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L227-L866`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L227-L866) | **Bases:** `Evaluable`, `HasQueryModifiers[T]`, `HasSymbolicOperations[T]`, `AbstractMatchExpression[T]`, `HasFactoryAndKwargs[T]`, `HasExpression` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 50 prod, 50 test

Construct a query that looks for the pattern provided by the type and the keyword arguments.
Example usage where we look for an object of type Drawer with body of type Body that has the name"drawer_1":
    >>> @dataclass
    >>> class Body:
    >>>     name: str
    >>> @dataclass
    >>> class Drawer:
    >>>     body: Body
    >>> drawer = a(Drawer)(body=a(Body)(name="drawer_1")).from_(domain=world.views)

A match reads like an instance of the matched class - `drawer.body` is the `body`
of the query the match stands for - and like a query, whose modifiers return the
match.

> **Warning:**
    Match can take a factory as a mean to construct `T`. If the keyword argument names of the match are not
    available in the class itself, the variables reffered to in the `where` conditions will not align with the
    variables from the factory. It is strongly recommended to have the names of the factory available in the class,
    either as field or as property.
    Dataclass-generated `__init__` never have this problem unless `InitVar` is used.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_expression` | `Query` | `field(init=False, default=None)` | Cache for the expression (the actual EQL query) as soon as it has been calculated.  This is needed to apply where conditions directly to the match instance. |
| `_where_conditions_` | `list[ConditionType]` | `field(init=False, default_factory=list)` | A list of all conditions that have been applied to this instance using the `where` method. |
| `_has_been_called` | `bool` | `field(init=False, default=False)` | Flag indicating whether the match instance has been called with keyword arguments. |
| `_quantifier_type_` | `type[ResultQuantifier]` | `field(init=False, default=An)` | The result quantifier applied when this match is materialized into a runnable query.  Defaults to `An` (zero or more results); set to `The` when built via `the(...)`. |
| `_domain_` | `DomainType \| None` | `field(default=None, init=False)` | The instances the match ranges over.  `None` constructs from scratch (an underspecified, generative request); a domain makes it a search over those existing instances. |

#### `Match.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L292-L303`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L292-L303) (12 LOC)

```python
def __post_init__(self)
```

**Explanation:** Take the matched type from `_factory_` when none was declared.

**Implementation Details:**
- Mutates state: `self._declared_type_`
- Key calls: `MatchTypeCannotBeDetermined`, `self._type_built_by_`
- Raises: `MatchTypeCannotBeDetermined` (If `_factory_` names no type it builds.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Match.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L305-L345`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L305-L345) (41 LOC)

```python
def __call__(self, *args: Any, **kwargs: Any) -> T | Self
```

**Explanation:** Dual-purpose call operator on `Match`: the first invocation captures the structural attribute pattern as keyword arguments (`self._kwargs_ = kwargs`, eagerly creating `self._variable_` so subsequent `.where(...)` clauses can reference it), while any subsequent call delegates to `HasSymbolicOperations.__call__` when matched instances are callable (e.g., `an(Adder)(offset=1)(2)`). Raises `PositionalArgumentsInMatchPattern` if positional args appear in the pattern call, or `CalledMatchAfterResolution` / `CalledMatchMultipleTimes` if called again on a non-callable matched type.

**Contract (Docstring):** Set the pattern the match looks for, the first time; call the matched instance
symbolically, every time after that.

The first parentheses after `a(Drawer)` state the pattern, so a matched class
that is itself callable is called through a second pair - `an(Adder)(offset=1)(2)`,
or `an(Adder)()(2)` where the pattern is empty. The pattern parentheses take
keyword arguments only, since a pattern names fields.

A matched class whose instances are not callable has nothing a second call could
mean, so it still raises: writing the pattern twice is
`krrood.entity_query_language.exceptions.CalledMatchMultipleTimes`, and
writing it after the match was lowered is
`krrood.entity_query_language.exceptions.CalledMatchAfterResolution`.

Setting the pattern eagerly creates the match's subject variable so it can be
referenced in `where` conditions immediately (lowering the pattern into
conditions stays lazy, tracked by `_resolved_`). If this match is later nested
under a parent, the parent overwrites the subject with its own attribute during
resolution.

**Parameters:**
- `*args`: `Any` — The positional arguments of a symbolic call; never part of a pattern.
- `**kwargs`: `Any` — The pattern's keyword arguments, or a symbolic call's.

**Returns:** `T | Self` — This match when the pattern was set, otherwise the symbolic call.

**Implementation Details:**
- Mutates state: `self._has_been_called`, `self._kwargs_`
- Key calls: `self._create_or_update_variable_`, `PositionalArgumentsInMatchPattern`, `CalledMatchAfterResolution`, `CalledMatchMultipleTimes`, `HasSymbolicOperations.__call__`
- Raises: `CalledMatchAfterResolution(match=self) if self._resolved_ else CalledMatchMultipleTimes(match=self)`; `PositionalArgumentsInMatchPattern`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.HasSymbolicOperations.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.HasSymbolicOperations.__call__`

#### `Match._matched_instances_are_callable_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L348-L353`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L348-L353) (6 LOC)

```python
@property
def _matched_instances_are_callable_(self) -> bool
```

**Explanation:** Read-only property returning `'__call__' in dir(self._type_)`.

**Returns:** `bool` — Whether instances of the matched class can be called, which is what a call beyond the pattern's own means.

**Implementation Details:**
- Key calls: `dir`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:332 (Match.__call__)`

#### `Match._is_own_name_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L355-L362`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L355-L362) (8 LOC)

```python
def _is_own_name_(self, *, name: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — A name that this match does not define.

**Returns:** `bool` — Whether the name belongs to the match machinery, which keeps its own state behind underscore-prefixed names, leaving every other name to the matched class.

**Implementation Details:**
- Key calls: `name.startswith`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.HasSymbolicOperations._is_own_name_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.HasSymbolicOperations._is_own_name_`

#### `Match._quantifier_operands_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L364-L375`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L364-L375) (12 LOC)

```python
def _quantifier_operands_(self, *, condition: ConditionType) -> tuple[Variable[T], ConditionType]
```

**Explanation:** Overrides `Operand._quantifier_operands_`: a quantifier over a match
ranges over the variable it describes, and states the pattern and the
`where` conditions of each value together with *condition*.

**Parameters:**
- `condition`: `ConditionType` — The condition a quantifier over this states.

**Returns:** `tuple[Variable[T], ConditionType]` — The variable the quantifier ranges over and the condition it states of each value, which are this operand's expression and *condition*.

**Implementation Details:**
- Key calls: `chained_logic`, `self.resolve`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.Operand._quantifier_operands_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.Operand._quantifier_operands_`

#### `Match._symbolic_expression_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L378-L399`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L378-L399) (22 LOC)

```python
@property
def _symbolic_expression_(self) -> Entity[T]
```

**Explanation:** Operations are built *on* that query rather than read *off* it, so nothing in its
own namespace - its modifiers, `build`, `evaluate` - can stand in for a
matched class's field of the same name.

**Returns:** `Entity[T]` — The query this match stands for - its pattern lowered to a selection of the variable it describes - which every symbolic operation on the match is built on, so `a(Drawer).body` is that query's `body` and carries the pattern.

**Implementation Details:**
- Mutates state: `self._expression`
- Key calls: `entity_._quantify_`, `entity_.where`, `MatchedEntity`, `self.resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 22)
- Overrides: `krrood.entity_query_language.core.mapped_variable.HasSymbolicOperations._symbolic_expression_`, `krrood.entity_query_language.core.base_expressions.Operand._symbolic_expression_`, `krrood.entity_query_language.query.match.AbstractMatchExpression._symbolic_expression_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:402 (Match._get_expression_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:533 (Match._evaluate_natively_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:739 (Match.where)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:749 (Match.having)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:767 (Match.ordered_by)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:780 (Match.distinct)` (+2 more)
- Test references: `test/krrood_test/test_eql/test_match.py:182 (test_attribute_access_is_an_attribute_of_the_query_the_match_stands_for)`, `test/krrood_test/test_eql/test_match.py:207 (test_name_attribute_of_matched_class_is_symbolic)`, `test/krrood_test/test_eql/test_match.py:639 (test_names_that_became_match_internals_are_symbolic_attributes)`, `test/krrood_test/test_eql/test_match.py:640 (test_names_that_became_match_internals_are_symbolic_attributes)`, `test/krrood_test/test_eql/test_match.py:641 (test_names_that_became_match_internals_are_symbolic_attributes)` (+17 more)

#### `Match._get_expression_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L401-L402`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L401-L402) (2 LOC)

```python
def _get_expression_(self) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Returns:** `SymbolicExpression` — The `SymbolicExpression` this object represents or wraps.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 0, tests: 2)
- Overrides: `krrood.entity_query_language.core.base_expressions.HasExpression._get_expression_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:809 (Match._limit_)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:99 (MatchAssembler.realize)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:332 (UnderspecifiedParameters.__post_init__)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:214 (ProbabilisticBackend.sample_bindings)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:296 (ProbabilisticBackend._resolve_model_to_sample)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:317 (ProbabilisticBackend._resolve_cause_and_effect_variables)` (+6 more)
- Test references: `test/krrood_test/test_underspecified_knowledge/test_probable_variable.py:58 (test_new_underspecified_with_factory)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:289 (test_constrain_to_free_space_adds_a_where_condition)`

#### `Match._resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L404-L432`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L404-L432) (29 LOC)

```python
def _resolve(self, *, variable: Selectable | None=None, parent: Match | None=None)
```

**Explanation:** Lowers a `Match` pattern into symbolic variables and equality/nested-match filter conditions in place. It first synchronizes `_parent_` and `_variable_` via `self._update_fields_(variable=variable, parent=parent)`, then iterates over `self._kwargs_`: list/tuple values containing nested `AbstractMatchExpression` items are expanded by `_resolve_list_like_value`, while all other attribute constraints are delegated to `_create_attribute_match_and_resolve`.

**Contract (Docstring):** Resolve the match by creating the variable and conditions expressions in-place.

**Parameters:**
- `variable`: `Selectable | None` = `None` — An optional pre-existing variable to use for the match; if not provided, a new variable will be created.
- `parent`: `Match | None` = `None` — The parent match if this is a nested match.

**Implementation Details:**
- Key calls: `self._kwargs_.items`, `isinstance`, `any`, `self._resolve_list_like_value`, `self._create_attribute_match_and_resolve`, `self._update_fields_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.match.AbstractMatchExpression._resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.match.AbstractMatchExpression._resolve`

#### `Match._create_attribute_match_and_resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L434-L460`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L434-L460) (27 LOC)

```python
def _create_attribute_match_and_resolve(self, *, parent: Match, attribute_name: str, assigned_value: Any, index_access: Any | None=None) -> AttributeMatch
```

**Explanation:** Instantiates an `AttributeMatch` linking `parent`, `attribute_name`, `assigned_value`, and optional `index_access`, immediately calls `attr_match.resolve()` to lower it recursively, appends it to `self._children_`, and extends `self._conditions_` with the generated symbolic conditions.

**Contract (Docstring):** Create an attribute match and resolve it recursively.

**Parameters:**
- `parent`: `Match` — The parent match instance.
- `attribute_name`: `str` — The name of the attribute to create.
- `assigned_value`: `Any` — The value assigned to the attribute.
- `index_access`: `Any | None` = `None` — The index access to the attribute.

**Returns:** `AttributeMatch` — The created instance after every child has been resolved.

**Implementation Details:**
- Key calls: `self._conditions_.extend`, `self._children_.append`, `attr_match.resolve`, `AttributeMatch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:428 (Match._resolve)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:473 (Match._resolve_list_like_value)`

#### `Match._resolve_list_like_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L462-L478`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L462-L478) (17 LOC)

```python
def _resolve_list_like_value(self, *, key: str, value: list | tuple, parent: Match)
```

**Explanation:** Resolves list-like values by iterating over their elements and creating
attribute matches for the parent match variable.

**Parameters:**
- `key`: `str` — The attribute name being processed.
- `value`: `list | tuple` — The list or tuple containing elements to be resolved.
- `parent`: `Match` — The parent match variable associated with the provided key.

**Implementation Details:**
- Key calls: `enumerate`, `self._create_attribute_match_and_resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:424 (Match._resolve)`

#### `Match._update_fields_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L480-L498`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L480-L498) (19 LOC)

```python
def _update_fields_(self, *, variable: Selectable | None=None, parent: AbstractMatchExpression | None=None)
```

**Explanation:** Update the match variable, and parent.

**Parameters:**
- `variable`: `Selectable | None` = `None` — The variable to use for the match. If None, a new variable will be created.
- `parent`: `AbstractMatchExpression | None` = `None` — The parent match if this is a nested match.

**Implementation Details:**
- Mutates state: `self._parent_`, `self._variable_`
- Key calls: `self._create_or_update_variable_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:418 (Match._resolve)`

#### `Match._create_or_update_variable_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L500-L518`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L500-L518) (19 LOC)

```python
def _create_or_update_variable_(self)
```

**Explanation:** Create the subject variable from this match's current type and domain.

If a subject variable already exists (`from_` re-scoping the domain after
`__call__` eagerly created one), its domain is updated in place instead of
replacing the variable outright: conditions built earlier against `self._variable_`
(for example from an already-recorded `where`) reference that same object, so
replacing it would silently orphan them from the re-scoped domain.

**Implementation Details:**
- Mutates state: `self._variable_`
- Key calls: `self._variable_._update_domain_`, `_resolve_domain`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:344 (Match.__call__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:496 (Match._update_fields_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:865 (Match.from_)`

#### `Match._evaluate_natively_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L520-L533`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L520-L533) (14 LOC)

```python
def _evaluate_natively_(self) -> Iterator
```

**Explanation:** Select the elements of the match's domain (its variable's domain, or the
`SymbolGraph` for `Symbol` types without one) that satisfy the structural
pattern and `where` conditions, in this process.

> **Note:**
    Constructing *new* instances from an underspecified match is the job of a
    `krrood.entity_query_language.backends.GenerativeBackend`, not of
    the default selective evaluation.

**Returns:** `Iterator` — An iterator over the matching elements.

**Implementation Details:**
- Key calls: `self._symbolic_expression_._evaluate_natively_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.evaluable.Evaluable._evaluate_natively_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.evaluable.Evaluable._evaluate_natively_`

#### `Match._select_satisfying_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L535-L555`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L535-L555) (21 LOC)

```python
def _select_satisfying_(self, *, instances: Iterable[T]) -> Entity[T]
```

**Explanation:** Select, from instances constructed for this match, those that satisfy it.

Construction passes the factory every value it takes, but a stated value of an
attribute the factory does not take, such as a property, and a `where`
condition hold only if the constructed values happen to imply them.

**Parameters:**
- `instances`: `Iterable[T]` — Instances constructed from this match's pattern.

**Returns:** `Entity[T]` — The query selecting the instances that have every value the pattern states for an attribute its factory does not take, and satisfy every `where` condition.

**Implementation Details:**
- Key calls: `selection.where`, `entity`, `self._variable_._update_domain_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:206 (EntityQueryLanguageGenerativeBackend._evaluate)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:193 (ProbabilisticBackend._evaluate)`

#### `Match._find_assigned_variable_`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L557-L571`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L557-L571) (15 LOC)

```python
def _find_assigned_variable_(self, *, access_path_name: str) -> Variable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `access_path_name`: `str` — The name of an attribute's access path, e.g. `"Rectangle.width"`, which is also the name of the model variable the attribute corresponds to.

**Returns:** `Variable` — The variable this match's pattern assigns to that attribute.

**Implementation Details:**
- Key calls: `NoAttributeWithAccessPathName`
- Raises: `NoAttributeWithAccessPathName` (If the pattern assigns a variable to no attribute with that access path name.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (13 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 13)
- Test references: `test/krrood_test/test_eql/test_backends.py:622 (test_probabilistic_backend_samples_bindings_with_their_log_likelihood)`, `test/krrood_test/test_eql/test_backends.py:623 (test_probabilistic_backend_samples_bindings_with_their_log_likelihood)`, `test/krrood_test/test_eql/test_backends.py:638 (test_probabilistic_backend_computes_the_log_likelihood_of_given_bindings)`, `test/krrood_test/test_eql/test_backends.py:639 (test_probabilistic_backend_computes_the_log_likelihood_of_given_bindings)`, `test/krrood_test/test_eql/test_backends.py:649 (test_bindings_the_model_cannot_produce_have_no_likelihood)` (+8 more)

#### `Match._construct_instance_from_bindings_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L573-L595`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L573-L595) (23 LOC)

```python
def _construct_instance_from_bindings_(self, *, bindings: Bindings) -> T
```

**Explanation:** Construct an instance of the matched type from the values the bindings give the
variables of this match's pattern, leaving the pattern itself unchanged.

An attribute whose assigned variable the bindings do not bind takes the value
the pattern states for it.

**Parameters:**
- `bindings`: `Bindings` — The values of the pattern's variables, keyed by the identifier of the variable assigned to each attribute.

**Returns:** `T` — The constructed instance.

**Implementation Details:**
- Key calls: `self._factory_`, `self._construct_argument_from_bindings_`, `self.resolve`
- Raises: `UnboundPatternVariable` (If the bindings do not bind a variable that states no value of its own.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:201 (EntityQueryLanguageGenerativeBackend._evaluate)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:190 (ProbabilisticBackend._evaluate)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_probable_variable.py:77 (test_match_constructs_an_instance_from_bindings_of_its_nested_pattern)`, `test/krrood_test/test_underspecified_knowledge/test_probable_variable.py:98 (test_match_constructs_list_elements_from_bindings)`, `test/krrood_test/test_underspecified_knowledge/test_probable_variable.py:110 (test_constructing_from_bindings_leaves_the_pattern_unchanged)`, `test/krrood_test/test_underspecified_knowledge/test_probable_variable.py:118 (test_constructing_from_bindings_rejects_an_unbound_pattern_variable)`, `test/krrood_test/test_underspecified_knowledge/test_probable_variable.py:128 (test_match_finds_the_variable_its_pattern_assigns_to_an_attribute)`

#### `Match._construct_argument_from_bindings_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L597-L617`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L597-L617) (21 LOC)

```python
def _construct_argument_from_bindings_(self, *, keyword: str, bindings: Bindings) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `keyword`: `str` — A keyword argument of the pattern that is passed to the factory.
- `bindings`: `Bindings` — The values of the pattern's variables, keyed by the identifier of the variable assigned to each attribute.

**Returns:** `Any` — The value the keyword's attribute takes under the bindings; a list-like value whose elements are matched one by one is rebuilt from its elements.

**Implementation Details:**
- Key calls: `type(self._kwargs_[keyword])`, `type`, `attribute_match.construct_value_from_bindings`, `attribute_matches[0].construct_value_from_bindings`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:590 (Match._construct_instance_from_bindings_)`

#### `Match._conditions_on_stated_values_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L620-L638`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L620-L638) (19 LOC)

```python
@property
def _conditions_on_stated_values_(self) -> Iterator[ConditionType]
```

**Explanation:** Computes and returns the `_conditions_on_stated_values_` value via `isinstance, self._is_or_contains_ellipsis, attribute_match._stating_match_._is_factory_parameter_`.

**Returns:** `Iterator[ConditionType]` — The conditions requiring an attribute to have the plain value the pattern states for it, anywhere in the pattern, where the factory building the attribute's owner does not take it. A value the factory takes is its to keep under any name, and an attribute left open with `...` or given a symbolic value states no single value.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `isinstance`, `self._is_or_contains_ellipsis`, `attribute_match._stating_match_._is_factory_parameter_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:552 (Match._select_satisfying_)`

#### `Match._has_ellipsis_attributes_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L641-L651`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L641-L651) (11 LOC)

```python
@property
def _has_ellipsis_attributes_(self) -> bool
```

**Explanation:** Read-only property returning `any((self._is_or_contains_ellipsis(value=attribute_match.assigned_value) for attribute_match in self._matches_with_variables_))`.

**Returns:** `bool` — Whether any attribute anywhere in this match's pattern (including nested matches, and `...` elements inside an otherwise-concrete list/tuple attribute) is left fully unspecified via `...`, requiring construction rather than search to resolve.

**Implementation Details:**
- Key calls: `any`, `self._is_or_contains_ellipsis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:115 (SelectiveBackend.evaluate)`
- Test references: `test/krrood_test/test_eql/test_match.py:382 (test_has_ellipsis_attributes_true_for_direct_ellipsis)`, `test/krrood_test/test_eql/test_match.py:387 (test_has_ellipsis_attributes_false_without_ellipsis)`, `test/krrood_test/test_eql/test_match.py:395 (test_has_ellipsis_attributes_true_for_nested_ellipsis)`, `test/krrood_test/test_eql/test_match.py:408 (test_has_ellipsis_attributes_true_for_ellipsis_element_in_plain_list)`, `test/krrood_test/test_eql/test_match.py:416 (test_has_ellipsis_attributes_true_for_ellipsis_mixed_with_nested_match_in_list)` (+1 more)

#### `Match._is_or_contains_ellipsis`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L654-L666`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L654-L666) (13 LOC)

```python
@staticmethod
def _is_or_contains_ellipsis(*, value: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — An attribute match's assigned value.

**Returns:** `bool` — Whether `value` is `...` itself, or a list/tuple/set containing `...` as one of its elements (such a collection with no nested `Match` element is resolved as a single literal attribute match, so its elements are never visited individually). Deliberately not any `Iterable`: a generator would be exhausted by this check, and a plain iterable is not a container kind the rest of this class resolves or is tested against.

**Implementation Details:**
- Key calls: `isinstance`, `type`, `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:630 (Match._conditions_on_stated_values_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:649 (Match._has_ellipsis_attributes_)`

#### `Match._has_cause_attributes_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L669-L678`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L669-L678) (10 LOC)

```python
@property
def _has_cause_attributes_(self) -> bool
```

**Explanation:** Read-only property returning `any((isinstance(attribute_match.assigned_value, Cause) for attribute_match in self._matches_with_variables_))`.

**Returns:** `bool` — Whether any attribute anywhere in this match's pattern (including nested matches) is marked with `krrood.entity_query_language.factories.cause` -- a `do()`-intervention target only a causal backend can resolve.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:92 (QueryBackend._warn_or_raise_on_unresolved_cause_)`
- Test references: `test/krrood_test/test_eql/test_causal/test_cause.py:46 (test_match_marks_a_cause_attribute_as_present)`, `test/krrood_test/test_eql/test_causal/test_cause.py:51 (test_match_without_cause_reports_no_cause_attributes)`

#### `Match._is_kept_out_of_construction_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L680-L694`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L680-L694) (15 LOC)

```python
def _is_kept_out_of_construction_(self, *, keyword: str, value_type: type) -> bool
```

**Explanation:** A keyword the factory does not take still belongs to the pattern when it names
an attribute of the matched class, such as a property or a method, since the
constructed instance provides it.

A keyword marked with a causal role names an aggregation statistic of the
matched class, which grounding computes.

**Parameters:**
- `keyword`: `str` — A keyword argument.
- `value_type`: `type` — The type of the value given for that keyword.

**Returns:** `bool` — Whether that keyword names no parameter of `_factory_` and means something other than a constructor argument, so it is left out of construction rather than refused.

**Implementation Details:**
- Key calls: `self._is_pattern_keyword_kept_out_of_construction_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.factory_and_kwargs.HasFactoryAndKwargs._is_kept_out_of_construction_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.factory_and_kwargs.HasFactoryAndKwargs._is_kept_out_of_construction_`

#### `Match._is_pattern_keyword_kept_out_of_construction_`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L698-L715`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L698-L715) (18 LOC)

```python
@staticmethod
@lru_cache(maxsize=None)
def _is_pattern_keyword_kept_out_of_construction_(*, factory: Callable[..., Any], matched_type: type, keyword: str, value_type: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `factory`: `Callable[..., Any]` — The factory constructing the matched instance.
- `matched_type`: `type` — The matched class.
- `keyword`: `str` — A keyword of the pattern.
- `value_type`: `type` — The type of the value the pattern gives for that keyword.

**Returns:** `bool` — Whether that keyword is left out of construction, decided once per factory, matched class, keyword and value type.

**Implementation Details:**
- Key calls: `dir`, `issubclass`, `CallSignature.from_callable(callee=factory).accepts_keyword`, `CallSignature.from_callable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:689 (Match._is_kept_out_of_construction_)`

#### `Match._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L718-L720`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L718-L720) (3 LOC)

```python
@property
def _name_(self) -> str
```

**Explanation:** Property formatting the match node's display label as `Match(<TypeName>)` using `self._type_.__name__` (or `?` when the type is unresolved).

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 8, tests: 10)
- Overrides: `krrood.entity_query_language.query.match.AbstractMatchExpression._name_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:723 (Match.__repr__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:726 (Match.__str__)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:319 (test_fit_stratifies_the_class_circuit_by_the_given_variable)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:359 (test_verify_support_determinism_survives_a_stratified_partitions_own_further_splits)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:405 (test_fit_stratifies_the_class_circuit_by_every_given_variable)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:404 (test_fit_stratifies_the_class_circuit_by_every_given_variable)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:431 (test_fit_stratifies_an_exchangeable_parts_template_by_the_given_variable)` (+5 more)

#### `Match.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L722-L723`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L722-L723) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns `self._name_` (`Match(<TypeName>)`) as the developer representation of a `Match` builder.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Match.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L725-L726`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L725-L726) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Returns `self._name_` (`Match(<TypeName>)`) as the string representation of a `Match` builder.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Match.where`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L728-L740`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L728-L740) (13 LOC)

```python
def where(self, *conditions: ConditionType) -> Self
```

**Explanation:** Constrain the matched instance by conditions, on top of the pattern.

The conditions are also kept on the match itself, since a generative backend
reads them from the pattern rather than from the lowered query.

**Parameters:**
- `*conditions`: `ConditionType` — The conditions the matched instance must satisfy.

**Returns:** `Self` — This match.

**Implementation Details:**
- Key calls: `self._symbolic_expression_.where`, `self._where_conditions_.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 148, tests: 90)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.where`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:837 (Match.causes_effect)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:111 (ParameterSpace.statement)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:85 (DependentBits.rows)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:303 (test_one_cluster_without_independence_factorizes_fully)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:357 (test_training_with_weight_decay_keeps_zero_probability_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:103 (test_log_probabilities_of_states)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:119 (test_restricted_and_normalized)` (+85 more)

#### `Match.having`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L742-L750`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L742-L750) (9 LOC)

```python
def having(self, *conditions: ConditionType) -> Self
```

**Explanation:** Constrain the grouped results of the lowered query.

**Parameters:**
- `*conditions`: `ConditionType` — The conditions a group must satisfy.

**Returns:** `Self` — This match.

**Implementation Details:**
- Key calls: `self._symbolic_expression_.having`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 36)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.having`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:627 (Query._compile_)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:934 (EQLTranslator._apply_clauses)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:215 (test_having_with_max)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:453 (test_average_with_condition)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:475 (test_multiple_aggregations_per_group_on_different_variables)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:494 (test_multiple_aggregations_per_group_on_same_variable)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:519 (test_having_node_hierarchy)` (+31 more)

#### `Match.ordered_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L752-L770`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L752-L770) (19 LOC)

```python
def ordered_by(self, *, variable: Selectable[T] | Any, descending: bool=False, key: Callable | None=None) -> Self
```

**Explanation:** Fluent query modifier on `Match` that delegates result sorting by `variable`, `descending`, and optional `key` extractor to the match's lowered `self._symbolic_expression_.ordered_by(...)` and returns `self` for chaining.

**Contract (Docstring):** Order the matched instances by the given expression.

**Parameters:**
- `variable`: `Selectable[T] | Any` — The expression to order by.
- `descending`: `bool` = `False` — Whether to order the results in descending order.
- `key`: `Callable | None` = `None` — A function to extract the key from the expression's value.

**Returns:** `Self` — This match.

**Implementation Details:**
- Key calls: `self._symbolic_expression_.ordered_by`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (10 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 11, tests: 15)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.ordered_by`
- Polymorphic/dynamic production references: `experiments/src/experiments/querying.py:286 (_q_what_did_you_do)`, `experiments/src/experiments/querying.py:302 (_q_walk_through_in_order)`, `experiments/src/experiments/querying.py:329 (_q_duration_per_step)`, `experiments/src/experiments/querying.py:397 (_q_longest_step)`, `experiments/src/experiments/querying.py:411 (_q_status_breakdown)`, `experiments/src/experiments/sage_10k/demos.py:300 (Sage10kTVStudioDemo.book_to_pick)` (+5 more)
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:603 (test_order_by_aggregation)`, `test/krrood_test/test_eql/test_core/test_queries.py:1070 (test_distinct_with_order_by)`, `test/krrood_test/test_eql/test_match.py:511 (test_ordered_by_a_forwarded_attribute_orders_the_results)`, `test/krrood_test/test_eql/test_match.py:529 (test_every_query_modifier_returns_the_match)`, `test/krrood_test/test_eql/test_typing/quantifier_overloads_fixture.py:78 (<module>)` (+10 more)

#### `Match.distinct`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L772-L781`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L772-L781) (10 LOC)

```python
def distinct(self, *on: Selectable | Any) -> Self
```

**Explanation:** Fluent query modifier on `Match` that delegates deduplication over `*on` (defaulting to the matched entity itself) to `self._symbolic_expression_.distinct(*on)` and returns `self`.

**Contract (Docstring):** Keep only matched instances that differ in the given expressions.

**Parameters:**
- `*on`: `Selectable | Any` — The expressions the results must differ in; the matched instance by default.

**Returns:** `Self` — This match.

**Implementation Details:**
- Key calls: `self._symbolic_expression_.distinct`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 2)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.distinct`
- Polymorphic/dynamic production references: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:945 (Sage10kPreprocessingRun._discover_shelves_and_rooms)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:852 (distinct)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:636 (Query._compile_)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:956 (EQLTranslator._apply_clauses)`
- Test references: `test/krrood_test/test_eql/test_match.py:535 (test_every_query_modifier_returns_the_match)`, `test/krrood_test/test_ormatic/test_eql.py:488 (test_translate_distinct)`

#### `Match.grouped_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L783-L791`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L783-L791) (9 LOC)

```python
def grouped_by(self, *variables_to_group_by: Selectable | Any) -> Self
```

**Explanation:** Fluent query modifier on `Match` that forwards `*variables_to_group_by` to `self._symbolic_expression_.grouped_by(*variables_to_group_by)` and returns `self`.

**Contract (Docstring):** Group the matched instances by the given expressions.

**Parameters:**
- `*variables_to_group_by`: `Selectable | Any` — The expressions to group the results by.

**Returns:** `Self` — This match.

**Implementation Details:**
- Key calls: `self._symbolic_expression_.grouped_by`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 10)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.grouped_by`
- Polymorphic/dynamic production references: `experiments/src/experiments/querying.py:411 (_q_status_breakdown)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:625 (Query._compile_)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:92 (test_grouping_already_grouped_by_object_attribute)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:103 (test_distinct_sum)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:328 (test_count_variable_in_grouped_by_variables_selectnig_only_the_count)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:385 (test_max_count_grouped_by_without_explicit_entity)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:662 (test_max_count_all)` (+5 more)

#### `Match.limit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L793-L801`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L793-L801) (9 LOC)

```python
def limit(self, *, n: int) -> Self
```

**Explanation:** Fluent query modifier on `Match` that caps the number of yielded instances to `n` by forwarding `limit(n=n)` to `self._symbolic_expression_` and returning `self`.

**Contract (Docstring):** Return at most `n` matched instances.

**Parameters:**
- `n`: `int` — The maximum number of results to return.

**Returns:** `Self` — This match.

**Implementation Details:**
- Key calls: `self._symbolic_expression_.limit`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 6, tests: 30)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.limit`
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:159 (draw_grasps)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:129 (ParameterSpace.drawn_parameters)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:724 (test_a_step_keeps_its_own_limit_over_the_contexts)`, `test/cramph_test/test_statechart/test_statement_node.py:186 (test_the_limit_of_a_statement_outranks_the_default_limit)`, `test/krrood_test/test_eql/test_core/test_queries.py:982 (test_limit)`, `test/krrood_test/test_eql/test_core/test_queries.py:983 (test_limit)`, `test/krrood_test/test_eql/test_core/test_queries.py:984 (test_limit)` (+25 more)

#### `Match._limit_`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L804-L809`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L804-L809) (6 LOC)

```python
@property
def _limit_(self) -> int | None
```

**Explanation:** Read-only property exposing the configured result cap (`int | None`) by inspecting `self._get_expression_()._limit_` on the lowered query expression.

**Returns:** `int | None` — The most matched instances this match returns, or `None` if it was given no `limit`.

**Implementation Details:**
- Key calls: `self._get_expression_`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 11, tests: 3)
- Cross-package callers: `cramph/src/cramph/composites.py:1414 (StatementNode.next_candidate)`
- Test references: `test/cramph_test/test_statechart/test_statement_node.py:193 (test_the_limit_of_a_statement_outranks_the_default_limit)`, `test/krrood_test/test_eql/test_match.py:497 (test_a_match_reports_the_limit_it_was_given)`, `test/krrood_test/test_eql/test_match.py:501 (test_a_match_reports_the_limit_it_was_given)`

#### `Match.causes_effect`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L811-L839`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L811-L839) (29 LOC)

```python
def causes_effect(self, *conditions: ConditionType) -> Match[T]
```

**Explanation:** Causal-query convenience modifier that marks `*conditions` as the effect clause of a causal `Match` pattern (e.g., `a(Pick)(arm=cause).causes_effect(...)`). Lazily imports `and_` to avoid circular imports with `factories.py`, collects every `AttributeMatch.attribute` whose `assigned_value` is a `Cause` marker, wraps `and_(*conditions)` in a `CausesEffect` node carrying `cause_attributes`, and attaches it via `self.where(...)` so `ProbabilisticBackend` can optimize interventional queries while native backends treat it as an ordinary filter.

**Contract (Docstring):** Mark condition(s) as the effect side of a causal query, e.g.
`a(Pick)(arm=cause).causes_effect(pick.action.status == SUCCESS)`.

Sugar for `self.where(CausesEffect(and_(*conditions), cause_attributes=...))`:
semantically identical to an ordinary `.where()` under every backend except
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend`, which reads
the wrapped condition to find which variable(s) a
`krrood.entity_query_language.factories.cause` search should optimize for.
The `cause`-marked attribute(s) are also attached to the built
`krrood.entity_query_language.operators.causal.CausesEffect` node, so its
verbalization can name them.

**Parameters:**
- `*conditions`: `ConditionType` — One literal comparator, or several combined with AND.

**Returns:** `Match[T]` — This match, for chaining.

**Implementation Details:**
- Key calls: `self.where`, `CausesEffect`, `and_`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 37)
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:358 (BranchingAtomCountCausalQuery._build_query)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:272 (CountCausesMutagenicity.build)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:318 (IndicatorCausesMutagenicity.build)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:374 (IndicatorCausesElement.build)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:427 (CountCausesTerminalAtom.build)`
- Test references: `test/krrood_test/test_eql/test_causal/test_causal_circuit_registry.py:62 (test_registry_resolves_the_circuit_registered_for_the_queried_class)`, `test/krrood_test/test_eql/test_causal/test_causal_circuit_registry.py:76 (test_registry_distinguishes_between_multiple_registered_classes)`, `test/krrood_test/test_eql/test_causal/test_causal_queries_over_layered_circuits.py:88 (cause_query)`, `test/krrood_test/test_eql/test_causal/test_causes_effect.py:71 (test_causes_effect_selects_the_same_instances_as_a_plain_where)`, `test/krrood_test/test_eql/test_causal/test_causes_effect.py:95 (test_match_causes_effect_is_sugar_for_where_with_causes_effect)` (+32 more)

#### `Match.from_`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L841-L866`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L841-L866) (26 LOC)

```python
def from_(self, *, domain: DomainType) -> Self
```

**Explanation:** Restricts a `Match` to range over a specific `domain` (a concrete collection or another symbolic expression) instead of all `SymbolGraph` instances of its type, without committing the match to selective vs. generative execution. Updates `self._domain_` and calls `self._create_or_update_variable_()` to re-scope the existing subject variable in place so any `.where(...)` clauses attached earlier continue referencing the updated variable.

**Contract (Docstring):** Range the match over `domain` instead of over all instances of its type.

A domain does not commit the match to selection: the chosen backend decides what to do
with it (a selective backend finds the matching existing instances, a generative backend
constructs or completes them), so this stays a `Match`. Use `expression` to
get the lowered selection query when you need symbolic attribute access (`.parent` /
`.child`) on a name the match's own methods shadow, `the(...)` or `set_of(...)`.

> **Note:**
    `__call__` eagerly creates a subject variable before the domain is known (and with
    no domain that is a SymbolGraph-wide variable for Symbol types). `_create_or_update_variable_`
    re-scopes that same variable's domain in place (see its docstring) rather than
    replacing it, so a `where` recorded before this call keeps referencing the correct,
    now domain-scoped, variable.

An expression as `domain` ranges the match, for each binding of the expression,
over the instances of its type among the elements of the value it evaluates to.

**Parameters:**
- `domain`: `DomainType` — The instances the match ranges over.

**Returns:** `Self` — This match, for chaining.

**Implementation Details:**
- Mutates state: `self._domain_`
- Key calls: `self._create_or_update_variable_`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (114 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 114)
- Test references: `test/krrood_test/test_eql/test_backends.py:365 (test_selective_backend_accepts_match_without_ellipsis_attribute)`, `test/krrood_test/test_eql/test_causal/test_backend_guards.py:29 (test_selective_backend_warns_and_finds_nothing_by_default)`, `test/krrood_test/test_eql/test_causal/test_backend_guards.py:41 (test_selective_backend_raises_when_configured_to_raise)`, `test/krrood_test/test_eql/test_causal/test_backend_guards.py:49 (test_selective_backend_still_rejects_a_plain_ellipsis_attribute)`, `test/krrood_test/test_eql/test_causal/test_causes_effect.py:67 (test_causes_effect_selects_the_same_instances_as_a_plain_where)` (+109 more)

### Class `AttributeMatch`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L870-L1059`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L870-L1059) | **Bases:** `AbstractMatchExpression[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 33 prod, 2 test

A class representing an attribute assignment in a Match statement.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_parent_` | `AbstractMatchExpression` | `field(kw_only=True)` | The parent match expression. |
| `attribute_name` | `str` | `field(kw_only=True)` | The name of the attribute to assign the value to. |
| `index_access` | `Any \| None` | `None` | The index  that is accessed.  Is not None if the attribute is an indexable object. |
| `assigned_value` | `Literal \| Match \| None` | `None` | The value to assign to the attribute, which can be a Match instance or a Literal. |
| `_variable_` | `Attribute` | `field(default=None, kw_only=True)` | The symbolic variable representing the attribute. |

#### `AttributeMatch.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L902-L904`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L902-L904) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Post-initialization hook on `AttributeMatch` that aliases `self._children_ = self.assigned_value._children_` whenever `self.assigned_value` is a nested `Match`, exposing the nested match's child constraints directly in the match tree.

**Implementation Details:**
- Mutates state: `self._children_`
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AttributeMatch._symbolic_expression_`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L907-L914`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L907-L914) (8 LOC)

```python
@cached_property
def _symbolic_expression_(self) -> CanBehaveLikeAVariable[T] | T
```

**Explanation:** Cached property returning `self._variable_`.

**Returns:** `CanBehaveLikeAVariable[T] | T` — The symbolic attribute this match stands for, which is the variable it assigns the matched value to.

**Implementation Details:**
- Key calls: `self.resolve`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.match.AbstractMatchExpression._symbolic_expression_`

#### `AttributeMatch._resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L916-L939`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L916-L939) (24 LOC)

```python
def _resolve(self)
```

**Explanation:** Resolve the attribute assignment by creating the conditions and applying the
necessary mappings to the attribute.

A pattern evaluated before it was nested still restricts the attribute.

**Implementation Details:**
- Key calls: `self._conditions_.extend`, `self._conditions_.append`, `HasType`, `self.assigned_value.resolve`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.match.AbstractMatchExpression._resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.match.AbstractMatchExpression._resolve`

#### `AttributeMatch.assigned_variable`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L942-L954`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L942-L954) (13 LOC)

```python
@cached_property
def assigned_variable(self) -> SymbolicExpression
```

**Explanation:** Computes and returns the `assigned_variable` value via `self.assigned_value._as_assigned_variable_, isinstance, Literal`.

**Returns:** `SymbolicExpression` — The symbolic variable representing the assigned value; a plain value stands for nothing symbolic and is wrapped in a literal of the attribute's type.

**Implementation Details:**
- Key calls: `self.assigned_value._as_assigned_variable_`, `isinstance`, `Literal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (18 sites) (cross-pkg: 0, intra-pkg: 18, dynamic: 9, tests: 15)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:227 (EntityQueryLanguageGenerativeBackend._check_attribute_match_is_suitable_for_generation)`, `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:249 (EntityQueryLanguageGenerativeBackend._convert_attribute_match_to_variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:248 (EntityQueryLanguageGenerativeBackend._convert_attribute_match_to_variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:246 (EntityQueryLanguageGenerativeBackend._convert_attribute_match_to_variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:1209 (UnderspecifiedStatementInfeasibleForEntityQueryLanguageGeneration.error_message)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:924 (AttributeMatch._resolve)` (+12 more)
- Test references: `test/krrood_test/test_eql/test_backends.py:96 (test_nested_action)`, `test/krrood_test/test_eql/test_backends.py:95 (test_nested_action)`, `test/krrood_test/test_eql/test_backends.py:596 (test_probabilistic_backend_leaves_the_pattern_unchanged)`, `test/krrood_test/test_eql/test_causal/test_cause.py:36 (test_cause_flows_through_match_as_the_assigned_variable)`, `test/krrood_test/test_eql/test_causal/test_cause.py:41 (test_cause_backfills_its_type_from_the_attribute_it_is_assigned_to)` (+10 more)

#### `AttributeMatch.attribute`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L957-L969`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L957-L969) (13 LOC)

```python
@cached_property
def attribute(self) -> Attribute
```

**Explanation:** Computes and returns the `attribute` value via `getattr`.

**Returns:** `Attribute` — the attribute of the variable.

**Implementation Details:**
- Mutates state: `self._variable_`
- Key calls: `getattr`
- Raises: `NoneWrappedFieldError` (If the attribute does not have a WrappedField.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 18, tests: 7)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:924 (AttributeMatch._resolve)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:928 (AttributeMatch._resolve)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:932 (AttributeMatch._resolve)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:936 (AttributeMatch._resolve)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:577 (UnderspecifiedParameters._resolve_search_variable_name_and_type)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:100 (test_source_ref_cls_only)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:106 (test_source_ref_with_attribute)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:635 (test_variable_fragment_carries_source_ref_for_its_type)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:642 (test_attribute_fragment_carries_source_ref_with_attribute_name)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:649 (test_bool_attribute_chain_carries_source_ref)` (+2 more)

#### `AttributeMatch.is_assigned_to_ellipsis`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L972-L977`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L972-L977) (6 LOC)

```python
@property
def is_assigned_to_ellipsis(self) -> bool
```

**Explanation:** Whether the attribute is assigned `...` itself; a collection holding `...`
as an element does not count.

**Returns:** `bool` — Returns `self.assigned_value is ...`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:79 (RippleDownRulesMatchParser.inference_targets)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:120 (RippleDownRulesMatchParser._concrete_conditions)`
- Test references: `test/krrood_test/test_eql/test_match.py:437 (test_is_assigned_to_ellipsis_only_for_the_attribute_assigned_an_ellipsis)`, `test/krrood_test/test_eql/test_match.py:450 (test_is_assigned_to_ellipsis_false_for_an_ellipsis_element_in_a_plain_list)`

#### `AttributeMatch.is_type_filter_needed`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L980-L988`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L980-L988) (9 LOC)

```python
@cached_property
def is_type_filter_needed(self)
```

**Explanation:** Cached property returning `not attr_type or ((self.assigned_value._type_ and self.assigned_value._type_ is not attr_type) and issubclass(self.assigned_value._type_, attr_type))`.

**Returns:** True if a type filter condition is needed for the attribute assignment, else False.

**Implementation Details:**
- Key calls: `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:934 (AttributeMatch._resolve)`

#### `AttributeMatch._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L991-L992`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L991-L992) (2 LOC)

```python
@property
def _name_(self) -> str
```

**Explanation:** Property formatting an `AttributeMatch` label as `<parent_name>.<attribute_name>` for diagnostic messages and AST display.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 4, tests: 0)
- Overrides: `krrood.entity_query_language.query.match.AbstractMatchExpression._name_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:995 (AttributeMatch.__repr__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:998 (AttributeMatch.__str__)`

#### `AttributeMatch.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L994-L995`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L994-L995) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns `self._name_` (`<parent_name>.<attribute_name>`) as the developer-facing representation of an `AttributeMatch`. Delegating to `_name_` keeps tracebacks, exception messages, and match-tree inspections concise instead of printing full recursive dataclass fields.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AttributeMatch.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L997-L998`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L997-L998) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Returns `self._name_` (`<parent_name>.<attribute_name>`) as the human-readable string representation of an `AttributeMatch`. Ensures log output and error messages refer to attribute constraints cleanly by their qualified match path.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AttributeMatch.construct_value_from_bindings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L1000-L1023`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L1000-L1023) (24 LOC)

```python
def construct_value_from_bindings(self, *, bindings: Bindings) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bindings`: `Bindings` — The values of the pattern's variables, keyed by the identifier of the variable assigned to each attribute.

**Returns:** `Any` — The value this attribute takes under the bindings: an instance constructed from them for a nested match, otherwise the value of the assigned variable evaluated under them.

**Implementation Details:**
- Key calls: `next`, `self.assigned_variable._evaluate_`, `OperationResult`, `isinstance`, `UnboundPatternVariable`, `self.assigned_value._construct_instance_from_bindings_`
- Raises: `UnboundPatternVariable` (If the bindings do not bind the assigned variable and it states no value of its own.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:613 (Match._construct_argument_from_bindings_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:615 (Match._construct_argument_from_bindings_)`

#### `AttributeMatch._stating_match_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L1026-L1033`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L1026-L1033) (8 LOC)

```python
@property
def _stating_match_(self) -> Match
```

**Explanation:** Computes and returns the `_stating_match_` value via `isinstance`.

**Returns:** `Match` — The match whose pattern states this attribute, and whose factory builds the object owning it.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:634 (Match._conditions_on_stated_values_)`

#### `AttributeMatch.name_from_variable_access_path`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L1036-L1041`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L1036-L1041) (6 LOC)

```python
@property
def name_from_variable_access_path(self)
```

**Explanation:** specific wrappings.

**Returns:** The last name from the variables access path. This is similar to `self._name_` but without `Match`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 2, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:1209 (UnderspecifiedStatementInfeasibleForEntityQueryLanguageGeneration.error_message)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:575 (UnderspecifiedParameters._resolve_search_variable_name_and_type)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:579 (UnderspecifiedParameters._resolve_search_variable_name_and_type)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:582 (UnderspecifiedParameters._resolve_search_variable_name_and_type)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:598 (UnderspecifiedParameters._handle_literal_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:786 (UnderspecifiedParameters._extract_variables_from_primitive_krrood_variable)` (+3 more)
- Test references: `test/krrood_test/test_eql/test_backends.py:92 (test_nested_action)`, `test/krrood_test/test_eql/test_causal/test_cause.py:29 (_arm_attribute_match)`, `test/krrood_test/test_eql/test_causal/test_cause.py:62 (test_two_cause_marked_attributes_resolve_to_distinct_objects)`, `test/krrood_test/test_eql/test_causal/test_confounder.py:27 (_confounder_attribute_match)`, `test/krrood_test/test_eql/test_causal/test_confounder.py:50 (test_two_confounder_marked_attributes_resolve_to_distinct_objects)`

#### `AttributeMatch._type_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L1044-L1059`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/match.py#L1044-L1059) (16 LOC)

```python
@property
def _type_(self) -> type[T] | None
```

**Explanation (Inherited from `krrood.entity_query_language.query.match.AbstractMatchExpression._type_`):** If the declared type is available return it, else if the variable is available
return its type, else return None.

Computes and returns the `_type_` value via `isclass, get_field_type_endpoint, get_type_hints_of_object, isinstance`.

**Returns:** `type[T] | None`

**Implementation Details:**
- Key calls: `isclass`, `get_field_type_endpoint`, `get_type_hints_of_object`, `isinstance`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 101, tests: 51)
- Overrides: `krrood.entity_query_language.query.match.AbstractMatchExpression._type_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:951 (AttributeMatch.assigned_variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:954 (AttributeMatch.assigned_variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:984 (AttributeMatch.is_type_filter_needed)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:802 (is_grounding)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1334 (step_types_of)`, `test/coraplex_test/test_transporting.py:76 (_underspecified_steps)`, `test/coraplex_test/test_transporting.py:248 (test_a_pick_and_place_grounds_the_steps_it_is_given)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:75 (test_kind_decides_which_relation_a_name_is_stated_under)` (+46 more)
