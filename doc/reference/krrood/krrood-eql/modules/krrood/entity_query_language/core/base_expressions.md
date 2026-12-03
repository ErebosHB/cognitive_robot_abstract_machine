[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.core.base_expressions`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py) (1724 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 16 classes, 0 top-level functions, 106 total functions/methods (101 active, 1 test-only, 4 unreferenced)

## Overview

Core symbolic AST foundation (1,724 LOC) defining `SymbolicExpression` and its structural base classes (`UnaryExpression`, `BinaryExpression`, `MultiArityExpression`, `TruthValuedExpression`, `TruthValueOperator`, `DerivedExpression`, `Filter`, `Selectable`) alongside evaluation carrier types (`OperationResult`, `ProbabilisticOperationResult`, `UnificationDict`) and `RuleTreeContext`. Manages UUID-keyed expression DAG topology, parent/child pointers, per-evaluation node indexing, context-managed evaluation lifecycle, and conclusion firing at active condition roots.

> **Module docstring:** This module defines the fundamental symbolic expression classes for the Entity Query
Language.

It contains the base classes for all expressions, results, and binding management used
during query evaluation.

## Contents

- **Classes:** [`RuleTreeContext`](#class-ruletreecontext) (0 methods), [`HasExpression`](#class-hasexpression) (1 methods), [`Operand`](#class-operand) (2 methods), [`MatchAssignedValue`](#class-matchassignedvalue) (1 methods), [`SymbolicExpression`](#class-symbolicexpression) (63 methods), [`UnaryExpression`](#class-unaryexpression) (3 methods), [`MultiArityExpression`](#class-multiarityexpression) (4 methods), [`BinaryExpression`](#class-binaryexpression) (5 methods), [`TruthValuedExpression`](#class-truthvaluedexpression) (1 methods), [`TruthValueOperator`](#class-truthvalueoperator) (1 methods), [`DerivedExpression`](#class-derivedexpression) (2 methods), [`Filter`](#class-filter) (3 methods), [`OperationResult`](#class-operationresult) (13 methods), [`ProbabilisticOperationResult`](#class-probabilisticoperationresult) (0 methods), [`UnificationDict`](#class-unificationdict) (2 methods), [`Selectable`](#class-selectable) (5 methods)

## Classes

### Class `RuleTreeContext`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L69-L88`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L69-L88) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

A `with`-block anchor together with the parent edge its rule tree reaches it by.

A shared node has several parents, so which parent a rule-tree edit must happen above
is only defined relative to the branch that is asking. Recording that edge when the
block is entered keeps the answer independent of which parent happened to be attached
first.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `SymbolicExpression` | *(required)* | The condition node the `with` block anchors on. |
| `owning_parent` | `SymbolicExpression \| None` | *(required)* | The parent through which the asking rule tree reaches `condition`, kept current by whoever splices a new node into that edge. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasExpression`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L91-L105`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L91-L105) | **Bases:** `ABC` | **Class references:** 9 prod, 0 test

Anything verbalization/build steps can resolve to a single underlying
`SymbolicExpression` to scan or build, regardless of what kind of object
routes to it (a plain expression, a `krrood.entity_query_language.query.match.Match`,
a `krrood.parametrization.probabilistic_queries.ProbabilisticQuery`,
...). Callers use `_get_expression_` polymorphically instead of an
`isinstance` chain over every such wrapper type.

#### `HasExpression._get_expression_`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L102-L105`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L102-L105) (4 LOC)

```python
@abstractmethod
def _get_expression_(self) -> SymbolicExpression
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `SymbolicExpression` — The `SymbolicExpression` this object represents or wraps.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Overridden by: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._get_expression_`, `krrood.entity_query_language.query.match.Match._get_expression_`, `krrood.parametrization.probabilistic_queries.Probability._get_expression_`, `krrood.parametrization.probabilistic_queries.Distribution._get_expression_`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1818 (eql_to_sql)`, `krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:181 (ResultLoading.from_query)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_probable_variable.py:58 (test_new_underspecified_with_factory)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:289 (test_constrain_to_free_space_adds_a_where_condition)`

### Class `Operand`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L108-L129`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L108-L129) | **Bases:** `ABC` | **Class references:** 10 prod, 2 test

Something that can stand where an expression is expected as an operand, which it does
by contributing the expression it stands for.

#### `Operand._symbolic_expression_`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L116-L119`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L116-L119) (4 LOC)

```python
@property
@abstractmethod
def _symbolic_expression_(self) -> SymbolicExpression
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `SymbolicExpression` — The expression this contributes where an operand is expected.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._symbolic_expression_`, `krrood.entity_query_language.core.mapped_variable.HasSymbolicOperations._symbolic_expression_`, `krrood.entity_query_language.core.mapped_variable.CanBehaveLikeAVariable._symbolic_expression_`, `krrood.entity_query_language.query.match.Match._symbolic_expression_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:129 (Operand._quantifier_operands_)`

#### `Operand._quantifier_operands_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L121-L129`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L121-L129) (9 LOC)

```python
def _quantifier_operands_(self, *, condition: Any) -> tuple[SymbolicExpression, Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition`: `Any` — The condition a quantifier over this states.

**Returns:** `tuple[SymbolicExpression, Any]` — The variable the quantifier ranges over and the condition it states of each value, which are this operand's expression and *condition*.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.match.Match._quantifier_operands_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:141 (QuantifiedConditional.__post_init__)`

### Class `MatchAssignedValue`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L132-L145`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L132-L145) | **Bases:** `ABC` | **Class references:** 5 prod, 2 test

Something that can be assigned to an attribute in a match pattern, which it does by
standing for a variable in that attribute's condition.

#### `MatchAssignedValue._as_assigned_variable_`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L139-L145`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L139-L145) (7 LOC)

```python
@abstractmethod
def _as_assigned_variable_(self, *, attribute_type: type | None) -> SymbolicExpression
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `attribute_type`: `type | None` — The type of the attribute this is assigned to.

**Returns:** `SymbolicExpression` — The variable this stands for in that attribute's condition.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._as_assigned_variable_`, `krrood.entity_query_language.operators.causal.CausalRoleMarker._as_assigned_variable_`, `krrood.entity_query_language.query.match.AbstractMatchExpression._as_assigned_variable_`

### Class `SymbolicExpression`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L149-L1210`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L149-L1210) | **Bases:** `AbstractContextManager`, `HasExpression`, `Operand`, `MatchAssignedValue` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 50 prod, 26 test

Base class for all symbolic expressions.

Symbolic expressions form a rooted directed acyclic graph and are evaluated lazily
to produce bindings for variables, subject to logical constraints.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_id_` | `uuid.UUID` | `field(init=False, repr=False, default_factory=uuid.uuid4)` | Unique identifier of this node. |
| `_conclusions_` | `set[Conclusion]` | `field(init=False, default_factory=set)` | Set of conclusion expressions attached to this node, these are evaluated when the truth value of this node is true during evaluation. |
| `_symbolic_expression_stack_` | `ClassVar[list[RuleTreeContext]]` | `[]` | The current stack of symbolic expressions that has been entered using the `with` statement, each paired with the parent edge its rule tree reaches it by. |
| `_children_` | `list[SymbolicExpression]` | `field(init=False, repr=False, default_factory=list)` | The children expressions of this symbolic expression. |
| `_parents_` | `list[SymbolicExpression]` | `field(init=False, repr=False, default_factory=list)` | The parents expressions of this symbolic expression. |
| `_parent__` | `SymbolicExpression \| None` | `field(init=False, repr=False, default=None)` | Internal attribute used to track the parent symbolic expression of this expression. |
| `_expression_` | `SymbolicExpression` | `field(init=False, repr=False)` | Useful when this expression is a builder that wires multiple components together to create the final expression.  This defaults to Self. |
| `_limit_` | `int \| None` | `field(init=False, repr=False, default=None)` | The maximum number of results to return during evaluation. |
| `_expression_id_cache_` | `dict[uuid.UUID, SymbolicExpression]` | `field(init=False, repr=False, default_factory=dict, compare=False)` | Cache of expressions by their unique identifier. |

#### `SymbolicExpression.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L215-L216`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L215-L216) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook for every `SymbolicExpression` node that sets `self._expression_ = self`. Establishing this self-reference allows uniform access to the underlying symbolic expression across wrappers, selectables, and query descriptors.

**Implementation Details:**
- Mutates state: `self._expression_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.MultiArityExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.BinaryExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`, `krrood.entity_query_language.core.mapped_variable.MappedVariable.__post_init__`, `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments.__post_init__`, `krrood.entity_query_language.core.variable.CanHaveDomainSource.__post_init__`, `krrood.entity_query_language.core.variable.Variable.__post_init__` (+13 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1228 (UnaryExpression.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1255 (MultiArityExpression.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1291 (BinaryExpression.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1681 (Selectable.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:122 (CausesEffect.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:144 (QuantifiedConditional.__post_init__)`

#### `SymbolicExpression._get_expression_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L218-L219`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L218-L219) (2 LOC)

```python
def _get_expression_(self) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Returns:** `SymbolicExpression` — The `SymbolicExpression` this object represents or wraps.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Overrides: `krrood.entity_query_language.core.base_expressions.HasExpression._get_expression_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:145 (VerbalizationPipeline.verbalize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:72 (EQLVerbalizer.build)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_probable_variable.py:58 (test_new_underspecified_with_factory)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:289 (test_constrain_to_free_space_adds_a_where_condition)`

#### `SymbolicExpression._symbolic_expression_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L222-L226`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L222-L226) (5 LOC)

```python
@property
def _symbolic_expression_(self) -> SymbolicExpression
```

**Explanation:** Read-only property returning `self`.

**Returns:** `SymbolicExpression` — This expression, which is what it contributes as an operand.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.core.base_expressions.Operand._symbolic_expression_`
- Overridden by: `krrood.entity_query_language.core.mapped_variable.CanBehaveLikeAVariable._symbolic_expression_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:495 (SymbolicExpression._as_operand_)`
- Test references: `test/krrood_test/test_eql/test_core/test_operand.py:23 (test_match_contributes_the_query_it_stands_for)`

#### `SymbolicExpression._as_assigned_variable_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L228-L235`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L228-L235) (8 LOC)

```python
def _as_assigned_variable_(self, *, attribute_type: type | None) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `attribute_type`: `type | None` — The type of the attribute this is assigned to.

**Returns:** `SymbolicExpression` — This expression, which stands for itself in the attribute's condition.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.MatchAssignedValue._as_assigned_variable_`
- Overridden by: `krrood.entity_query_language.operators.causal.CausalRoleMarker._as_assigned_variable_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:954 (AttributeMatch.assigned_variable)`

#### `SymbolicExpression._variable_rooted_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L238-L248`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L238-L248) (11 LOC)

```python
@property
def _variable_rooted_(self) -> SymbolicExpression
```

**Explanation:** The form of this expression rooted at a variable rather than at a query.

A chain taken from a query names the same thing as the same chain taken from the
variable that query selects, so a reader that identifies an expression by how it
is written has to see both in the one form.

**Returns:** `SymbolicExpression` — This expression, which is no chain and so has no root to replace.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.MappedVariable._variable_rooted_`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:81 (WhereExpressionToRandomEventTranslator.variables)`
- Test references: `test/krrood_test/test_eql/test_core/test_query_type.py:60 (test_chain_taken_from_a_query_has_the_variable_rooted_form_of_its_variable)`, `test/krrood_test/test_eql/test_core/test_query_type.py:65 (test_chain_taken_from_a_variable_is_its_own_variable_rooted_form)`, `test/krrood_test/test_eql/test_core/test_query_type.py:71 (test_expression_that_is_no_chain_is_its_own_variable_rooted_form)`

#### `SymbolicExpression._rerooted_on_selection_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L250-L256`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L250-L256) (7 LOC)

```python
def _rerooted_on_selection_(self, *, chain: MappedVariable) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `chain`: `MappedVariable` — A mapping chain based on this expression.

**Returns:** `SymbolicExpression` — The chain as written, since this expression selects no variable it could be re-rooted onto.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.Query._rerooted_on_selection_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:632 (MappedVariable._variable_rooted_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:198 (Distribution.__post_init__)`

#### `SymbolicExpression._node_for_new_position_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L258-L279`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L258-L279) (22 LOC)

```python
def _node_for_new_position_(self) -> SymbolicExpression
```

**Explanation:** For a normal expression this is a fresh clone: it gets a new identity and none of the
original's parents, children, or conclusions, so wiring it into a new position cannot
overwrite the original's `_parent_` (which its old parent still references) nor leak
conclusions back into it. Children are not deep-copied — only this node is cloned.

> **Note:** `krrood.entity_query_language.core.mapped_variable.MappedVariable` nodes are
    shared-identity singletons and override this to return themselves, since sharing them
    across positions is intended and safe.

**Returns:** `SymbolicExpression` — The node to wire into a new tree position without corrupting this one.

**Implementation Details:**
- Key calls: `set`, `uuid.uuid4`, `clone.__dict__.update`, `self.__class__.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.MappedVariable._node_for_new_position_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:124 (ConclusionSelector.insert_at)`

#### `SymbolicExpression._get_expression_by_id_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L281-L317`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L281-L317) (37 LOC)

```python
def _get_expression_by_id_(self, *, id_: uuid.UUID) -> SymbolicExpression
```

**Explanation:** Looks up any node in the expression DAG by its `uuid.UUID` (`id_`), raising `NoExpressionFoundForGivenID` if absent. It checks an instance-local `_expression_id_cache_` first (avoiding class-level `lru_cache` strong-reference leaks), then consults an immutable evaluation-scoped `id -> node` index built once per evaluation pass (`_evaluation_scoped_expression_index_`) for O(1) hits and fast negative lookups. Outside an active evaluation it falls back to scanning `self._all_expressions_` and caches the found node.

**Contract (Docstring):** Retrieve the expression with the given ID from the collection of all
expressions.

**Parameters:**
- `id_`: `uuid.UUID` — The unique identifier of the expression to retrieve.

**Returns:** `SymbolicExpression` — The expression with the specified ID, or raises NoExpressionFoundForGivenID if not found.

**Implementation Details:**
- Key calls: `next`, `NoExpressionFoundForGivenID`, `self._evaluation_scoped_expression_index_`
- Raises: `NoExpressionFoundForGivenID`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:545 (SymbolicExpression._unification_of_)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:376 (InferenceExplanation.get_satisfied_conditions_and_their_bindings)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:228 (GroupedBy.is_already_grouped)`

#### `SymbolicExpression.tolist`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L319-L331`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L319-L331) (13 LOC)

```python
def tolist(self, *, backend: QueryBackend | None=None, state: TermReader | None=None) -> list[T | dict[T | SymbolicExpression, T]]
```

**Explanation:** Evaluate and return the results as a list.

**Parameters:**
- `backend`: `QueryBackend | None` = `None` — Optional query backend; forwarded to `evaluate`.
- `state`: `TermReader | None` = `None` — Forwarded to `evaluate`.

**Returns:** `list[T | dict[T | SymbolicExpression, T]]` — Returns `make_list(self.evaluate(backend=backend, state=state))`.

**Implementation Details:**
- Key calls: `make_list`, `self.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:962 (UnderspecifiedParameters._domain_objects_of)`

#### `SymbolicExpression.first`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L333-L347`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L333-L347) (15 LOC)

```python
def first(self, *, backend: QueryBackend | None=None, state: TermReader | None=None) -> T | dict[T | SymbolicExpression, T]
```

**Explanation:** Convenience entry point that evaluates the symbolic expression (forwarding optional `backend` and `state` `TermReader` to `self.evaluate`) and returns the first yielded result via `next(...)`. Raises `StopIteration` when the expression produces no matching results.

**Contract (Docstring):** Evaluate and return the first result of the query object descriptor.

**Parameters:**
- `backend`: `QueryBackend | None` = `None` — Optional query backend; forwarded to `evaluate`.
- `state`: `TermReader | None` = `None` — Forwarded to `evaluate`.

**Returns:** `T | dict[T | SymbolicExpression, T]` — The first result of the query object descriptor.

**Implementation Details:**
- Key calls: `next`, `self.evaluate`
- Raises: `StopIteration` (If no results are found.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (20 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 21, tests: 20)
- Polymorphic/dynamic production references: `experiments/src/experiments/sage_10k/demos.py:138 (Sage10kAbstractDemoHSRB.main_entrance)`, `experiments/src/experiments/sage_10k/demos.py:205 (Sage10kGymDemo.main_entrance)`, `experiments/src/experiments/sage_10k/demos.py:206 (Sage10kGymDemo.main_entrance)`, `experiments/src/experiments/sage_10k/demos.py:225 (Sage10kGymDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:291 (Sage10kTVStudioDemo.book_to_pick)`, `experiments/src/experiments/sage_10k/demos.py:313 (Sage10kTVStudioDemo.book_to_pick)` (+15 more)
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:146 (graspable_annotation)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:753 (test_nearest_object_type)`, `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:32 (test_structural_cache_never_strongly_references_expressions)`, `test/krrood_test/test_eql/test_core/test_queries.py:1496 (test_first)`, `test/krrood_test/test_eql/test_core/test_queries.py:1498 (test_first)` (+15 more)

#### `SymbolicExpression.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L349-L367`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L349-L367) (19 LOC)

```python
def evaluate(self, *, backend: QueryBackend | None=None, state: TermReader | None=None) -> Iterator[T | dict[T | SymbolicExpression, T]]
```

**Explanation:** Public user-facing evaluation entry point for `SymbolicExpression` instances that streams mapped query results. It wraps `self._processed_results_()` in `EvaluationContext.iterate_reading_from(term_reader=state, results=...)`, installing an optional `TermReader` (`state`) to intercept attribute, index, call, and predicate reads instead of querying live object state. The `backend` parameter is accepted for interface parity with `Query` and `Match` while native evaluation always runs here.

**Contract (Docstring):** Evaluate the query and map the results to the correct output data structure.
This is the exposed evaluation method for users.

**Parameters:**
- `backend`: `QueryBackend | None` = `None` — Accepted for interface uniformity with `Query`/`Match`; the base symbolic-expression engine always evaluates natively and ignores this argument.
- `state`: `TermReader | None` = `None` — What the evaluation reads the values of attributes, indexes, calls and predicates from; their live values when omitted.

**Returns:** `Iterator[T | dict[T | SymbolicExpression, T]]`

**Implementation Details:**
- Key calls: `EvaluationContext.iterate_reading_from`, `self._processed_results_`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 5, dynamic: 4, tests: 11)
- Overridden by: `krrood.entity_query_language.operators.aggregators.Aggregator.evaluate`, `krrood.entity_query_language.query.query.Query.evaluate`
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:117 (evaluate_with_confidence_guard)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:331 (SymbolicExpression.tolist)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:347 (SymbolicExpression.first)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:327 (Query._evaluate_natively_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:328 (Query._evaluate_natively_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py:65 (GuardCondition.holds_for)`
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:68 (test_suspended_evaluation_does_not_leave_its_context_set)`, `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:89 (test_resumed_evaluation_sees_its_own_context_on_every_result)`, `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:114 (test_interleaved_evaluations_of_one_query_each_keep_their_own_context)`, `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:115 (test_interleaved_evaluations_of_one_query_each_keep_their_own_context)`, `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:143 (test_evaluation_started_while_another_is_suspended_gets_its_own_context)` (+6 more)

#### `SymbolicExpression._processed_results_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L369-L376`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L369-L376) (8 LOC)

```python
def _processed_results_(self) -> Iterator[T | dict[T | SymbolicExpression, T]]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterator[T | dict[T | SymbolicExpression, T]]` — The results of a new evaluation, mapped to the output data structure and limited to `_limit_`.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `itertools.islice`, `self._process_result_`, `self._true_results_`, `SymbolGraph().remove_dead_instances`, `SymbolGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:366 (SymbolicExpression.evaluate)`

#### `SymbolicExpression._true_results_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L378-L400`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L378-L400) (23 LOC)

```python
def _true_results_(self) -> Iterator[OperationResult]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterator[OperationResult]` — The raw `OperationResult` instances of a new evaluation of this expression whose truth value is true, before `_process_result_` maps them to output values. The evaluation runs in the current evaluation context if one is set and no evaluation is running in it, otherwise in a context of its own (see `_create_new_context_and_evaluate_`). An expression that is not a `TruthValuedExpression` records a selectable value rather than a truth, so its results pass through unfiltered regardless of that value's truthiness.

**Implementation Details:**
- Key calls: `isinstance`, `self._create_new_context_and_evaluate_`, `evaluation_context.iterate_as_current`, `self._evaluate_within_`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:375 (SymbolicExpression._processed_results_)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:327 (_get_true_results)`

#### `SymbolicExpression._replace_child_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L402-L423`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L402-L423) (22 LOC)

```python
def _replace_child_(self, *, old_child: SymbolicExpression, new_child: SymbolicExpression)
```

**Explanation:** Replace a child expression with a new child expression.

Every reference this expression holds to *old_child* is replaced, since an
expression filling several operands is one and the same operand in each of them.
Other parents of *old_child* keep it.

**Parameters:**
- `old_child`: `SymbolicExpression` — The old child expression.
- `new_child`: `SymbolicExpression` — The new child expression.

**Implementation Details:**
- Key calls: `self._replace_child_field_`, `old_child._remove_parent_`, `children_ids.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:379 (Query._reroot_condition_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:374 (Query._reroot_condition_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:153 (ConclusionSelector.insert_at)`
- Test references: `test/krrood_test/test_eql/test_core/test_expression_graph_rewiring.py:43 (test_detaching_a_parent_keeps_the_other_parents)`, `test/krrood_test/test_eql/test_core/test_expression_graph_rewiring.py:56 (test_replacing_a_child_with_its_sibling_leaves_the_sibling_once)`, `test/krrood_test/test_eql/test_core/test_expression_graph_rewiring.py:66 (test_replacing_a_child_replaces_every_branch_of_a_case_holding_it)`

#### `SymbolicExpression._replace_child_field_`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L426-L435`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L426-L435) (10 LOC)

```python
@abstractmethod
def _replace_child_field_(self, *, old_child: SymbolicExpression, new_child: SymbolicExpression)
```

**Explanation:** Replace every child field that holds *old_child* with *new_child*.

**Parameters:**
- `old_child`: `SymbolicExpression` — The old child expression.
- `new_child`: `SymbolicExpression` — The new child expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.base_expressions.UnaryExpression._replace_child_field_`, `krrood.entity_query_language.core.base_expressions.MultiArityExpression._replace_child_field_`, `krrood.entity_query_language.core.base_expressions.BinaryExpression._replace_child_field_`, `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments._replace_child_field_`, `krrood.entity_query_language.core.variable.Variable._replace_child_field_`, `krrood.entity_query_language.core.variable.InstantiatedVariable._replace_child_field_`, `krrood.entity_query_language.core.variable.ExternallySetVariable._replace_child_field_`, `krrood.entity_query_language.operators.conditionals.CaseWhen._replace_child_field_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:423 (SymbolicExpression._replace_child_)`

#### `SymbolicExpression._remove_parent_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L437-L456`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L437-L456) (20 LOC)

```python
def _remove_parent_(self, *, parent: SymbolicExpression)
```

**Explanation:** Remove the parent relationship between this expression and the given parent
expression.

When the removed parent is the primary one, another remaining parent is promoted
so a node that still lives elsewhere in the DAG keeps a valid primary parent.

**Parameters:**
- `parent`: `SymbolicExpression` — The parent expression to remove.

**Implementation Details:**
- Mutates state: `self._parent__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:422 (SymbolicExpression._replace_child_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:882 (SymbolicExpression._parent_)`

#### `SymbolicExpression._update_children_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L458-L475`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L458-L475) (18 LOC)

```python
def _update_children_(self, *children: SymbolicExpression) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Update multiple children expressions of this symbolic expression.

**Parameters:**
- `*children`: `SymbolicExpression` — The new children expressions. Non-`SymbolicExpression` values are wrapped in `Literal` instances before being attached.

**Returns:** `tuple[SymbolicExpression, ...]` — A tuple of the updated child expressions corresponding to the provided `children` arguments.

**Implementation Details:**
- Key calls: `tuple`, `v._as_embeddable_child_`, `self._as_operand_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1229 (UnaryExpression.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1267 (MultiArityExpression.update_children)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1292 (BinaryExpression.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1043 (CallWithExpressionArguments._embedded_argument_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:313 (Variable._update_domain_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py:57 (CaseWhen.__post_init__)` (+1 more)

#### `SymbolicExpression._as_operand_`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L478-L495`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L478-L495) (18 LOC)

```python
@staticmethod
def _as_operand_(*, value: Any, name: str | None=None) -> SymbolicExpression
```

**Explanation:** Read a value as the expression it contributes where an operand is expected.

An `Operand` contributes the expression it stands for, which for an
expression is itself and for a match, which is not part of the expression graph,
is the query it stands for. Anything else stands for nothing symbolic and is a
literal.

**Parameters:**
- `value`: `Any` — The value given where an expression is expected.
- `name`: `str | None` = `None` — The name to give a literal, where the operand is a named one.

**Returns:** `SymbolicExpression` — The expression the value contributes.

**Implementation Details:**
- Key calls: `isinstance`, `Literal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:469 (SymbolicExpression._update_children_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1654 (UnificationDict.__getitem__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:486 (InstantiatedVariable._update_child_variables_from_kwargs_)`, `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:251 (ConditionEvaluation.from_condition)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:373 (_quantify_or_build_match)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:279 (Query.__post_init__)`
- Test references: `test/krrood_test/test_eql/test_core/test_operand.py:18 (test_expression_contributes_itself)`, `test/krrood_test/test_eql/test_core/test_operand.py:23 (test_match_contributes_the_query_it_stands_for)`, `test/krrood_test/test_eql/test_core/test_operand.py:27 (test_value_standing_for_nothing_symbolic_is_a_literal)`, `test/krrood_test/test_eql/test_core/test_operand.py:38 (test_new_kind_of_operand_contributes_the_expression_it_stands_for)`

#### `SymbolicExpression._as_embeddable_child_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L497-L507`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L497-L507) (11 LOC)

```python
def _as_embeddable_child_(self, *, parent: SymbolicExpression) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent`: `SymbolicExpression` — The expression about to take this expression as a child.

**Returns:** `SymbolicExpression` — The node that should be stored as `parent`'s child, defaulting to this expression's compiled form. Subclasses whose compiled form is mutable and shared (for example `krrood.entity_query_language.query.query.Query`) override this to embed an immutable snapshot instead.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.Query._as_embeddable_child_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:471 (SymbolicExpression._update_children_)`

#### `SymbolicExpression._ensure_children_ids_are_cached_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L509-L519`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L509-L519) (11 LOC)

```python
def _ensure_children_ids_are_cached_(self, *children: SymbolicExpression) -> None
```

**Explanation:** Ensure that the IDs of the provided children expressions, and all of their own
descendants, are cached within the current expression.

**Parameters:**
- `*children`: `SymbolicExpression` — The children expressions to cache IDs for.

**Returns:** `None`

**Implementation Details:**
- Recursive implementation.
- Key calls: `self._ensure_children_ids_are_cached_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:887 (SymbolicExpression._parent_)`

#### `SymbolicExpression._process_result_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L521-L533`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L521-L533) (13 LOC)

```python
def _process_result_(self, *, result: OperationResult) -> Any
```

**Explanation:** Map the result to the correct output data structure for user usage.

It defaults to returning the bindings as a dictionary mapping variable objects
to their values.

**Parameters:**
- `result`: `OperationResult` — The result to be mapped.

**Returns:** `Any` — The mapped result.

**Implementation Details:**
- Key calls: `self._unification_of_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.base_expressions.TruthValuedExpression._process_result_`, `krrood.entity_query_language.core.base_expressions.DerivedExpression._process_result_`, `krrood.entity_query_language.core.base_expressions.Selectable._process_result_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:375 (SymbolicExpression._processed_results_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1446 (DerivedExpression._process_result_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1600 (OperationResult.value)`

#### `SymbolicExpression._unification_of_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L535-L554`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L535-L554) (20 LOC)

```python
def _unification_of_(self, *, result: OperationResult) -> UnificationDict
```

**Explanation:** A truth-valued expression records the truth of an operation rather than a value
a caller selects, so its binding is not part of the unification.

**Parameters:**
- `result`: `OperationResult` — The result to be mapped.

**Returns:** `UnificationDict` — The value bindings of *result*, keyed by the expression that produced each one.

**Implementation Details:**
- Key calls: `UnificationDict`, `isinstance`, `self._get_expression_by_id_`, `result.bindings.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:533 (SymbolicExpression._process_result_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1387 (TruthValuedExpression._process_result_)`

#### `SymbolicExpression._result_is_false_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L556-L568`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L556-L568) (13 LOC)

```python
def _result_is_false_(self, *, result: OperationResult) -> bool
```

**Explanation:** Read the truth of a result this expression produced.

**Parameters:**
- `result`: `OperationResult` — A result whose operand is this expression.

**Returns:** `bool` — Whether the operation was not satisfied, derived from the binding this expression recorded: an empty collection or a falsy value is false. Having recorded no binding is no truth claim, and therefore not false.

**Implementation Details:**
- Key calls: `is_iterable`, `len`, `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.Query._result_is_false_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1582 (OperationResult.is_false)`

#### `SymbolicExpression._build_operation_result_with_truth_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L570-L590`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L570-L590) (21 LOC)

```python
def _build_operation_result_with_truth_(self, *, truth: bool, bindings: Bindings, child_result: OperationResult | None=None) -> OperationResult
```

**Explanation:** Build a result that records *truth* as this expression's own truth value.

**Parameters:**
- `truth`: `bool` — The truth value this expression concluded.
- `bindings`: `Bindings` — The bindings to record the truth value in. Copied, so that a sibling evaluation branch sharing them is unaffected.
- `child_result`: `OperationResult | None` = `None` — The result this one was derived from, if any.

**Returns:** `OperationResult` — The result carrying the recorded truth value.

**Implementation Details:**
- Key calls: `OperationResult`, `copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (18 sites) (cross-pkg: 0, intra-pkg: 18, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:137 (CausesEffect._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:67 (Not._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:91 (LogicalBinaryOperator.evaluate_right)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:116 (AND._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:123 (AND._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:157 (OR._evaluate__)` (+12 more)

#### `SymbolicExpression._evaluate_`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L592-L612`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L592-L612) (21 LOC)

```python
def _evaluate_(self, *, sources: OperationResult | None=None)
```

**Explanation:** Internal evaluation wrapper around `_evaluate__` that guarantees every expression executes inside an active `EvaluationContext`. It queries `get_evaluation_context()`; if a context is already bound to the current `contextvars` scope, it delegates directly to `_evaluate_within_`, otherwise it initializes a fresh context via `_create_new_context_and_evaluate_` for the lifetime of the iteration.

**Contract (Docstring):** Wrapper for `SymbolicExpression._evaluate__` that manages evaluation context
lifecycle.

**Parameters:**
- `sources`: `OperationResult | None` = `None` — The current OperationResult carrying bindings of variables, or None.

**Returns:** An iterator of OperationResult instances.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._create_new_context_and_evaluate_`, `self._evaluate_within_`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 9, dynamic: 7, tests: 18)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:372 (monitoring_target_functions)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1419 (TruthValueOperator._evaluate_child_as_condition_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:536 (MappedVariable._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:199 (ExpressionDomain.values_with_sources)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:112 (Aggregator._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:272 (CountRange._count_ellipsis_in_domain_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:131 (UnaryArithmeticOperation._evaluate__)` (+3 more)
- Test references: `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:50 (test_inner_var_reachable_without_intermediate_query)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:89 (test_inner_var_reachable_through_query_wrapper_after_fix)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:125 (test_slim_query_binding_and_deep_binding_after_fix)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:160 (test_deep_all_bindings_now_works)`, `test/krrood_test/test_eql/test_core/test_operation_result_truth.py:39 (truth_values)` (+13 more)

#### `SymbolicExpression._create_new_context_and_evaluate_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L614-L635`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L614-L635) (22 LOC)

```python
def _create_new_context_and_evaluate_(self, *, sources: OperationResult | None=None) -> Iterator[OperationResult]
```

**Explanation:** Start a new evaluation of this expression, independent of any evaluation already
running, such as one that reaches this call through a lazily iterated domain.

The evaluation already running is current again whenever control returns to it.

**Parameters:**
- `sources`: `OperationResult | None` = `None` — The current OperationResult carrying bindings of variables, or None.

**Returns:** `Iterator[OperationResult]` — An iterator of OperationResult instances.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._evaluate_in_new_context_`, `create_default_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:391 (SymbolicExpression._true_results_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:612 (SymbolicExpression._evaluate_)`

#### `SymbolicExpression._evaluate_in_new_context_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L637-L658`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L637-L658) (22 LOC)

```python
def _evaluate_in_new_context_(self, *, evaluation_context: EvaluationContext, sources: OperationResult | None=None) -> Iterator[OperationResult]
```

**Explanation:** Start an evaluation of this expression in a context no evaluation has used yet.

**Parameters:**
- `evaluation_context`: `EvaluationContext` — The new context the evaluation runs in.
- `sources`: `OperationResult | None` = `None` — The current OperationResult carrying bindings of variables, or None.

**Returns:** `Iterator[OperationResult]` — An iterator of OperationResult instances.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `evaluation_context.iterate_as_current`, `self._evaluate_within_`, `evaluation_context.active_conditions_root.set_active_root_if_not_set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:633 (SymbolicExpression._create_new_context_and_evaluate_)`, `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:256 (ConditionEvaluation.from_condition)`

#### `SymbolicExpression._evaluate_within_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L660-L711`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L660-L711) (52 LOC)

```python
def _evaluate_within_(self, *, evaluation_context: EvaluationContext, sources: OperationResult | None=None) -> Iterator[OperationResult]
```

**Explanation:** Core per-node evaluation driver that notifies context observers (`on_evaluate_enter`, `on_result_yielded`, `on_evaluate_exit` in a `finally` block) and manages binding propagation. It clones incoming `sources.bindings` (or creates an empty `OperationResult` sentinel when `sources` is `None`); if `self._id_` is already bound in `bindings`, it short-circuits and yields a reused `OperationResult`. Otherwise it iterates over `self._evaluate__(sources=sources)`, expands any unbound conclusion variables via `_results_with_conclusion_variables_bound_`, executes attached conclusions via `_evaluate_conclusions_and_update_bindings_`, and yields each finalized result.

**Contract (Docstring):** Evaluate this expression within the given evaluation context, notifying its
observers of every step.

**Parameters:**
- `evaluation_context`: `EvaluationContext` — The context of the evaluation this expression is part of.
- `sources`: `OperationResult | None` = `None` — The current OperationResult carrying bindings of variables, or None.

**Returns:** `Iterator[OperationResult]` — An iterator of OperationResult instances.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `evaluation_context.on_evaluate_enter`, `copy`, `OperationResult`, `evaluation_context.on_result_yielded`, `self._evaluate__`, `self._results_with_conclusion_variables_bound_`, `self._evaluate_conclusions_and_update_bindings_`, `evaluation_context.on_evaluate_exit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:394 (SymbolicExpression._true_results_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:607 (SymbolicExpression._evaluate_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:655 (SymbolicExpression._evaluate_in_new_context_)`

#### `SymbolicExpression._results_with_conclusion_variables_bound_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L713-L746`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L713-L746) (34 LOC)

```python
def _results_with_conclusion_variables_bound_(self, *, evaluation_context: EvaluationContext, current_result: OperationResult) -> Iterator[OperationResult]
```

**Explanation:** Expands a single `OperationResult` across every combination of domain values for variables referenced in `self._conclusions_` that are not yet bound in `current_result.bindings`. If there are no unbound conclusion variables, `self` is not the active conditions root in `evaluation_context`, or `current_result.is_false`, it yields `current_result` unchanged. Otherwise it runs `cartesian_product_while_passing_the_bindings_around` over the missing variables and clones `current_result` with updated bindings while explicitly preserving its non-init `_is_false_` truth flag.

**Parameters:**
- `evaluation_context`: `EvaluationContext` — The context of the evaluation this expression is part of.
- `current_result`: `OperationResult` — A result of this expression.

**Returns:** `Iterator[OperationResult]` — The result once per combination of values of the variables in this expression's conclusions that it leaves unbound, so that a conclusion is reached for each of them.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `cartesian_product_while_passing_the_bindings_around`, `tuple`, `unbound_variables.values`, `replace`, `evaluation_context.active_conditions_root.is_active_root`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:699 (SymbolicExpression._evaluate_within_)`

#### `SymbolicExpression._evaluate_conclusions_and_update_bindings_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L748-L789`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L748-L789) (42 LOC)

```python
def _evaluate_conclusions_and_update_bindings_(self, *, current_result: OperationResult) -> OperationResult
```

**Explanation:** Applies rule conclusions attached to `self._conclusions_` once evaluation reaches the active conditions root and the result evaluates to `True`. It determines root status via `evaluation_context.active_conditions_root.is_active_root(node=self)` (falling back to `self._conditions_root_ is self` only when called without an active `EvaluationContext`, e.g., across a raw thread boundary) so shared condition nodes reused by multiple `Filter` objects fire conclusions only for the running query. After updating `current_result.bindings` from each conclusion's `_evaluate_`, it notifies `evaluation_context.on_conclusions_processed`.

**Contract (Docstring):** Update the bindings of the results by evaluating the conclusions using the
received bindings.

**Parameters:**
- `current_result`: `OperationResult` — The current result of this expression.

**Returns:** `OperationResult`

**Implementation Details:**
- Key calls: `evaluation_context.on_conclusions_processed`, `next`, `conclusion._evaluate_`, `evaluation_context.active_conditions_root.is_active_root`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:703 (SymbolicExpression._evaluate_within_)`
- Test references: `test/krrood_test/test_eql/test_core/test_rules.py:964 (test_conclusions_fire_without_an_active_evaluation_context)`

#### `SymbolicExpression.conclusions_of_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L791-L799`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L791-L799) (9 LOC)

```python
def conclusions_of_type(self, *, conclusion_type: type[ConclusionType]) -> list[ConclusionType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `conclusion_type`: `type[ConclusionType]`

**Returns:** `list[ConclusionType]` — The conclusions attached to this expression that are instances of *conclusion_type*.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:175 (_collect_rule_paths)`
- Test references: `test/krrood_test/test_eql/test_core/test_rules.py:767 (test_conclusions_of_type_returns_matching_conclusions)`, `test/krrood_test/test_eql/test_core/test_rules.py:780 (test_conclusions_of_type_is_empty_without_matching_conclusions)`

#### `SymbolicExpression._evaluate__`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L802-L815`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L802-L815) (14 LOC)

```python
@abstractmethod
def _evaluate__(self, *, sources: OperationResult) -> Iterator[OperationResult]
```

**Explanation:** Evaluate the symbolic expression and set the operands bindings in the result
according to the evaluation logic of this expression.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterator[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.MappedVariable._evaluate__`, `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments._evaluate__`, `krrood.entity_query_language.core.variable.Variable._evaluate__`, `krrood.entity_query_language.core.variable.InstantiatedVariable._evaluate__`, `krrood.entity_query_language.core.variable.ExternallySetVariable._evaluate__`, `krrood.entity_query_language.operators.aggregators.Aggregator._evaluate__`, `krrood.entity_query_language.operators.aggregators.CountAll._evaluate__`, `krrood.entity_query_language.operators.arithmetic.ArithmeticOperation._evaluate__` (+18 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:696 (SymbolicExpression._evaluate_within_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py:94 (CaseWhen._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py:102 (CaseWhen._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py:104 (CaseWhen._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:715 (Query._evaluate__)`

#### `SymbolicExpression._contains_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L817-L824`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L817-L824) (8 LOC)

```python
def _contains_(self, *, expression: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression` — The expression to look for.

**Returns:** `bool` — Whether this expression is that one or reaches it as a descendant.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:843 (SymbolicExpression._parent_outside_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:851 (SymbolicExpression._parent_outside_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:79 (ExpressionOccurrence.depends_on_an_enclosing_quantifier)`

#### `SymbolicExpression._parent_outside_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L826-L854`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L826-L854) (29 LOC)

```python
def _parent_outside_(self, *, branch: SymbolicExpression) -> SymbolicExpression | None
```

**Explanation:** Finds the structural parent connecting this expression to the surrounding DAG while excluding any parent located inside a `branch` being spliced in. Because repeated attribute reads return the same expression node, a node may be referenced both by an enclosing rule and inside the incoming branch; checking `self._parent_` first and then scanning `self._parents_` for the first parent where `not branch._contains_(expression=parent)` prevents introducing a cycle when re-parenting. Returns `None` if no parent exists outside `branch`.

**Contract (Docstring):** The parent by which the surrounding graph reaches this expression, ignoring any
that lies inside *branch*.

Reading an attribute answers with the same node every time, so a node can be one
rule's whole condition and, at once, part of what another rule's condition is
written over. A parent inside *branch* is then the second of those rather than
the edge the surrounding graph holds this node by, and re-pointing it would make
*branch* hold what holds it.

**Parameters:**
- `branch`: `SymbolicExpression` — The branch about to be spliced in beside this expression.

**Returns:** `SymbolicExpression | None` — That parent, or `None` when nothing outside *branch* holds this expression.

**Implementation Details:**
- Key calls: `next`, `branch._contains_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:136 (ConclusionSelector.insert_at)`

#### `SymbolicExpression._has_parent_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L856-L861`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L856-L861) (6 LOC)

```python
def _has_parent_(self, *, expression: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression` — The expression to look for among this expression's parents.

**Returns:** `bool` — Whether the given expression is one of this expression's parents.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:885 (SymbolicExpression._parent_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1143 (SymbolicExpression._rule_tree_context_)`

#### `SymbolicExpression._parent_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L864-L868`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L864-L868) (5 LOC)

```python
@property
def _parent_(self) -> SymbolicExpression | None
```

**Explanation:** Read-only property returning `self._parent__`.

**Returns:** `SymbolicExpression | None` — The parent symbolic expression of this expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (19 sites) (cross-pkg: 0, intra-pkg: 19, dynamic: 14, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.Query._parent_[setter]`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:421 (SymbolicExpression._replace_child_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:846 (SymbolicExpression._parent_outside_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:844 (SymbolicExpression._parent_outside_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:843 (SymbolicExpression._parent_outside_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:941 (SymbolicExpression._root_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:940 (SymbolicExpression._root_)` (+13 more)

#### `SymbolicExpression._parent_[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L871-L897`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L871-L897) (27 LOC)

```python
@_parent_.setter
def _parent_(self, value: SymbolicExpression | None)
```

**Explanation:** Maintains the bidirectional parent-child DAG edges on a `SymbolicExpression` when assigning `_parent_`. It ignores self-assignment and, when assigned `None`, detaches the current primary parent via `_remove_parent_`; otherwise it appends `value` to `self._parents_` (caching child IDs on `value`), appends `self` to `value._children_` if its `_id_` is not already present, and sets `self._parent__` only if no primary parent is already recorded so shared DAG nodes do not have their primary structural parent hijacked.

**Contract (Docstring):** Set the parent symbolic expression of this expression.

**Parameters:**
- `value`: `SymbolicExpression | None` — The new parent symbolic expression of this expression.

**Implementation Details:**
- Mutates state: `self._parent__`
- Key calls: `value._children_.append`, `self._has_parent_`, `self._parents_.append`, `value._ensure_children_ids_are_cached_`, `self._remove_parent_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (19 sites) (cross-pkg: 0, intra-pkg: 19, dynamic: 14, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.Query._parent_[setter]`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:421 (SymbolicExpression._replace_child_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:846 (SymbolicExpression._parent_outside_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:844 (SymbolicExpression._parent_outside_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:843 (SymbolicExpression._parent_outside_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:941 (SymbolicExpression._root_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:940 (SymbolicExpression._root_)` (+13 more)

#### `SymbolicExpression._filter_condition_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L900-L912`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L900-L912) (13 LOC)

```python
@property
def _filter_condition_(self) -> SymbolicExpression | None
```

**Explanation:** Read-only property returning `next((expression.condition for expression in self._all_expressions_ if isinstance(expression, Filter)), None)`.

**Returns:** `SymbolicExpression | None` — The condition of the first `Filter` in this expression's graph, or `None` when no `Filter` gates it.

**Implementation Details:**
- Key calls: `next`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:920 (SymbolicExpression._conditions_root_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:932 (SymbolicExpression._has_condition_)`

#### `SymbolicExpression._conditions_root_`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L915-L923`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L915-L923) (9 LOC)

```python
@property
def _conditions_root_(self) -> SymbolicExpression
```

**Explanation:** Returns the top-level condition expression gating this node's evaluation. If an enclosing `Filter` governs this expression (`self._filter_condition_` is not `None`), that filter condition is returned; otherwise it falls back to the overall expression graph root `self._root_`. Used both intra-package and cross-package to inspect where conclusions attach and which condition tree governs a query.

**Returns:** `SymbolicExpression` — The condition gating this expression, or the root of its graph when no `Filter` gates it.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 8, dynamic: 1, tests: 25)
- Overridden by: `krrood.entity_query_language.query.query.Query._conditions_root_`
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:113 (evaluate_with_confidence_guard)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:652 (SymbolicExpression._evaluate_in_new_context_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:772 (SymbolicExpression._evaluate_conclusions_and_update_bindings_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1044 (Query._conditions_root_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1045 (Query._conditions_root_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:261 (BackwardInferenceIndex.query)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:51 (Conclusion.__post_init__)` (+2 more)
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:526 (test_having_node_hierarchy)`, `test/krrood_test/test_eql/test_core/test_rules.py:68 (test_generate_drawers_from_direct_condition)`, `test/krrood_test/test_eql/test_core/test_rules.py:100 (test_conditions_root_resolves_for_a_condition_shared_by_two_queries)`, `test/krrood_test/test_eql/test_core/test_rules.py:125 (test_conditions_root_resolves_for_a_subexpression_shared_by_two_compound_conditions)`, `test/krrood_test/test_eql/test_core/test_rules.py:156 (test_conditions_root_resolves_for_a_rule_condition_reused_as_another_querys_filter)` (+20 more)

#### `SymbolicExpression._has_condition_`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L926-L932`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L926-L932) (7 LOC)

```python
@property
def _has_condition_(self) -> bool
```

**Explanation:** Boolean property indicating whether this symbolic expression is currently gated by an explicit `Filter` condition rather than falling back to `_root_`. Implemented simply by testing `self._filter_condition_ is not None` so callers can distinguish filtered queries from unconstrained expressions.

**Returns:** `bool` — Whether a `Filter` gates this expression, i.e. whether `_conditions_root_` came from one rather than falling back to `_root_`.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:113 (evaluate_with_confidence_guard)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:652 (SymbolicExpression._evaluate_in_new_context_)`

#### `SymbolicExpression._root_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L935-L942`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L935-L942) (8 LOC)

```python
@property
def _root_(self) -> SymbolicExpression
```

**Explanation:** Read-only property returning `expression`.

**Returns:** `SymbolicExpression` — The root of the symbolic expression tree.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 2)
- Overridden by: `krrood.entity_query_language.query.query.Query._root_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:922 (SymbolicExpression._conditions_root_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:955 (SymbolicExpression._evaluation_root_query_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:983 (SymbolicExpression._all_expressions_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:984 (SymbolicExpression._all_expressions_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1001 (SymbolicExpression._evaluation_scoped_expression_index_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1031 (Query._root_)` (+4 more)
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:208 (test_evaluation_root_query_falls_back_to_the_structural_root_outside_an_evaluation)`, `test/krrood_test/test_eql/test_explanation.py:302 (test_robust_monitoring_check.NonMonitoredVariable.__init__)`

#### `SymbolicExpression._evaluation_root_query_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L945-L956`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L945-L956) (12 LOC)

```python
@property
def _evaluation_root_query_(self) -> SymbolicExpression
```

**Explanation:** Computes and returns the `_evaluation_root_query_` value via `get_evaluation_context`.

**Returns:** `SymbolicExpression` — The root of the query currently evaluating this expression, or `_root_` when no evaluation is active.

**Implementation Details:**
- Key calls: `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:716 (register_inference)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:260 (QuantifiedConditional._enclosing_query_)`
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:208 (test_evaluation_root_query_falls_back_to_the_structural_root_outside_an_evaluation)`

#### `SymbolicExpression._root_query_`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L959-L968`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L959-L968) (10 LOC)

```python
@property
def _root_query_(self) -> Query | None
```

**Explanation:** Computes and returns the `_root_query_` value via `isinstance`.

**Returns:** `Query | None` — The root query of the symbolic expression tree, or None if no query found.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolicExpression._name_`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L972-L976`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L972-L976) (5 LOC)

```python
@property
@abstractmethod
def _name_(self) -> str
```

**Explanation:** Abstract property that every concrete `SymbolicExpression` subclass must implement to supply a human-readable identifier or symbolic label for the node. Consumed by `__repr__`, query graph visualization, explanation traces, and cross-package verbalization or debugging utilities.

**Returns:** `str` — The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 11, tests: 5)
- Overridden by: `krrood.entity_query_language.core.base_expressions.UnaryExpression._name_`, `krrood.entity_query_language.core.base_expressions.MultiArityExpression._name_`, `krrood.entity_query_language.core.base_expressions.Filter._name_`, `krrood.entity_query_language.core.base_expressions.Selectable._name_`, `krrood.entity_query_language.core.mapped_variable.Attribute._name_`, `krrood.entity_query_language.core.mapped_variable.Index._name_`, `krrood.entity_query_language.core.mapped_variable.Call._name_`, `krrood.entity_query_language.core.variable.Variable._name_` (+10 more)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:594 (MeasuredComparison.variable_name)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:595 (MeasuredComparison.variable_name)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1210 (SymbolicExpression.__repr__)`, `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:284 (AmbiguousQueryAttribute.error_message)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:97 (ModelQueryParameters.variable_of)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:335 (_get_satisfied_names)`, `test/krrood_test/test_eql/test_explanation.py:883 (test_query_graph_satisfaction_colors)`, `test/krrood_test/test_eql/test_explanation.py:878 (test_query_graph_satisfaction_colors)`, `test/krrood_test/test_eql/test_explanation.py:918 (test_query_graph_faded_subtree_propagation)`, `test/krrood_test/test_eql/test_explanation.py:982 (test_explanation_condition_graph_and_visualize)`

#### `SymbolicExpression._all_expressions_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L979-L984`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L979-L984) (6 LOC)

```python
@property
def _all_expressions_(self) -> Iterator[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterator[SymbolicExpression]` — All nodes in the symbolic expression tree.

**Implementation Details:**
- Generator function (`yield`s values lazily).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.Query._all_expressions_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:310 (SymbolicExpression._get_expression_by_id_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:908 (SymbolicExpression._filter_condition_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:965 (SymbolicExpression._root_query_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1005 (SymbolicExpression._evaluation_scoped_expression_index_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1059 (Query._all_expressions_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1060 (Query._all_expressions_)` (+5 more)

#### `SymbolicExpression._evaluation_scoped_expression_index_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L986-L1007`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L986-L1007) (22 LOC)

```python
def _evaluation_scoped_expression_index_(self) -> weakref.WeakValueDictionary[uuid.UUID, SymbolicExpression] | None
```

**Explanation:** The tree is immutable while it is being evaluated, so the index is memoized on the evaluation
context (keyed by the tree root) and reused for every id lookup instead of re-scanning. The
values are held weakly so that a context outliving the evaluation cannot pin the tree or its
variables' domains; during the evaluation every node is kept alive by the tree itself.

**Returns:** `weakref.WeakValueDictionary[uuid.UUID, SymbolicExpression] | None` — An `id -> node` index of the whole tree, built once per evaluation, or `None` when called outside an active evaluation.

**Implementation Details:**
- Key calls: `weakref.WeakValueDictionary`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:298 (SymbolicExpression._get_expression_by_id_)`

#### `SymbolicExpression._descendants_`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1010-L1024`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1010-L1024) (15 LOC)

```python
@property
def _descendants_(self) -> Iterator[SymbolicExpression]
```

**Explanation:** Yields all descendant `SymbolicExpression` nodes in children-first, depth-first subtree order by delegating to `self._iter_descendants_(visited_ids=set())`. Tracking `visited_ids` ensures shared nodes in expression DAGs and deep rule trees are visited at most once, preventing exponential traversal blowup, while `Query` overrides isolate inner `ResultQuantifier` subtrees from outer query walks.

**Contract (Docstring):** A node reachable by more than one path (the expression graph is a DAG once conditions
share variables, and rule trees share whole subtrees) is yielded only on its first visit.
Without this a naive walk revisits shared subtrees once per path, which compounds into an
exponential traversal on deep rule trees.

Does not recurse into `ResultQuantifier` children so that inner query
subtrees remain isolated from outer query traversals (that isolation is
provided by `krrood.entity_query_language.query.query.Query`'s own
`_descendants_` override).

**Returns:** `Iterator[SymbolicExpression]` — All descendants of this symbolic expression in children first, then depth-first by subtree order.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._iter_descendants_`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 11, dynamic: 3, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.Query._descendants_`
- Cross-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:666 (StatedTaskCondition.nodes)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:823 (SymbolicExpression._contains_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:984 (SymbolicExpression._all_expressions_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1035 (SymbolicExpression._subtree_expressions_with_ids_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1087 (SymbolicExpression._compute_subtree_contains_)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:946 (NodeDescendants.__call__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:125 (Comparator._operand_contains_definite_query_)` (+5 more)

#### `SymbolicExpression._subtree_expressions_with_ids_`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1026-L1037`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1026-L1037) (12 LOC)

```python
def _subtree_expressions_with_ids_(self, *, ids: Collection[uuid.UUID]) -> set[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `ids`: `Collection[uuid.UUID]` — The identifiers to look for.

**Returns:** `set[SymbolicExpression]` — This expression and its descendants whose identifier is in *ids*.

**Implementation Details:**
- Key calls: `itertools.chain`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_eql/test_explanation.py:336 (_get_satisfied_names)`, `test/krrood_test/test_eql/test_explanation.py:448 (test_satisfied_conditions_exclude_a_short_circuited_operator)`

#### `SymbolicExpression._iter_descendants_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1039-L1056`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1039-L1056) (18 LOC)

```python
def _iter_descendants_(self, *, visited_ids: set[uuid.UUID]) -> Iterator[SymbolicExpression]
```

**Explanation:** Yield descendants once each, tracking already-seen `_id_` values across the
recursion.

**Parameters:**
- `visited_ids`: `set[uuid.UUID]` — The identifiers of nodes already yielded, shared across the whole walk.

**Returns:** `Iterator[SymbolicExpression]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `child._iter_descendants_`, `visited_ids.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1024 (SymbolicExpression._descendants_)`

#### `SymbolicExpression._subtree_contains_`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1058-L1077`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1058-L1077) (20 LOC)

```python
def _subtree_contains_(self, *, expression_type: type[SymbolicExpression]) -> bool
```

**Explanation:** Whether a subtree contains a node of some type is a structural fact that is constant for the
duration of an evaluation, so within an active evaluation the boolean answer is memoized on
the evaluation context to avoid re-walking the subtree on every evaluation step (this is a
hot path: every comparator evaluation checks for a `The` quantifier). Only the boolean is
cached, never an expression, so the cache cannot outlive-pin the tree or its domains.

**Parameters:**
- `expression_type`: `type[SymbolicExpression]`

**Returns:** `bool` — Whether this expression's subtree contains a descendant of the given type.

**Implementation Details:**
- Key calls: `self._compute_subtree_contains_`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolicExpression._compute_subtree_contains_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1079-L1088`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1079-L1088) (10 LOC)

```python
def _compute_subtree_contains_(self, *, expression_type: type[SymbolicExpression]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression_type`: `type[SymbolicExpression]`

**Returns:** `bool` — Whether this expression's subtree contains a descendant of the given type, computed by walking the subtree.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1070 (SymbolicExpression._subtree_contains_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1074 (SymbolicExpression._subtree_contains_)`

#### `SymbolicExpression._current_parent_in_context_stack_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1091-L1099`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1091-L1099) (9 LOC)

```python
@classmethod
def _current_parent_in_context_stack_(cls) -> SymbolicExpression | None
```

**Explanation:** making rule trees.

**Returns:** `SymbolicExpression | None` — The current parent symbolic expression in the enclosing context of the `with` statement. Used when

**Implementation Details:**
- Key calls: `cls._innermost_rule_tree_context_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:49 (Conclusion.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:270 (Refinement._get_current_context_condition)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:491 (Alternative._get_current_context_condition)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:542 (Next._get_current_context_condition)`

#### `SymbolicExpression._innermost_rule_tree_context_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1102-L1109`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1102-L1109) (8 LOC)

```python
@classmethod
def _innermost_rule_tree_context_(cls) -> RuleTreeContext | None
```

**Explanation:** Implementation defined in source.

**Returns:** `RuleTreeContext | None` — The context of the innermost enclosing `with` statement, or `None` outside any.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1096 (SymbolicExpression._current_parent_in_context_stack_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1139 (SymbolicExpression._rule_tree_context_)`

#### `SymbolicExpression._rule_tree_context_anchored_on_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1112-L1127`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1112-L1127) (16 LOC)

```python
@classmethod
def _rule_tree_context_anchored_on_(cls, *, condition: SymbolicExpression) -> RuleTreeContext | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition`: `SymbolicExpression` — The condition an edit is about to be made relative to.

**Returns:** `RuleTreeContext | None` — The context of the innermost enclosing `with` statement that anchors on the given condition, or `None` when no enclosing statement does.

**Implementation Details:**
- Key calls: `next`, `reversed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:132 (ConclusionSelector.insert_at)`

#### `SymbolicExpression._rule_tree_context_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1129-L1147`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1129-L1147) (19 LOC)

```python
def _rule_tree_context_(self) -> RuleTreeContext
```

**Explanation:** The enclosing block's own owning parent is the node a rule-tree edit just created
to hold this expression, so it is this expression's owning parent too whenever
this expression is the branch that edit introduced. Otherwise there is no asking
branch to speak of and the structural parent stands in.

**Returns:** `RuleTreeContext` — This expression paired with the parent edge the enclosing rule tree reaches it by.

**Implementation Details:**
- Key calls: `RuleTreeContext`, `self._has_parent_`, `self._innermost_rule_tree_context_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1196 (SymbolicExpression.__enter__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:582 (Query.__enter__)`

#### `SymbolicExpression._unique_variables_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1150-L1154`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1150-L1154) (5 LOC)

```python
@property
def _unique_variables_(self) -> set[Variable]
```

**Explanation:** Read-only property returning `make_set(self._all_variable_instances_)`.

**Returns:** `set[Variable]` — Set of unique variables in this symbolic expression.

**Implementation Details:**
- Key calls: `make_set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:106 (Comparator._optimize_operands_order_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:291 (ForAll.condition_unique_variable_ids)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:154 (references)`

#### `SymbolicExpression._all_variable_instances_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1157-L1165`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1157-L1165) (9 LOC)

```python
@property
def _all_variable_instances_(self) -> list[Variable]
```

**Explanation:** Get the leaf instances of the symbolic expression.

This is useful for accessing the leaves of the symbolic expression tree.

**Returns:** `list[Variable]` — Returns `[c for c in self._children_ if isinstance(c, Variable)]`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1154 (SymbolicExpression._unique_variables_)`

#### `SymbolicExpression._leaves_`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1168-L1177`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1168-L1177) (10 LOC)

```python
@property
def _leaves_(self) -> Iterator[SymbolicExpression]
```

**Explanation:** Get the leaf instances of the symbolic expression.

This is useful for accessing the leaves of the symbolic expression tree.

**Returns:** `Iterator[SymbolicExpression]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolicExpression._invert_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1179-L1185`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1179-L1185) (7 LOC)

```python
def _invert_(self)
```

**Explanation:** Invert the symbolic expression.

**Returns:** Returns `Not(_child_=self)`.

**Implementation Details:**
- Key calls: `Not`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.entity_query_language.operators.logical_quantifiers.ForAll._invert_`, `krrood.entity_query_language.query.query.Query._invert_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:294 (not_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:365 (ForAll._invert_)`

#### `SymbolicExpression.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1187-L1198`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1187-L1198) (12 LOC)

```python
def __enter__(self) -> Self
```

**Explanation:** Enter a context where this symbolic expression is the current parent symbolic
expression.

This updates the current parent symbolic expression, the context stack and
returns this expression.

**Returns:** `Self` — Returns `self`.

**Implementation Details:**
- Key calls: `SymbolicExpression._symbolic_expression_stack_.append`, `self._rule_tree_context_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.Query.__enter__`

#### `SymbolicExpression.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1200-L1204`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1200-L1204) (5 LOC)

```python
def __exit__(self, *args)
```

**Explanation:** Exit the context and remove this symbolic expression from the context stack.

**Parameters:**
- `*args`

**Implementation Details:**
- Key calls: `SymbolicExpression._symbolic_expression_stack_.pop`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolicExpression.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1206-L1207`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1206-L1207) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes the hash of a symbolic expression solely from its unique `uuid.UUID` (`hash(self._id_)`). Identity-by-UUID hashing allows expression nodes to be safely stored in sets and binding/cache dictionaries even though equality operators (`__eq__`, `__ne__`) are overloaded to build symbolic `Comparator` AST nodes.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.rules.conclusion.Conclusion.__hash__`

#### `SymbolicExpression.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1209-L1210`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1209-L1210) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns `self._name_` as the developer-facing string representation of a `SymbolicExpression`. Keeping `__repr__` delegated to `_name_` ensures tracebacks, interactive inspection, and query graph labels display concise domain-meaningful names instead of verbose dataclass dumps.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.operators.causal.Cause.__repr__`, `krrood.entity_query_language.operators.causal.Confounder.__repr__`

### Class `UnaryExpression`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1214-L1239`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1214-L1239) | **Bases:** `SymbolicExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 15 prod, 0 test

A unary expression is a symbolic expression that takes a single argument (i.e., has
a single child expression).

The results of the child expression are the inputs to this expression.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_child_` | `SymbolicExpression` | *(required)* | The child expression of this symbolic expression. |

#### `UnaryExpression.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1227-L1229`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1227-L1229) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Post-initialization hook for single-operand AST nodes that calls `super().__post_init__()` and registers `self._child_` via `self._update_children_(self._child_)[0]`. This automatically wraps raw Python constants into `Literal` nodes and wires parent-child DAG links.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._child_`
- Key calls: `self._update_children_`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`
- Overridden by: `krrood.entity_query_language.core.mapped_variable.MappedVariable.__post_init__`, `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments.__post_init__`, `krrood.entity_query_language.operators.aggregators.Aggregator.__post_init__`, `krrood.entity_query_language.operators.aggregators.CountRange.__post_init__`, `krrood.entity_query_language.operators.aggregators.EntityAggregator.__post_init__`, `krrood.entity_query_language.operators.arithmetic.UnaryArithmeticOperation.__post_init__`, `krrood.entity_query_language.operators.causal.CausesEffect.__post_init__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:509 (MappedVariable.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:72 (Aggregator.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:115 (UnaryArithmeticOperation.__post_init__)`

#### `UnaryExpression._replace_child_field_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1231-L1235`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1231-L1235) (5 LOC)

```python
def _replace_child_field_(self, *, old_child: SymbolicExpression, new_child: SymbolicExpression)
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`):** Replace every child field that holds *old_child* with *new_child*.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `old_child`: `SymbolicExpression` — The old child expression.
- `new_child`: `SymbolicExpression` — The new child expression.

**Implementation Details:**
- Mutates state: `self._child_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`
- Overridden by: `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments._replace_child_field_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1143 (CallWithExpressionArguments._replace_child_field_)`

#### `UnaryExpression._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1238-L1239`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1238-L1239) (2 LOC)

```python
@property
def _name_(self) -> str
```

**Explanation:** Read-only property returning `self.__class__.__name__`.

**Returns:** `str` — The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`
- Overridden by: `krrood.entity_query_language.core.mapped_variable.Attribute._name_`, `krrood.entity_query_language.core.mapped_variable.Index._name_`, `krrood.entity_query_language.core.mapped_variable.Call._name_`, `krrood.entity_query_language.operators.arithmetic.UnaryArithmeticOperation._name_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:342 (MultipleValuesAlongAccessPath.error_message)`, `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:378 (NoValueAlongAccessPath.error_message)`, `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:437 (ReadOnlyMapping.error_message)`

### Class `MultiArityExpression`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1243-L1271`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1243-L1271) | **Bases:** `SymbolicExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 3 prod, 0 test

A multi-arity expression is a symbolic expression that takes multiple arguments
(i.e., has multiple child expressions).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_operation_children_` | `tuple[SymbolicExpression, ...]` | `field(default_factory=tuple)` | The children expressions of this symbolic expression. |

#### `MultiArityExpression.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1254-L1256`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1254-L1256) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Post-initialization hook for multi-operand AST nodes that runs `super().__post_init__()` and registers every operand returned by `self._operation_children_` via `self.update_children(...)`. Ensures all operands are promoted to symbolic expressions and linked as children in the DAG.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.update_children`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`
- Overridden by: `krrood.entity_query_language.core.variable.InstantiatedVariable.__post_init__`, `krrood.entity_query_language.operators.concatenation.Concatenation.__post_init__`, `krrood.entity_query_language.query.query.Query.__post_init__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:479 (InstantiatedVariable.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py:48 (Concatenation.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:282 (Query.__post_init__)`

#### `MultiArityExpression._replace_child_field_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1258-L1264`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1258-L1264) (7 LOC)

```python
def _replace_child_field_(self, *, old_child: SymbolicExpression, new_child: SymbolicExpression)
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`):** Replace every child field that holds *old_child* with *new_child*.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `old_child`: `SymbolicExpression` — The old child expression.
- `new_child`: `SymbolicExpression` — The new child expression.

**Implementation Details:**
- Mutates state: `self._operation_children_`
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`
- Overridden by: `krrood.entity_query_language.core.variable.InstantiatedVariable._replace_child_field_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:541 (InstantiatedVariable._replace_child_field_)`

#### `MultiArityExpression.update_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1266-L1267`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1266-L1267) (2 LOC)

```python
def update_children(self, *children: SymbolicExpression) -> None
```

**Explanation:** Normalizes and registers a variadic list of operand `*children` for a multi-arity expression node by delegating to `self._update_children_(*children)` and storing the returned tuple in `self._operation_children_`. Raw Python literals among the operands are promoted to `Literal` nodes and wired into the expression DAG's parent-child pointers.

**Parameters:**
- `*children`: `SymbolicExpression`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._operation_children_`
- Key calls: `self._update_children_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1256 (MultiArityExpression.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:674 (Query._rewire_data_source_chain_)`

#### `MultiArityExpression._name_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1270-L1271`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1270-L1271) (2 LOC)

```python
@property
def _name_(self) -> str
```

**Explanation:** Read-only property returning `self.__class__.__name__`.

**Returns:** `str` — The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`
- Overridden by: `krrood.entity_query_language.core.variable.InstantiatedVariable._name_`, `krrood.entity_query_language.query.operations.GroupedBy._name_`, `krrood.entity_query_language.query.query.Query._name_`

### Class `BinaryExpression`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1275-L1364`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1275-L1364) | **Bases:** `SymbolicExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 16 prod, 0 test

A base class for binary operators that can be used to combine symbolic expressions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `left` | `SymbolicExpression` | *(required)* | The left operand of the binary operator. |
| `right` | `SymbolicExpression` | *(required)* | The right operand of the binary operator. |

#### `BinaryExpression.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1290-L1292`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1290-L1292) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook for two-operand AST nodes that invokes `super().__post_init__()` and passes `(self.left, self.right)` through `self._update_children_`. Unpacks the normalized operands back onto `self.left` and `self.right`, promoting plain constants to `Literal` instances and establishing parent-child links.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._update_children_`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`
- Overridden by: `krrood.entity_query_language.operators.arithmetic.ArithmeticOperation.__post_init__`, `krrood.entity_query_language.operators.logical_quantifiers.QuantifiedConditional.__post_init__`, `krrood.entity_query_language.rules.conclusion.Conclusion.__post_init__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:59 (ArithmeticOperation.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:47 (Conclusion.__post_init__)`

#### `BinaryExpression._replace_child_field_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1294-L1300`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1294-L1300) (7 LOC)

```python
def _replace_child_field_(self, *, old_child: SymbolicExpression, new_child: SymbolicExpression)
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`):** Replace every child field that holds *old_child* with *new_child*.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `old_child`: `SymbolicExpression` — The old child expression.
- `new_child`: `SymbolicExpression` — The new child expression.

**Implementation Details:**
- Mutates state: `self.left`, `self.right`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`

#### `BinaryExpression._is_equality_literal_comparator_or_conjunction_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1302-L1326`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1302-L1326) (25 LOC)

```python
def _is_equality_literal_comparator_or_conjunction_(self) -> bool
```

**Explanation:** Recursively tests whether a `BinaryExpression` is either a single equality comparison against a literal (`_is_equality_literal_comparator_()`) or an `AND` conjunction composed exclusively of such equality literal comparators. It lazily imports `AND` locally to avoid a circular import between `base_expressions` and `core_logical_operators`, returning `False` immediately if either child of an `AND` is not a qualifying `BinaryExpression`. Used by RDR/rule analysis and optimization passes to identify simple conjunctive equality guards.

**Contract (Docstring):** Callers on an expression that might not be a `BinaryExpression` at all
(a bare variable, a `....operators.core_logical_operators.Not`, ...)
must check `isinstance(expression, BinaryExpression)` themselves first --
this method only handles the two binary-expression shapes it is defined for.

**Returns:** `bool` — Whether this expression is an equality literal comparator (see `_is_equality_literal_comparator_`), or several such comparators combined with `krrood.entity_query_language.operators.core_logical_operators.AND`.

**Implementation Details:**
- Key calls: `self._is_equality_literal_comparator_`, `isinstance`, `operand._is_equality_literal_comparator_or_conjunction_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:125 (CausesEffect.__post_init__)`

#### `BinaryExpression._is_equality_literal_comparator_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1328-L1344`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1328-L1344) (17 LOC)

```python
def _is_equality_literal_comparator_(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether this expression is exactly `attribute == value` for a single concrete value -- the shape a causal effect condition requires: you can ask what causes an attribute to equal a value, not what causes it to satisfy an inequality, to be left unconstrained (`Ellipsis`), or to fall within a set of values (a list/set/tuple), since a set membership is not a single point intervention.

**Implementation Details:**
- Key calls: `isinstance`, `self._is_literal_comparator_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1326 (BinaryExpression._is_equality_literal_comparator_or_conjunction_)`

#### `BinaryExpression._is_literal_comparator_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1346-L1364`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1346-L1364) (19 LOC)

```python
def _is_literal_comparator_(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether this expression compares a mapped variable against a literal (e.g. `attribute == value`), as opposed to, for example, a comparison between two attributes.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1337 (BinaryExpression._is_equality_literal_comparator_)`

### Class `TruthValuedExpression`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1368-L1387`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1368-L1387) | **Bases:** `SymbolicExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 6 prod, 0 test

An expression whose own binding is the truth of an operation rather than a value a
caller can select.

Truth and value share one binding per expression, so an expression that concludes a
truth (a logical operator, a quantifier, a rule-tree selector) has no separate value
to report, and one that produces a value (a variable, an aggregator, a query) makes
no truth claim of its own outside a condition.

#### `TruthValuedExpression._process_result_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1379-L1387`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1379-L1387) (9 LOC)

```python
def _process_result_(self, *, result: OperationResult) -> UnificationDict
```

**Explanation:** Map the result to the bindings it carries.

**Parameters:**
- `result`: `OperationResult` — The result to be mapped.

**Returns:** `UnificationDict` — Every binding of *result*, since this expression's own binding holds a truth value rather than a selectable one.

**Implementation Details:**
- Key calls: `self._unification_of_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._process_result_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._process_result_`

### Class `TruthValueOperator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1391-L1423`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1391-L1423) | **Bases:** `SymbolicExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 10 prod, 0 test

An abstract superclass for operators that work with truth values of operations, thus
requiring its children expressions to update their truth value when yielding
results.

#### `TruthValueOperator._evaluate_child_as_condition_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1398-L1423`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1398-L1423) (26 LOC)

```python
def _evaluate_child_as_condition_(self, *, child: SymbolicExpression, sources: OperationResult | None) -> Iterator[OperationResult]
```

**Explanation:** Evaluates a `child` expression in a boolean condition context while coordinating with active evaluation observers. When an `EvaluationContext` is active, it registers `child._id_` in `evaluation_context.truth_value_operator_children`, then iterates over `child._evaluate_(sources=sources)`. Whenever a yielded `OperationResult` has a bound value (`result.has_value`), it re-emits `result._as_fresh_observation_()` so explanation and satisfaction observers record this truth-value check independently rather than inheriting a nested evaluation's record.

**Contract (Docstring):** Evaluate `child` in a truth-value context.

A child that bound a value is re-emitted as a result of its own, so that this
evaluation is observed as a fresh one: the observers that record which
expressions were evaluated and which conditions were satisfied fill those in only
where they are still unset, and would otherwise carry a nested evaluation's
record outwards.

**Parameters:**
- `child`: `SymbolicExpression` — The child expression to evaluate in a truth-value context.
- `sources`: `OperationResult | None` — The current OperationResult carrying bindings, or None.

**Returns:** `Iterator[OperationResult]` — An iterator of the child's results.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `child._evaluate_`, `result._as_fresh_observation_`, `evaluation_context.truth_value_operator_children.record`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (16 sites) (cross-pkg: 0, intra-pkg: 16, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/causal.py:134 (CausesEffect._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:61 (Not._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:88 (LogicalBinaryOperator.evaluate_right)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:111 (AND._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:150 (OR._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:344 (ForAll.get_all_candidate_solutions)` (+10 more)

### Class `DerivedExpression`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1427-L1446`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1427-L1446) | **Bases:** `SymbolicExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 1 prod, 0 test

A symbolic expression that has its results derived from another symbolic expression,
and thus it's value is the value of the child expression.

For example, filter expressions just filter the results of their children but they
do not produce a new value of their own, thus they do not have a binding that
belongs to them specifically in the result bindings dictionary.

#### `DerivedExpression._original_expression_`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1439-L1443`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1439-L1443) (5 LOC)

```python
@property
@abstractmethod
def _original_expression_(self) -> SymbolicExpression
```

**Explanation:** The original expression from which this expression is derived.

**Returns:** `SymbolicExpression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.base_expressions.Filter._original_expression_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1446 (DerivedExpression._process_result_)`

#### `DerivedExpression._process_result_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1445-L1446`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1445-L1446) (2 LOC)

```python
def _process_result_(self, *, result: OperationResult) -> Any
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._process_result_`):** Map the result to the correct output data structure for user usage.

It defaults to returning the bindings as a dictionary mapping variable objects
to their values.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `result`: `OperationResult` — The result to be mapped.

**Returns:** `Any` — The mapped result.

**Implementation Details:**
- Key calls: `self._original_expression_._process_result_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._process_result_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._process_result_`

### Class `Filter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1450-L1472`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1450-L1472) | **Bases:** `DerivedExpression`, `TruthValueOperator`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 9 prod, 0 test

Data source that evaluates the truth value for each data point according to a
condition expression and filters out the data points that do not satisfy the
condition.

#### `Filter._original_expression_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1458-L1459`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1458-L1459) (2 LOC)

```python
@property
def _original_expression_(self) -> SymbolicExpression
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.DerivedExpression._original_expression_`):** The original expression from which this expression is derived.

Read-only property returning `self.condition`.

**Returns:** `SymbolicExpression` — Returns `self.condition`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.DerivedExpression._original_expression_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.DerivedExpression._original_expression_`

#### `Filter.condition`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1463-L1468`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1463-L1468) (6 LOC)

```python
@property
@abstractmethod
def condition(self) -> SymbolicExpression
```

**Explanation:** The conditions expression that generates the valid bindings that satisfy the
constraints.

**Returns:** `SymbolicExpression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Overridden by: `krrood.entity_query_language.query.operations.Where.condition`, `krrood.entity_query_language.query.operations.Having.condition`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1459 (Filter._original_expression_)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:702 (FilterRule.build)`

#### `Filter._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1471-L1472`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1471-L1472) (2 LOC)

```python
@property
def _name_(self)
```

**Explanation:** Read-only property returning `self.__class__.__name__`.

**Returns:** The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:286 (GroupedBy._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:215 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:200 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:198 (QueryGraph.get_expression_name)`

### Class `OperationResult`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1476-L1627`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1476-L1627) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 12 test

A data structure that carries information about the result of an operation in EQL.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bindings` | `Bindings` | *(required)* | The bindings resulting from the operation, mapping variable IDs to their values. |
| `operand` | `SymbolicExpression \| None` | `None` | The operand that produced the result. |
| `previous_operation_result` | `OperationResult \| None` | `None` | The result of the operation that was evaluated before this one. |
| `satisfied_condition_ids` | `OrderedSet[UUID] \| None` | `None` | A set of UUIDs of condition expressions in the condition tree that were satisfied (truth value = True) during this evaluation. Populated at the conditions root after all conditions have been evaluated. Only set when the overall condition result is True. |
| `evaluated_expression_ids` | `OrderedSet[UUID] \| None` | `None` | A snapshot of the cumulative set of expression IDs evaluated so far during this evaluation pass, populated by the `krrood.entity_query_language.evaluation.EvaluationTracker` observer.  Unlike `satisfied_condition_ids`, this is populated on every yielded result, not only at the conditions root. |
| `_is_false_` | `bool \| None` | `field(default=None, init=False, repr=False)` | The truth read from the operand, once it has been read. See `is_false`. |

#### `OperationResult.result_chain`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1519-L1531`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1519-L1531) (13 LOC)

```python
@property
def result_chain(self) -> list[OperationResult]
```

**Explanation:** Read-only property returning `chain[::-1]`.

**Returns:** `list[OperationResult]` — The results this one was derived from, earliest first, ending with this one.

**Implementation Details:**
- Key calls: `id`, `seen.add`, `chain.append`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1539 (OperationResult.all_bindings)`

#### `OperationResult.all_bindings`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1534-L1541`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1534-L1541) (8 LOC)

```python
@property
def all_bindings(self) -> Bindings
```

**Explanation:** Read-only property returning `combined`.

**Returns:** `Bindings` — All the bindings from all the evaluated operations until this one, including this one.

**Implementation Details:**
- Key calls: `combined.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 29)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:384 (InferenceExplanation.get_satisfied_conditions_and_their_bindings)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:537 (InferenceExplanation.get_values_of_variable_nodes_of_given_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:536 (InferenceExplanation.get_values_of_variable_nodes_of_given_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:90 (Ordering._sort_key_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:86 (Ordering._sort_key_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:83 (Ordering._sort_key_)`
- Test references: `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:59 (test_inner_var_reachable_without_intermediate_query)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:55 (test_inner_var_reachable_without_intermediate_query)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:100 (test_inner_var_reachable_through_query_wrapper_after_fix)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:97 (test_inner_var_reachable_through_query_wrapper_after_fix)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:94 (test_inner_var_reachable_through_query_wrapper_after_fix)` (+24 more)

#### `OperationResult.has_value`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1544-L1545`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1544-L1545) (2 LOC)

```python
@property
def has_value(self) -> bool
```

**Explanation:** Boolean property that returns `True` when this `OperationResult` is associated with a concrete `operand` (`self.operand is not None`) and that operand's `_id_` is present in `self.bindings`. Used by condition evaluators and truth-value operators to distinguish results carrying a bound operand value from pure binding-propagation frames.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:317 (EntityAggregator.get_aggregation_result_from_child_result)`

#### `OperationResult._as_fresh_observation_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1547-L1561`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1547-L1561) (15 LOC)

```python
def _as_fresh_observation_(self) -> OperationResult
```

**Explanation:** The same operand and bindings, so the truth already read from them carries over
rather than being read again, while the records the observers fill in start
empty — this evaluation is a new one to them.

**Returns:** `OperationResult` — An equivalent result that no observer has recorded anything on yet.

**Implementation Details:**
- Key calls: `OperationResult`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1421 (TruthValueOperator._evaluate_child_as_condition_)`
- Test references: `test/krrood_test/test_eql/test_core/test_operation_result_truth.py:251 (test_a_fresh_observation_keeps_the_truth_already_read)`

#### `OperationResult.is_false`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1564-L1584`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1564-L1584) (21 LOC)

```python
@property
def is_false(self) -> bool
```

**Explanation:** Whether the operation was not satisfied, as read by the operand that produced
this result.

Read from the operand once and kept, since a bound value's truth can be
arbitrarily expensive to obtain — a predicate reads as its own truth, and
evaluating one runs whatever that predicate does — while truth is read many
times over a single result as it flows through the operators that filter on it.

> **Note:** The operand answers this rather than the result reading its binding
    itself, because what a binding says about truth depends on what the
    expression records there: a truth for an operator, a value whose truthiness
    is its truth in a condition for a variable, and a selection saying nothing
    at all for a query.

**Returns:** `bool` — Returns `self._is_false_`.

**Implementation Details:**
- Mutates state: `self._is_false_`
- Key calls: `self.operand._result_is_false_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 9, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:736 (SymbolicExpression._results_with_conclusion_variables_bound_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1588 (OperationResult.is_true)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:258 (Refinement.get_operation_result_and_clear_conclusion)`
- Test references: `test/krrood_test/test_eql/test_core/test_operation_result_truth.py:235 (test_a_result_reads_the_truth_of_its_binding_once)`, `test/krrood_test/test_eql/test_core/test_rules.py:961 (test_conclusions_fire_without_an_active_evaluation_context)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:209 (TestTrinaryPredicates)`

#### `OperationResult.is_true`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1587-L1588`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1587-L1588) (2 LOC)

```python
@property
def is_true(self) -> bool
```

**Explanation:** Boolean property computing the logical truth value of an `OperationResult` as `not self.is_false`. Delegates to the lazy `is_false` property (which may evaluate bound predicates on demand), serving as the canonical truth check throughout filters, logical connectives, and rule conclusions.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 16, tests: 13)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:778 (SymbolicExpression._evaluate_conclusions_and_update_bindings_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1624 (OperationResult.__eq__)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:259 (Refinement.get_operation_result_and_clear_conclusion)`
- Test references: `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:50 (test_inner_var_reachable_without_intermediate_query)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:89 (test_inner_var_reachable_through_query_wrapper_after_fix)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:125 (test_slim_query_binding_and_deep_binding_after_fix)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:160 (test_deep_all_bindings_now_works)`, `test/krrood_test/test_eql/test_core/test_operation_result_truth.py:39 (truth_values)` (+8 more)

#### `OperationResult.value`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1591-L1600`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1591-L1600) (10 LOC)

```python
@property
def value(self) -> Any
```

**Explanation:** The value of the operation result, retrieved from the bindings using the
operand's ID.

**Returns:** `Any` — Returns `self.operand._process_result_(result=self)`.

**Implementation Details:**
- Key calls: `self.operand._process_result_`, `ValueError`
- Raises: `Exception` (KeyError if the operand is not found in the bindings.); `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 306, tests: 319)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:179 (Count._apply_aggregation_function_and_get_bindings_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:177 (Count._apply_aggregation_function_and_get_bindings_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:238 (CountRange._apply_aggregation_function_and_get_bindings_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:317 (EntityAggregator.get_aggregation_result_from_child_result)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:320 (EntityAggregator.get_aggregation_result_from_child_result)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1159 (test_gcs_navigation_needs_a_floor_below_the_robot)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:705 (test_a_step_gives_up_after_as_many_candidates_as_the_context_allows)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:755 (test_a_step_that_runs_out_of_candidates_below_its_limit_says_it_is_empty)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1704 (test_a_failed_statement_out_of_candidates_fails_its_parallel)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1705 (test_a_failed_statement_out_of_candidates_fails_its_parallel)` (+314 more)

#### `OperationResult.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1602-L1603`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1602-L1603) (2 LOC)

```python
def __contains__(self, item)
```

**Explanation:** Implements membership testing (`key in result`) by checking `item in self.bindings`. Allows evaluators and operators to test whether a symbolic expression's UUID has already been bound in the current result frame.

**Parameters:**
- `item`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `OperationResult.__getitem__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1605-L1606`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1605-L1606) (2 LOC)

```python
def __getitem__(self, item)
```

**Explanation:** Implements subscript lookup (`result[key]`) by returning `self.bindings[item]`. Provides concise dictionary-like read access to bound runtime values keyed by expression UUID during evaluation.

**Parameters:**
- `item`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1655 (UnificationDict.__getitem__)`

#### `OperationResult.__setitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1608-L1609`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1608-L1609) (2 LOC)

```python
def __setitem__(self, key, value)
```

**Explanation:** Implements subscript assignment (`result[key] = value`) by mutating `self.bindings[key] = value`. Used by operators and conclusions to attach newly computed or unified values into the current evaluation result.

**Parameters:**
- `key`
- `value`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `OperationResult.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1611-L1616`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1611-L1616) (6 LOC)

```python
def update(self, *, other: Bindings | OperationResult)
```

**Explanation:** Merges bindings from either another `OperationResult` (`other.bindings`) or a raw `Bindings` mapping into `self.bindings` in place and returns `self` for chaining. Supports combining bindings produced across joined subexpressions or conclusions.

**Parameters:**
- `other`: `Bindings | OperationResult`

**Implementation Details:**
- Key calls: `isinstance`, `self.bindings.update`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `OperationResult.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1618-L1619`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1618-L1619) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes an `OperationResult` by its Python object identity (`id(self)`). Identity hashing makes mutable `OperationResult` objects (holding dict `bindings`) usable as keys in internal tracking sets and caches during a single evaluation.

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `OperationResult.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1621-L1627`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1621-L1627) (7 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `OperationResult` instances for structural value equality across `bindings`, `is_true`, `operand`, and `previous_operation_result`. Used in tests and result verification to confirm identical binding states, truth values, and provenance chains.

**Parameters:**
- `other`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ProbabilisticOperationResult`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1631-L1639`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1631-L1639) | **Bases:** `Role[OperationResult]` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 5 prod, 2 test

An operation result whose bindings a probabilistic model assigns a likelihood to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `log_likelihood` | `float` | *(required)* | The natural logarithm of the likelihood of the bindings under the model. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnificationDict`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1642-L1659`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1642-L1659) | **Bases:** `UserDict` | **Class references:** 7 prod, 3 test

A dictionary which maps all expressions that are on a single variable to the
original variable id.

#### `UnificationDict.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1648-L1655`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1648-L1655) (8 LOC)

```python
def __getitem__(self, key: Selectable[T]) -> T
```

**Explanation:** Retrieves an element or slice by key/index.

**Parameters:**
- `key`: `Selectable[T]` — The expression whose bound value to read, or something standing for one - a match, which is read as the query it selects.

**Returns:** `T` — The value bound to that expression in this row.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__getitem__`, `super`, `SymbolicExpression._as_operand_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `UnificationDict._id_expression_map_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1658-L1659`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1658-L1659) (2 LOC)

```python
@cached_property
def _id_expression_map_(self) -> dict[uuid.UUID, Selectable[T]]
```

**Explanation:** Cached property on `UnificationDict` that builds a lookup mapping `{key._id_: key}` from expression UUIDs to the `Selectable` keys stored in `self.data`. Enables O(1) resolution from UUID-keyed binding tables back to the symbolic expressions requested in `set_of(...)` multi-variable queries.

**Returns:** `dict[uuid.UUID, Selectable[T]]`

**Implementation Details:**
- Key calls: `self.data.keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1654 (UnificationDict.__getitem__)`

### Class `Selectable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1663-L1724`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1663-L1724) | **Bases:** `SymbolicExpression`, `Generic[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 50 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_var_` | `Selectable[T]` | `field(init=False, default=None)` | A variable that is used if the child class to this class want to provide a variable to be tracked other than itself, this is specially useful for child classes that holds a variable instead of being a variable and want to delegate the variable behaviour to the variable it has instead.  For example, this is the case for queries and derived references that operate on a single selected variable. |
| `_type_` | `type[T]` | `field(init=False, default=None)` | The type of the selectable. |

#### `Selectable.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1680-L1683`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1680-L1683) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Post-initialization hook for selectable expressions (`Variable`, `MappedVariable`, `Query`, etc.) that calls `super().__post_init__()` and populates `self._type_` from the computed fallback property `self._type__` whenever `_type_` was not explicitly supplied.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._type_`
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`
- Overridden by: `krrood.entity_query_language.core.mapped_variable.MappedVariable.__post_init__`, `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments.__post_init__`, `krrood.entity_query_language.core.variable.CanHaveDomainSource.__post_init__`, `krrood.entity_query_language.core.variable.Variable.__post_init__`, `krrood.entity_query_language.core.variable.Literal.__post_init__`, `krrood.entity_query_language.core.variable.InstantiatedVariable.__post_init__`, `krrood.entity_query_language.operators.aggregators.Aggregator.__post_init__`, `krrood.entity_query_language.operators.aggregators.CountRange.__post_init__` (+6 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:257 (CanHaveDomainSource.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py:60 (CaseWhen.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:285 (Query.__post_init__)`

#### `Selectable._build_operation_result_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1685-L1701`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1685-L1701) (17 LOC)

```python
def _build_operation_result_(self, *, bindings: Bindings, child_result: OperationResult | None=None) -> OperationResult
```

**Explanation:** Build an OperationResult instance for this binding.

**Parameters:**
- `bindings`: `Bindings` — The bindings of the result, already carrying this expression's own value.
- `child_result`: `OperationResult | None` = `None` — The result of the child operation, if any.

**Returns:** `OperationResult` — The OperationResult instance.

**Implementation Details:**
- Key calls: `OperationResult`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:532 (MappedVariable._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1116 (CallWithExpressionArguments._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:333 (Variable._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:532 (InstantiatedVariable._instantiate_using_child_variables_and_yield_results_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:91 (ArithmeticOperation._operation_result_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:126 (UnaryArithmeticOperation._evaluate__)`

#### `Selectable._type__`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1704-L1709`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1704-L1709) (6 LOC)

```python
@cached_property
def _type__(self)
```

**Explanation:** Cached property inferring the default Python type of a `Selectable` by inspecting `self._var_._type_` whenever `self._var_` is a distinct underlying variable (`self._var_ is not None and self._var_ is not self`), returning `None` otherwise.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.Entity._type__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1683 (Selectable.__post_init__)`

#### `Selectable._process_result_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1711-L1718`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1711-L1718) (8 LOC)

```python
def _process_result_(self, *, result: OperationResult) -> T
```

**Explanation:** Map the result to the correct output data structure for user usage.

**Parameters:**
- `result`: `OperationResult` — The result to be mapped.

**Returns:** `T` — The mapped result.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._process_result_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:88 (ArithmeticOperation._operation_result_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:87 (ArithmeticOperation._operation_result_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:139 (UnaryArithmeticOperation._operation_value_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:80 (Comparator.get_operation_result)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:79 (Comparator.get_operation_result)`

#### `Selectable._name_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1721-L1724`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py#L1721-L1724) (4 LOC)

```python
@cached_property
def _name_(self)
```

**Explanation:** Implementation defined in source.

**Returns:** The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 4, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`
- Overridden by: `krrood.entity_query_language.core.mapped_variable.Attribute._name_`, `krrood.entity_query_language.core.mapped_variable.Index._name_`, `krrood.entity_query_language.core.mapped_variable.Call._name_`, `krrood.entity_query_language.core.variable.Variable._name_`, `krrood.entity_query_language.core.variable.Literal._name_`, `krrood.entity_query_language.core.variable.InstantiatedVariable._name_`, `krrood.entity_query_language.operators.arithmetic.ArithmeticOperation._name_`, `krrood.entity_query_language.operators.arithmetic.UnaryArithmeticOperation._name_` (+2 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:834 (Attribute._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:893 (Index._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:966 (Call._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:68 (ArithmeticOperation._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:119 (UnaryArithmeticOperation._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:97 (Conclusion._name_)`
