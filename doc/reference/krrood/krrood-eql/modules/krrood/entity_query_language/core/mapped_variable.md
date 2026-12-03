[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.core.mapped_variable`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py) (1171 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 14 classes, 1 top-level functions, 89 total functions/methods (88 active, 0 test-only, 1 unreferenced)

## Overview

Implements symbolic operator overloading and domain mapping chains (1,171 LOC): `HasSymbolicOperations` (overloading `.attr`, `[key]`, `(...)`, comparisons `==`/`!=`/`<`/`<=`/`>`/`>=`, and all binary/reflected/unary arithmetic operators), `DomainFieldsOverrideExpressionMembers` (so domain fields shadow EQL methods cleanly), `CanBehaveLikeAVariable`, and the `MappedVariable` family (`Attribute`, `IndexByValue`, `IndexByExpression`, `CallWithValueArguments`, `CallWithExpressionArguments`) with per-parent caching, chain re-rooting (`_reroot_on_`), and `GroundTermExpression` integration.

> **Module docstring:** This module provides mechanisms for mapping symbolic expressions to object domains.

It contains classes for attribute access, indexing, and function calls on symbolic
expressions.

## Contents

- **Top-Level Functions:** [`attribute_names_for_completion`](#attribute_names_for_completion)
- **Classes:** [`HasSymbolicOperations`](#class-hassymbolicoperations) (30 methods), [`ExpressionMemberOrDomainField`](#class-expressionmemberordomainfield) (1 methods), [`DomainFieldsOverrideExpressionMembers`](#class-domainfieldsoverrideexpressionmembers) (1 methods), [`CanBehaveLikeAVariable`](#class-canbehavelikeavariable) (4 methods), [`MappedVariable`](#class-mappedvariable) (16 methods), [`SingleValueMapping`](#class-singlevaluemapping) (3 methods), [`Attribute`](#class-attribute) (9 methods), [`Index`](#class-index) (2 methods), [`IndexByValue`](#class-indexbyvalue) (3 methods), [`IndexByExpression`](#class-indexbyexpression) (4 methods), [`Call`](#class-call) (2 methods), [`CallWithValueArguments`](#class-callwithvaluearguments) (2 methods), [`CallWithExpressionArguments`](#class-callwithexpressionarguments) (11 methods), [`MappedVariableCacheItem`](#class-mappedvariablecacheitem) (0 methods)

## Top-Level Functions

### `attribute_names_for_completion`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L75-L94`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L75-L94) (20 LOC)

```python
def attribute_names_for_completion(type_: Any) -> set[str]
```

**Explanation:** Collect the non-dunder attribute and annotation names of a type, for interactive
completion on expressions that stand for a value of that type.

**Parameters:**
- `type_`: `Any` — The value type whose attribute names to collect; anything that is not a class yields no names.

**Returns:** `set[str]` — The collected names.

**Implementation Details:**
- Key calls: `names.update`, `getattr(klass, '__annotations__', {}).keys`, `getattr`, `dir`, `name.startswith`, `name.endswith`, `isinstance`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:175 (HasSymbolicOperations.__dir__)`

## Classes

### Class `HasSymbolicOperations`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L97-L336`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L97-L336) | **Bases:** `Operand`, `Generic[T]`, `ABC` | **Class references:** 11 prod, 3 test

Something that stands for a value of type `T`, on which every operation builds a
symbolic expression instead of computing an answer: reading an attribute, indexing,
calling, comparing and arithmetic.

Implementations differ only in *which* expression the operation is built on, which
they report as `_symbolic_expression_`: an expression that is itself a variable
reports itself, while something that merely stands for one - a match, whose lowered
query carries its pattern - reports that expression. The operations themselves are
written once, here.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_type_` | `type[T] \| None` | *(required)* | The type of the value this stands for, whose attributes and operations are offered. |
| `_id_` | `uuid.UUID` | *(required)* | The identity this is hashed by, since comparing two of these builds a `krrood.entity_query_language.operators.comparator.Comparator` rather than answering whether they are the same. |

#### `HasSymbolicOperations._symbolic_expression_`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L130-L134`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L130-L134) (5 LOC)

```python
@property
@abstractmethod
def _symbolic_expression_(self) -> CanBehaveLikeAVariable[T]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `CanBehaveLikeAVariable[T]` — The expression every symbolic operation on this is built on.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 0, tests: 22)
- Overrides: `krrood.entity_query_language.core.base_expressions.Operand._symbolic_expression_`
- Overridden by: `krrood.entity_query_language.core.mapped_variable.CanBehaveLikeAVariable._symbolic_expression_`, `krrood.entity_query_language.query.match.Match._symbolic_expression_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:162 (HasSymbolicOperations.__getattr__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:182 (HasSymbolicOperations.__getitem__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:198 (HasSymbolicOperations.__call__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:204 (HasSymbolicOperations.__eq__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:209 (HasSymbolicOperations.__ne__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:214 (HasSymbolicOperations.__lt__)` (+6 more)
- Test references: `test/krrood_test/test_eql/test_match.py:182 (test_attribute_access_is_an_attribute_of_the_query_the_match_stands_for)`, `test/krrood_test/test_eql/test_match.py:207 (test_name_attribute_of_matched_class_is_symbolic)`, `test/krrood_test/test_eql/test_match.py:639 (test_names_that_became_match_internals_are_symbolic_attributes)`, `test/krrood_test/test_eql/test_match.py:640 (test_names_that_became_match_internals_are_symbolic_attributes)`, `test/krrood_test/test_eql/test_match.py:641 (test_names_that_became_match_internals_are_symbolic_attributes)` (+17 more)

#### `HasSymbolicOperations._is_own_name_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L136-L144`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L136-L144) (9 LOC)

```python
def _is_own_name_(self, *, name: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — A name that this does not define.

**Returns:** `bool` — Whether the name belongs to this object's own machinery rather than to the value type, making a missing one a genuine `AttributeError`. An expression that is itself a variable claims no such names, since the value type may define any of them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.match.Match._is_own_name_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:160 (HasSymbolicOperations.__getattr__)`

#### `HasSymbolicOperations.__getattr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L146-L164`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L146-L164) (19 LOC)

```python
def __getattr__(self, name: str) -> Attribute[T]
```

**Explanation:** Read a name that is not this object's own as an attribute of the value type.

Dunder names are never symbolic: mapping them would let `copy`, `pickle` and
anything else probing optional dunder hooks recurse into endless expression
creation, and would blur the language's semantics - access a dunder-named member
symbolically through a `symbolic_function` instead.
`krrood.entity_query_language.exceptions.SymbolicDunderAccessError` is an
`AttributeError` so that such probing still reads it as a missing
attribute.

**Parameters:**
- `name`: `str`

**Returns:** `Attribute[T]` — Returns `self._symbolic_expression_._get_mapped_variable_(type_=Attribute, _attribute_name_=name)`.

**Implementation Details:**
- Key calls: `self._symbolic_expression_._get_mapped_variable_`, `self._is_own_name_`, `AttributeError`, `name.startswith`, `name.endswith`, `SymbolicDunderAccessError`
- Raises: `AttributeError`; `SymbolicDunderAccessError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__dir__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L166-L176`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L166-L176) (11 LOC)

```python
def __dir__(self) -> list[str]
```

**Explanation:** Surface the value type's attributes for interactive completion.

`__getattr__` already makes every public name a valid symbolic attribute,
but completion engines list `__dir__` only - which would otherwise show
just this object's own members.

**Returns:** `list[str]` — Returns `sorted(names)`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `sorted`, `names.update`, `attribute_names_for_completion`, `set`, `super().__dir__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__getitem__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L178-L184`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L178-L184) (7 LOC)

```python
def __getitem__(self, key: Any) -> Index[T]
```

**Explanation:** Overloads Python indexing (`expr[key]`) on symbolic expressions to construct a mapped variable node rather than evaluating immediately. Chooses `IndexByExpression` when `key` is itself a `SymbolicExpression` or `IndexByValue` for concrete keys/slices, and delegates creation and per-parent caching to `self._symbolic_expression_._get_mapped_variable_(type_=indexing, _key_=key)`.

**Parameters:**
- `key`: `Any`

**Returns:** `Index[T]`

**Implementation Details:**
- Key calls: `self._symbolic_expression_._get_mapped_variable_`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.SetOf.__getitem__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1117 (SetOf.__getitem__)`

#### `HasSymbolicOperations.__call__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L186-L200`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L186-L200) (15 LOC)

```python
def __call__(self, *args, **kwargs) -> Call[T]
```

**Explanation:** Call the value with the given arguments, which reach the call as their values
where they are expressions.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** `Call[T]` — Returns `self._symbolic_expression_._get_mapped_variable_(type_=call_type, _arguments_=CallArguments(positional=args, keyword=kwargs))`.

**Implementation Details:**
- Key calls: `self._symbolic_expression_._get_mapped_variable_`, `CallArguments`, `any`, `isinstance`, `kwargs.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.match.Match.__call__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:338 (Match.__call__)`

#### `HasSymbolicOperations.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L202-L205`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L202-L205) (4 LOC)

```python
def __eq__(self, other) -> Comparator
```

**Explanation:** Overloads Python `==` on symbolic expressions to build a `Comparator` AST node pairing `self._symbolic_expression_` and `other` with `operator.eq`. Because `==` produces a symbolic predicate instead of a boolean, identity/hashing relies on `__hash__` over `_id_`.

**Parameters:**
- `other`

**Returns:** `Comparator`

**Implementation Details:**
- Key calls: `Comparator`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__ne__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L207-L210`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L207-L210) (4 LOC)

```python
def __ne__(self, other) -> Comparator
```

**Explanation:** Overloads Python `!=` on symbolic expressions to construct a `Comparator` node with `left=self._symbolic_expression_`, `right=other`, and `operation=operator.ne`, deferring inequality testing until query evaluation.

**Parameters:**
- `other`

**Returns:** `Comparator`

**Implementation Details:**
- Key calls: `Comparator`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L212-L215`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L212-L215) (4 LOC)

```python
def __lt__(self, other) -> Comparator
```

**Explanation:** Overloads Python `<` on symbolic expressions to construct a `Comparator` AST node with `operation=operator.lt`, enabling declarative range filters inside `where(...)` clauses.

**Parameters:**
- `other`

**Returns:** `Comparator`

**Implementation Details:**
- Key calls: `Comparator`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__le__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L217-L220`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L217-L220) (4 LOC)

```python
def __le__(self, other) -> Comparator
```

**Explanation:** Overloads Python `<=` on symbolic expressions to construct a `Comparator` AST node with `operation=operator.le`, supporting inclusive upper-bound constraints in EQL queries.

**Parameters:**
- `other`

**Returns:** `Comparator`

**Implementation Details:**
- Key calls: `Comparator`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__gt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L222-L225`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L222-L225) (4 LOC)

```python
def __gt__(self, other) -> Comparator
```

**Explanation:** Overloads Python `>` on symbolic expressions to construct a `Comparator` AST node with `operation=operator.gt`, enabling lower-bound comparisons in symbolic conditions.

**Parameters:**
- `other`

**Returns:** `Comparator`

**Implementation Details:**
- Key calls: `Comparator`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__ge__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L227-L230`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L227-L230) (4 LOC)

```python
def __ge__(self, other) -> Comparator
```

**Explanation:** Overloads Python `>=` on symbolic expressions to construct a `Comparator` AST node with `operation=operator.ge`, supporting inclusive lower-bound constraints in symbolic queries.

**Parameters:**
- `other`

**Returns:** `Comparator`

**Implementation Details:**
- Key calls: `Comparator`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations._arithmetic_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L232-L248`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L232-L248) (17 LOC)

```python
def _arithmetic_(self, *, other: Any, math_operator: MathOperator) -> ArithmeticOperation
```

**Explanation:** Build a binary arithmetic operation with this as the left operand.

**Parameters:**
- `other`: `Any` — The right operand.
- `math_operator`: `MathOperator` — The operator to apply.

**Returns:** `ArithmeticOperation` — The symbolic arithmetic operation.

**Implementation Details:**
- Key calls: `ArithmeticOperation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:273 (HasSymbolicOperations.__add__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:279 (HasSymbolicOperations.__sub__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:287 (HasSymbolicOperations.__mul__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:295 (HasSymbolicOperations.__truediv__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:303 (HasSymbolicOperations.__floordiv__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:311 (HasSymbolicOperations.__mod__)` (+1 more)

#### `HasSymbolicOperations._reflected_arithmetic_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L250-L270`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L250-L270) (21 LOC)

```python
def _reflected_arithmetic_(self, *, other: Any, math_operator: MathOperator) -> ArithmeticOperation
```

**Explanation:** Build a binary arithmetic operation with this as the right operand.

This is used for the reflected dunders (`other <op> self`) so that the operand
order is preserved for non-commutative operators such as subtraction and
division.

**Parameters:**
- `other`: `Any` — The left operand.
- `math_operator`: `MathOperator` — The operator to apply.

**Returns:** `ArithmeticOperation` — The symbolic arithmetic operation.

**Implementation Details:**
- Key calls: `ArithmeticOperation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:276 (HasSymbolicOperations.__radd__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:282 (HasSymbolicOperations.__rsub__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:290 (HasSymbolicOperations.__rmul__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:298 (HasSymbolicOperations.__rtruediv__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:306 (HasSymbolicOperations.__rfloordiv__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:314 (HasSymbolicOperations.__rmod__)` (+1 more)

#### `HasSymbolicOperations.__add__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L272-L273`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L272-L273) (2 LOC)

```python
def __add__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads Python `+` (`expr + other`) on symbolic expressions by delegating to `self._arithmetic_(other=other, math_operator=MathOperator.ADD)`, returning a deferred `ArithmeticOperation` AST node.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__radd__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L275-L276`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L275-L276) (2 LOC)

```python
def __radd__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads reflected Python addition (`other + expr`) when the left operand is a non-symbolic Python value by delegating to `self._reflected_arithmetic_(other=other, math_operator=MathOperator.ADD)` so `other` sits on the left of the resulting `ArithmeticOperation`.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._reflected_arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__sub__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L278-L279`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L278-L279) (2 LOC)

```python
def __sub__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads Python `-` (`expr - other`) on symbolic expressions via `self._arithmetic_(other=other, math_operator=MathOperator.SUBTRACT)`, building a symbolic subtraction node.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__rsub__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L281-L284`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L281-L284) (4 LOC)

```python
def __rsub__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads reflected subtraction (`other - expr`) via `self._reflected_arithmetic_(other=other, math_operator=MathOperator.SUBTRACT)`, preserving non-commutative operand order with `other` as the left child.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._reflected_arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__mul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L286-L287`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L286-L287) (2 LOC)

```python
def __mul__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads Python `*` (`expr * other`) on symbolic expressions by calling `self._arithmetic_(other=other, math_operator=MathOperator.MULTIPLY)` to build a symbolic multiplication expression.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__rmul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L289-L292`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L289-L292) (4 LOC)

```python
def __rmul__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads reflected multiplication (`other * expr`) via `self._reflected_arithmetic_(other=other, math_operator=MathOperator.MULTIPLY)` when a literal or non-EQL object appears on the left of `*`.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._reflected_arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__truediv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L294-L295`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L294-L295) (2 LOC)

```python
def __truediv__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads Python `/` (`expr / other`) on symbolic expressions via `self._arithmetic_(other=other, math_operator=MathOperator.DIVIDE)` to produce a deferred division AST node.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__rtruediv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L297-L300`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L297-L300) (4 LOC)

```python
def __rtruediv__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads reflected true division (`other / expr`) via `self._reflected_arithmetic_(other=other, math_operator=MathOperator.DIVIDE)`, keeping `other` as the dividend and `self` as the divisor.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._reflected_arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__floordiv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L302-L303`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L302-L303) (2 LOC)

```python
def __floordiv__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads Python `//` (`expr // other`) via `self._arithmetic_(other=other, math_operator=MathOperator.FLOOR_DIVIDE)` to construct a symbolic floor-division node.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__rfloordiv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L305-L308`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L305-L308) (4 LOC)

```python
def __rfloordiv__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads reflected floor division (`other // expr`) via `self._reflected_arithmetic_(other=other, math_operator=MathOperator.FLOOR_DIVIDE)`, maintaining operand order when the left-hand side is not an EQL expression.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._reflected_arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__mod__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L310-L311`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L310-L311) (2 LOC)

```python
def __mod__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads Python `%` (`expr % other`) via `self._arithmetic_(other=other, math_operator=MathOperator.MODULO)` to construct a symbolic modulo operation.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__rmod__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L313-L316`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L313-L316) (4 LOC)

```python
def __rmod__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads reflected modulo (`other % expr`) via `self._reflected_arithmetic_(other=other, math_operator=MathOperator.MODULO)`, preserving `other` as the left operand.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._reflected_arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__pow__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L318-L319`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L318-L319) (2 LOC)

```python
def __pow__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads Python `**` (`expr ** other`) via `self._arithmetic_(other=other, math_operator=MathOperator.POWER)` to construct a symbolic exponentiation node.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__rpow__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L321-L324`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L321-L324) (4 LOC)

```python
def __rpow__(self, other) -> ArithmeticOperation
```

**Explanation:** Overloads reflected exponentiation (`other ** expr`) via `self._reflected_arithmetic_(other=other, math_operator=MathOperator.POWER)`, ensuring `other` is the base and `self` is the exponent.

**Parameters:**
- `other`

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `self._reflected_arithmetic_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HasSymbolicOperations.__neg__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L326-L333`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L326-L333) (8 LOC)

```python
def __neg__(self) -> ArithmeticOperation
```

**Explanation:** Overloads unary negation (`-expr`) on symbolic expressions by lazily importing `UnaryArithmeticOperation` and instantiating it with `_child_=self._symbolic_expression_` and `math_operator=MathOperator.NEGATE`. Enables negative symbolic terms in cross-package numeric queries and sorting keys.

**Returns:** `ArithmeticOperation`

**Implementation Details:**
- Key calls: `UnaryArithmeticOperation`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2031 (Quaternion.__neg__)`

#### `HasSymbolicOperations.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L335-L336`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L335-L336) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Explicitly restores hashability (`hash(self._id_)`) on `HasSymbolicOperations` subclasses, which Python would otherwise set to `None` because `__eq__` is overridden to build `Comparator` AST nodes.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ExpressionMemberOrDomainField`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L343-L375`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L343-L375) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

A public method or property of a variable that steps aside for a dataclass field of
the same name on the variable's value type: on such a variable the name reads that
field symbolically, like any other attribute of the value type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `member_name` | `str` | *(required)* | The name the member and the field share. |
| `member` | `Any` | *(required)* | The method or property the name refers to when the value type declares no such field. |

#### `ExpressionMemberOrDomainField.__get__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L361-L375`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L361-L375) (15 LOC)

```python
def __get__(self, instance: CanBehaveLikeAVariable | None, owner: type) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `instance`: `CanBehaveLikeAVariable | None`
- `owner`: `type`

**Returns:** `Any` — The field of the instance's value type with the member's name where that type declares one, otherwise the member.

**Implementation Details:**
- Key calls: `self.member.__get__`, `is_dataclass`, `fields`, `instance._get_mapped_variable_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:65 (FactoryMethodMarker.__get__)`
- Test references: `test/krrood_test/test_eql/test_core/test_value_type_members.py:127 (test_a_property_steps_aside_for_a_field_of_its_name)`, `test/krrood_test/test_eql/test_core/test_value_type_members.py:139 (test_a_property_stays_a_property_when_no_field_has_its_name)`

### Class `DomainFieldsOverrideExpressionMembers`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L378-L406`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L378-L406) | **Bases:** `ABC` | **Class references:** 1 prod, 0 test

An interface for variables whose value type may declare dataclass fields named like
a public method or property of `SymbolicExpression`, such as `first`; on
such a variable those names read the field.

> **Note:**
    A public dataclass field of `SymbolicExpression` could not step aside:
    its value lives on the instance, where it is read before any class attribute.

#### `DomainFieldsOverrideExpressionMembers.__init_subclass__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L389-L406`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L389-L406) (18 LOC)

```python
def __init_subclass__(cls, **kwargs: Any) -> None
```

**Explanation:** Let a field of the value type take the name of every public method and property
of `SymbolicExpression` that the subclass inherits without overriding it.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `dir`, `getattr_static`, `name.startswith`, `isfunction`, `isinstance`, `setattr`, `ExpressionMemberOrDomainField`, `super().__init_subclass__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `CanBehaveLikeAVariable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L413-L480`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L413-L480) | **Bases:** `DomainFieldsOverrideExpressionMembers`, `Selectable[T]`, `HasSymbolicOperations[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 45 prod, 0 test

An expression the symbolic operations attach to: it is the value they are built on,
and it holds the mappings taken from it, so writing the same one twice gives one
node rather than two.

`HasSymbolicOperations` says what can be written; this says what it is written
on. Anything that stands for a value but is no expression - a match - implements the
former alone and reports one of these as `_symbolic_expression_`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_known_mapped_variables_` | `dict[MappedVariableCacheItem, MappedVariable]` | `field(init=False, default_factory=dict)` | A storage of created MappedVariable instances to prevent recreating same mapping multiple times. |

#### `CanBehaveLikeAVariable._symbolic_expression_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L438-L442`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L438-L442) (5 LOC)

```python
@property
def _symbolic_expression_(self) -> CanBehaveLikeAVariable[T]
```

**Explanation:** Read-only property returning `self`.

**Returns:** `CanBehaveLikeAVariable[T]` — This variable, which is what its own operations are built on.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._symbolic_expression_, krrood.entity_query_language.core.base_expressions.Operand._symbolic_expression_, krrood.entity_query_language.core.mapped_variable.HasSymbolicOperations._symbolic_expression_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._symbolic_expression_`, `krrood.entity_query_language.core.base_expressions.Operand._symbolic_expression_`, `krrood.entity_query_language.core.mapped_variable.HasSymbolicOperations._symbolic_expression_`

#### `CanBehaveLikeAVariable._expression_read_from_`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L445-L450`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L445-L450) (6 LOC)

```python
@property
def _expression_read_from_(self) -> CanBehaveLikeAVariable | None
```

**Explanation:** The expression whose value this one's values are read from along an access path,
which is none for an expression at the root of one.

**Returns:** `CanBehaveLikeAVariable | None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.MappedVariable._expression_read_from_`, `krrood.entity_query_language.core.variable.Variable._expression_read_from_`

#### `CanBehaveLikeAVariable._declared_value_kind_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L453-L458`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L453-L458) (6 LOC)

```python
@property
def _declared_value_kind_(self) -> DeclaredValueKind
```

**Explanation:** What this expression is declared to evaluate to, which is undeclared unless the
expression reads a value whose annotation says it.

**Returns:** `DeclaredValueKind` — Returns `DeclaredValueKind.UNDECLARED`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.Attribute._declared_value_kind_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:218 (ExpressionDomain._elements_in_value_)`

#### `CanBehaveLikeAVariable._get_mapped_variable_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L460-L480`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L460-L480) (21 LOC)

```python
def _get_mapped_variable_(self, *, type_: type[MappedVariable], **kwargs) -> MappedVariable
```

**Explanation:** Retrieves or creates a MappedVariable instance based on the provided arguments.

**Parameters:**
- `type_`: `type[MappedVariable]` — The type of the MappedVariable to retrieve or create.
- `**kwargs` — Keyword arguments to pass to the MappedVariable constructor.

**Returns:** `MappedVariable` — The retrieved or created MappedVariable instance.

**Implementation Details:**
- Key calls: `type_`, `MappedVariableCacheItem`, `CallSignature.from_callable(callee=type_).bind`, `CallSignature.from_callable`, `CallArguments`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:162 (HasSymbolicOperations.__getattr__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:182 (HasSymbolicOperations.__getitem__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:198 (HasSymbolicOperations.__call__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:372 (ExpressionMemberOrDomainField.__get__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:819 (Attribute._rebuild_on_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:908 (IndexByValue._rebuild_on_)` (+3 more)

### Class `MappedVariable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L487-L733`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L487-L733) | **Bases:** `UnaryExpression`, `CanBehaveLikeAVariable[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 50 prod, 2 test

A symbolic expression the maps the values of symbolic variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_child_` | `CanBehaveLikeAVariable[T]` | *(required)* | The child expression to apply the mapping to. |
| `_rerooted_chains_` | `dict[uuid.UUID, MappedVariable]` | `field(init=False, default_factory=dict)` | This chain rebuilt on other roots, keyed by the identifier of each new root.  Roots are identified rather than held, because comparing two symbolic expressions builds a comparison instead of answering whether they are the same. |

#### `MappedVariable.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L507-L510`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L507-L510) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Post-initialization hook for mapped variables (`Attribute`, `Index`, `Call`, `Flatten`, etc.) that sets `self._var_ = self`, invokes `super().__post_init__()` to register `_child_` and `_expression_`, and calls `self._update_type_()` to infer the mapped node's static type from its parent's type and mapping step.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._var_`
- Key calls: `self._update_type_`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`
- Overridden by: `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments.__post_init__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1030 (CallWithExpressionArguments.__post_init__)`

#### `MappedVariable._node_for_new_position_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L512-L514`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L512-L514) (3 LOC)

```python
def _node_for_new_position_(self) -> MappedVariable
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._node_for_new_position_`):** For a normal expression this is a fresh clone: it gets a new identity and none of the
original's parents, children, or conclusions, so wiring it into a new position cannot
overwrite the original's `_parent_` (which its old parent still references) nor leak
conclusions back into it. Children are not deep-copied — only this node is cloned.

> **Note:** `krrood.entity_query_language.core.mapped_variable.MappedVariable` nodes are
    shared-identity singletons and override this to return themselves, since sharing them
    across positions is intended and safe.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MappedVariable` — This variable itself — mapped variables are shared-identity singletons, not cloned.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._node_for_new_position_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:115 (ConclusionSelector.insert_at)`

#### `MappedVariable._update_type_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L516-L521`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L516-L521) (6 LOC)

```python
def _update_type_(self) -> None
```

**Explanation:** Update the `_type_` attribute.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._type_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.Attribute._update_type_`, `krrood.entity_query_language.core.mapped_variable.Index._update_type_`, `krrood.entity_query_language.core.mapped_variable.Call._update_type_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:510 (MappedVariable.__post_init__)`

#### `MappedVariable._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L523-L540`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L523-L540) (18 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Apply the mapping to the child's values.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._build_operation_result_`, `self._child_._evaluate_`, `self._apply_mapping_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
- Overridden by: `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments._evaluate__`

#### `MappedVariable._apply_mapping_`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L543-L552`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L543-L552) (10 LOC)

```python
@abstractmethod
def _apply_mapping_(self, *, value: Any, sources: OperationResult | None=None) -> Iterable[T]
```

**Explanation:** Apply the mapping to a value from the child variable.

**Parameters:**
- `value`: `Any` — The value to map.
- `sources`: `OperationResult | None` = `None` — The bindings from the evaluation context.

**Returns:** `Iterable[T]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.SingleValueMapping._apply_mapping_`, `krrood.entity_query_language.core.mapped_variable.IndexByExpression._apply_mapping_`, `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments._apply_mapping_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:537 (MappedVariable._evaluate__)`

#### `MappedVariable._rebuild_on_`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L555-L559`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L555-L559) (5 LOC)

```python
@abstractmethod
def _rebuild_on_(self, *, child: CanBehaveLikeAVariable) -> MappedVariable
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `child`: `CanBehaveLikeAVariable` — The expression to apply this mapping to.

**Returns:** `MappedVariable` — This mapping applied to `child`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.Attribute._rebuild_on_`, `krrood.entity_query_language.core.mapped_variable.IndexByValue._rebuild_on_`, `krrood.entity_query_language.core.mapped_variable.IndexByExpression._rebuild_on_`, `krrood.entity_query_language.core.mapped_variable.CallWithValueArguments._rebuild_on_`, `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments._rebuild_on_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:590 (MappedVariable._reroot_on_)`

#### `MappedVariable._reroot_on_`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L561-L591`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L561-L591) (31 LOC)

```python
def _reroot_on_(self, *, root: CanBehaveLikeAVariable, replaced: SymbolicExpression) -> CanBehaveLikeAVariable
```

**Explanation:** Reconstructs a chain of `MappedVariable` steps on top of a new base expression `root` wherever `replaced` appears along the chain, memoizing each rebuilt node in `self._rerooted_chains_[root._id_]`. If `self._id_ == replaced._id_` it returns `root`; otherwise it recursively reroots `self._child_` when it is a `MappedVariable` (or swaps it for `root` when `self._child_._id_ == replaced._id_`) and invokes `self._rebuild_on_(child=rebuilt_child)`. Caching per `root._id_` guarantees that multiple chains sharing a common intermediate mapping continue sharing the rebuilt node—used across packages (such as `krrood-probabilistic` / `Match` / query rewriting) to rebind attribute chains onto new variables.

**Contract (Docstring):** Rebuild this mapping chain on top of another expression.

Each mapping is rebuilt once per root, so chains that share a mapping still
share it afterwards and keep ranging over the same values.

> **Note:**
    The root alone identifies a rebuild: `replaced` is either this chain's
    own base or a step within it, both fixed once the chain exists.

**Parameters:**
- `root`: `CanBehaveLikeAVariable` — The expression to place at the base of the rebuilt chain.
- `replaced`: `SymbolicExpression` — The expression `root` takes the place of, which is this chain's own base unless a step within the chain names the new root.

**Returns:** `CanBehaveLikeAVariable` — The mappings applied after `replaced`, in the same order, on top of `root`.

**Implementation Details:**
- Key calls: `self._rebuild_on_`, `isinstance`, `self._child_._reroot_on_`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:466 (GraphOfBoundingBoxes.constrain_to_free_space)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:434 (Query._rerooted_on_selection_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:437 (Query._rerooted_on_selection_)`

#### `MappedVariable._expression_read_from_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L594-L599`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L594-L599) (6 LOC)

```python
@property
def _expression_read_from_(self) -> CanBehaveLikeAVariable
```

**Explanation:** Overrides `CanBehaveLikeAVariable._expression_read_from_`: the child this
mapping is applied to.

**Returns:** `CanBehaveLikeAVariable` — Returns `self._child_`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.CanBehaveLikeAVariable._expression_read_from_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:609 (MappedVariable._access_path_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:608 (MappedVariable._access_path_)`

#### `MappedVariable._access_path_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L602-L611`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L602-L611) (10 LOC)

```python
@property
def _access_path_(self) -> list[Self]
```

**Explanation:** Read-only property returning `result[:-1][::-1]`.

**Returns:** `list[Self]` — The access path of the variable as a list of operations.

**Implementation Details:**
- Key calls: `result.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 3, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:652 (MappedVariable._set_external_root_instance_value_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:701 (MappedVariable.apply_mapping_on_external_root)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:730 (MappedVariable.get_clean_name_from_mapped_variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:1041 (AttributeMatch.name_from_variable_access_path)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:431 (Query._rerooted_on_selection_)`
- Test references: `test/krrood_test/test_eql/test_causal/test_causal_relations.py:36 (test_an_attribute_is_named_as_its_symbolic_attribute)`, `test/krrood_test/test_eql/test_causal/test_causal_relations.py:49 (test_the_fields_to_an_attribute_start_at_the_class)`

#### `MappedVariable._chain_root_`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L614-L622`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L614-L622) (9 LOC)

```python
@property
def _chain_root_(self) -> CanBehaveLikeAVariable
```

**Explanation:** Walks upward along `self._child_` pointers until reaching the first expression that is not a `MappedVariable` and returns it (for instance, returning the root `robot` variable from `robot.arm.joint`). Used across packages and within EQL rewriting/verbalization to identify the underlying source variable of an attribute, index, or call chain.

**Returns:** `CanBehaveLikeAVariable` — The first non-`MappedVariable` expression at the base of this mapping chain (e.g. the `robot` variable behind `robot.arm.joint`).

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 6, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:461 (GraphOfBoundingBoxes.constrain_to_free_space)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:632 (MappedVariable._variable_rooted_)`

#### `MappedVariable._variable_rooted_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L625-L632`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L625-L632) (8 LOC)

```python
@property
def _variable_rooted_(self) -> SymbolicExpression
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._variable_rooted_`):** The form of this expression rooted at a variable rather than at a query.

A chain taken from a query names the same thing as the same chain taken from the
variable that query selects, so a reader that identifies an expression by how it
is written has to see both in the one form.

Read-only property returning `self._chain_root_._rerooted_on_selection_(chain=self)`.

**Returns:** `SymbolicExpression` — This chain re-rooted onto the variable its root selects, when that root is a query, or else this chain as written.

**Implementation Details:**
- Key calls: `self._chain_root_._rerooted_on_selection_`
- Raises: `AmbiguousQueryAttribute` (If it is rooted at a query selecting several variables, which leaves the chain no single subject to be re-rooted onto.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 3)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._variable_rooted_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:851 (Attribute.number_like_field)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:97 (ModelQueryParameters.variable_of)`
- Test references: `test/krrood_test/test_eql/test_core/test_query_type.py:60 (test_chain_taken_from_a_query_has_the_variable_rooted_form_of_its_variable)`, `test/krrood_test/test_eql/test_core/test_query_type.py:65 (test_chain_taken_from_a_variable_is_its_own_variable_rooted_form)`, `test/krrood_test/test_eql/test_core/test_query_type.py:71 (test_expression_that_is_no_chain_is_its_own_variable_rooted_form)`

#### `MappedVariable._set_external_root_instance_value_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L634-L655`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L634-L655) (22 LOC)

```python
def _set_external_root_instance_value_(self, *, instance: Any, value: Any)
```

**Explanation:** Set the field of the instance at this access path to the given value.

This modifies instance in-place.

> **Warning:**
    This method is only for use cases where symbolic access is needed outside of EQLs query evaluation.

**Parameters:**
- `instance`: `Any` — The instance to be updated.
- `value`: `Any` — The value to set.

**Implementation Details:**
- Key calls: `self._set_child_instance_value_`, `self._value_reached_by_`
- Raises: `MultipleValuesAlongAccessPath` (If a step reaches more than one value, leaving the rest of the chain without one value to follow.); `NoValueAlongAccessPath` (If a step reaches no value at all, leaving the rest of the chain with nothing to follow.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:442 (FromDataAccessObjectState.convert_alternative_mappings_to_domain_objects)`
- Test references: `test/krrood_test/test_eql/test_core/test_access_path_values.py:230 (test_setting_through_an_index_by_a_value_writes_that_element)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:250 (test_setting_through_an_index_by_an_expression_is_not_supported)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:269 (test_setting_through_a_flattened_attribute_has_no_single_value)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:286 (test_setting_through_a_step_that_reaches_no_value_is_reported)`

#### `MappedVariable._set_child_instance_value_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L657-L678`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L657-L678) (22 LOC)

```python
def _set_child_instance_value_(self, *, instance: Any, value: Any)
```

**Explanation:** Set the field of the instance using this operation to the given value.

This modifies instance in-place.

Two mappings name where their value is kept and so override this: an
`Attribute` names a field, and an `IndexByValue` names the key an
element is stored under. The other two do not, and a value cannot be written
through either: a `Call` computes its value, and an
`IndexByExpression` names which elements to reach rather than where one
of them lives.

Naming such a place is a separate question from how many values a mapping
reaches. A call reaches exactly one value and still cannot be written through,
because it computes that value rather than reading it from somewhere.

**Parameters:**
- `instance`: `Any` — The instance to be updated.
- `value`: `Any` — The value to set.

**Implementation Details:**
- Key calls: `ReadOnlyMapping`
- Raises: `ReadOnlyMapping` (If this mapping does not name where its value is kept.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.Attribute._set_child_instance_value_`, `krrood.entity_query_language.core.mapped_variable.IndexByValue._set_child_instance_value_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:655 (MappedVariable._set_external_root_instance_value_)`

#### `MappedVariable.apply_mapping_on_external_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L680-L703`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L680-L703) (24 LOC)

```python
def apply_mapping_on_external_root(self, *, instance: Any) -> T
```

**Explanation:** Evaluates a `MappedVariable` access chain directly against a concrete Python `instance` outside of normal query evaluation. It walks `self._access_path_` sequentially, calling `self._value_reached_by_(step=domain_mapping, instance=current)` at each step (handling `Match` patterns by reading their stated attribute constraints) and raising `MultipleValuesAlongAccessPath` or `NoValueAlongAccessPath` if a step yields multiple values or none.

**Contract (Docstring):** Follow this chain from a value outside query evaluation, applying each mapping
along the access path in turn.

A pattern met along the way, such as a `krrood.entity_query_language.query.match.Match`,
stands for the instance it describes: an attribute of it is the value the pattern
states for that attribute.

> **Warning:**
    This is only for use cases where symbolic access is needed outside of EQL's
    query evaluation.

**Parameters:**
- `instance`: `Any` — The value to follow the chain from.

**Returns:** `T` — The value the chain leads to.

**Implementation Details:**
- Key calls: `self._value_reached_by_`
- Raises: `MultipleValuesAlongAccessPath` (If a step reaches more than one value, leaving the rest of the chain without one value to follow.); `NoValueAlongAccessPath` (If a step reaches no value at all, leaving the rest of the chain with nothing to follow.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 13)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/plan_transformations.py:359 (OpenDrawerBeforeMoveAndPickUp._pick_up_target_shared_by_candidates_of)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:362 (OpenDrawerBeforeMoveAndPickUp._pick_up_target_shared_by_candidates_of)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:253 (AggregationStatistic.apply_mapping)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:290 (compute_aggregation_statistics)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:345 (FeatureExtractor.apply_mapping)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:338 (FeatureExtractor.apply_mapping)` (+2 more)
- Test references: `test/krrood_test/test_eql/test_core/test_access_path_values.py:31 (test_chain_of_attributes_reaches_its_value)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:49 (test_chain_through_an_index_by_a_value_reaches_its_value)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:72 (test_chain_through_an_index_by_an_expression_has_no_single_value)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:89 (test_chain_through_a_flattened_attribute_has_no_single_value)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:107 (test_chain_through_a_flattened_attribute_is_rejected_whatever_the_collection_holds)` (+8 more)

#### `MappedVariable._value_reached_by_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L705-L721`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L705-L721) (17 LOC)

```python
def _value_reached_by_(self, *, step: MappedVariable, instance: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `step`: `MappedVariable` — One step of this chain's access path.
- `instance`: `Any` — The value that step is applied to.

**Returns:** `Any` — The one value the step reaches from it.

**Implementation Details:**
- Key calls: `NoValueAlongAccessPath`, `step._apply_mapping_on_external_value_`, `isinstance`, `MultipleValuesAlongAccessPath`
- Raises: `MultipleValuesAlongAccessPath` (If the step reaches one value per element rather than a single one.); `NoValueAlongAccessPath` (If the step reaches no value -- an attribute the instance does not have, or a key nothing is stored under. Reported as itself, since the exhaustion it is read from would otherwise surface far away as an unrelated failure of whatever generator is following the chain.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:653 (MappedVariable._set_external_root_instance_value_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:702 (MappedVariable.apply_mapping_on_external_root)`

#### `MappedVariable.get_clean_name_from_mapped_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L723-L733`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L723-L733) (11 LOC)

```python
def get_clean_name_from_mapped_variable(self) -> str
```

**Explanation:** Get a clean name from a mapped variable by joining its attribute names.

**Returns:** `str` — The clean name.

**Implementation Details:**
- Key calls: `'.'.join`, `isinstance`, `names.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:727 (UnderspecifiedParameters._extract_variables_from_non_primitive_literal)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:826 (UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:846 (UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:316 (RelationalProbabilisticCircuit._build_child_joint_dataframe)`
- Test references: `test/semantic_digital_twin_test/test_spatial_types/test_feature_extraction_of_spatial_types.py:26 (feature_names)`

### Class `SingleValueMapping`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L737-L771`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L737-L771) | **Bases:** `MappedVariable[T]`, `GroundTermExpression[GroundTermType, T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 6 prod, 0 test

A mapping that reaches a single value, fully determined by the expression it is
applied to and its own arguments.

Two occurrences of one therefore denote the same value and share the node
`CanBehaveLikeAVariable._get_mapped_variable_` gives them.

> **Note:**
    The guarantee is *at most* one value. An attribute reaches no value when the
    instance does not have that attribute, and an index by a value reaches no value
    when nothing is stored under that key.

#### `SingleValueMapping._ground_term_operands_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L754-L755`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L754-L755) (2 LOC)

```python
@property
def _ground_term_operands_(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Read-only property returning `(self._child_,)`.

**Returns:** `tuple[SymbolicExpression, ...]` — The expressions whose values are the arguments of the ground term.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_operands_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_operands_`

#### `SingleValueMapping._apply_mapping_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L757-L764`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L757-L764) (8 LOC)

```python
def _apply_mapping_(self, *, value: Any, sources: OperationResult | None=None) -> Iterable[T]
```

**Explanation (Inherited from `krrood.entity_query_language.core.mapped_variable.MappedVariable._apply_mapping_`):** Apply the mapping to a value from the child variable.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `value`: `Any` — The value to map.
- `sources`: `OperationResult | None` = `None` — The bindings from the evaluation context.

**Returns:** `Iterable[T]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `EvaluationContext.current_value_of_term`, `self._ground_term_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._apply_mapping_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:771 (SingleValueMapping._apply_mapping_on_external_value_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:830 (Attribute._apply_mapping_on_external_value_)`

#### `SingleValueMapping._apply_mapping_on_external_value_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L766-L771`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L766-L771) (6 LOC)

```python
def _apply_mapping_on_external_value_(self, *, value: Any) -> Iterable[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A value outside query evaluation.

**Returns:** `Iterable[T]` — The value this mapping reaches from it, or nothing when it reaches none.

**Implementation Details:**
- Key calls: `self._apply_mapping_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.Attribute._apply_mapping_on_external_value_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:719 (MappedVariable._value_reached_by_)`

### Class `Attribute`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L775-L859`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L775-L859) | **Bases:** `SingleValueMapping[T, AttributeTerm]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 50 prod, 28 test

A symbolic attribute that can be used to access attributes of symbolic variables.

For instance, if Body.name is called, then the attribute name is "name" and
`_owner_class_` is `Body`

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_attribute_name_` | `str` | *(required)* | The name of the attribute. |

#### `Attribute._owner_class_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L789-L793`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L789-L793) (5 LOC)

```python
@cached_property
def _owner_class_(self) -> type | None
```

**Explanation:** The class that owns this attribute.

**Returns:** `type | None` — Returns `self._child_._type_`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (15 sites) (cross-pkg: 0, intra-pkg: 15, dynamic: 20, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:799 (Attribute._update_type_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:807 (Attribute._declared_value_kind_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:809 (Attribute._declared_value_kind_)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1030 (AttributeOwnerClass.__call__)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:125 (resolve_boolean_predicate)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:100 (AdjectivalPredicate.predicate_object)` (+9 more)
- Test references: `test/krrood_test/test_eql/test_meta_queries.py:200 (test_drawer_conditions_relating_connections)`, `test/krrood_test/test_eql/test_meta_queries.py:202 (test_drawer_conditions_relating_connections)`

#### `Attribute._update_type_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L795-L799`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L795-L799) (5 LOC)

```python
def _update_type_(self) -> None
```

**Explanation:** Update the `_type_` attribute with the type of the values of this attribute.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._type_`
- Key calls: `get_field_type_endpoint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._update_type_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._update_type_`

#### `Attribute._declared_value_kind_`

- **Kind:** `cached_property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L802-L812`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L802-L812) (11 LOC)

```python
@cached_property
def _declared_value_kind_(self) -> DeclaredValueKind
```

**Explanation:** Overrides `CanBehaveLikeAVariable._declared_value_kind_`: the kind the
annotation of the attribute's field declares.

**Returns:** `DeclaredValueKind`

**Implementation Details:**
- Key calls: `get_wrapped_field`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.CanBehaveLikeAVariable._declared_value_kind_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.CanBehaveLikeAVariable._declared_value_kind_`

#### `Attribute._ground_term_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L814-L816`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L814-L816) (3 LOC)

```python
def _ground_term_(self, *, operand_values: tuple[Any, ...]) -> AttributeTerm
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `operand_values`: `tuple[Any, ...]` — One value of each of `_ground_term_operands_`, in the same order.

**Returns:** `AttributeTerm` — The ground term this expression reads for *operand_values*.

**Implementation Details:**
- Key calls: `AttributeTerm`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_`

#### `Attribute._rebuild_on_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L818-L821`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L818-L821) (4 LOC)

```python
def _rebuild_on_(self, *, child: CanBehaveLikeAVariable) -> MappedVariable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child`: `CanBehaveLikeAVariable` — The expression to apply this mapping to.

**Returns:** `MappedVariable` — This mapping applied to `child`.

**Implementation Details:**
- Key calls: `child._get_mapped_variable_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._rebuild_on_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._rebuild_on_`

#### `Attribute._apply_mapping_on_external_value_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L823-L830`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L823-L830) (8 LOC)

```python
def _apply_mapping_on_external_value_(self, *, value: Any) -> Iterable[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A value outside query evaluation.

**Returns:** `Iterable[T]` — The value of this attribute, which for a pattern is the value it states.

**Implementation Details:**
- Key calls: `self._apply_mapping_`, `isinstance`, `value._stated_values_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.SingleValueMapping._apply_mapping_on_external_value_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:719 (MappedVariable._value_reached_by_)`

#### `Attribute._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L833-L834`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L833-L834) (2 LOC)

```python
@property
def _name_(self)
```

**Explanation:** Read-only property returning `f'{self._child_._name_}.{self._attribute_name_}'`.

**Returns:** The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 9, tests: 5)
- Overrides: `krrood.entity_query_language.core.base_expressions.UnaryExpression._name_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`, `krrood.entity_query_language.core.base_expressions.Selectable._name_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:950 (AttributeMatch.assigned_variable)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:335 (_get_satisfied_names)`, `test/krrood_test/test_eql/test_explanation.py:883 (test_query_graph_satisfaction_colors)`, `test/krrood_test/test_eql/test_explanation.py:878 (test_query_graph_satisfaction_colors)`, `test/krrood_test/test_eql/test_explanation.py:918 (test_query_graph_faded_subtree_propagation)`, `test/krrood_test/test_eql/test_explanation.py:982 (test_explanation_condition_graph_and_visualize)`

#### `Attribute._set_child_instance_value_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L836-L837`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L836-L837) (2 LOC)

```python
def _set_child_instance_value_(self, *, instance: Any, value: Any)
```

**Explanation (Inherited from `krrood.entity_query_language.core.mapped_variable.MappedVariable._set_child_instance_value_`):** Set the field of the instance using this operation to the given value.

This modifies instance in-place.

Two mappings name where their value is kept and so override this: an
`Attribute` names a field, and an `IndexByValue` names the key an
element is stored under. The other two do not, and a value cannot be written
through either: a `Call` computes its value, and an
`IndexByExpression` names which elements to reach rather than where one
of them lives.

Naming such a place is a separate question from how many values a mapping
reaches. A call reaches exactly one value and still cannot be written through,
because it computes that value rather than reading it from somewhere.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `instance`: `Any` — The instance to be updated.
- `value`: `Any` — The value to set.

**Implementation Details:**
- Key calls: `setattr`
- Raises: `ReadOnlyMapping` (If this mapping does not name where its value is kept.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._set_child_instance_value_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._set_child_instance_value_`

#### `Attribute.number_like_field`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L839-L859`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L839-L859) (21 LOC)

```python
def number_like_field(self) -> Self
```

**Explanation:** Validates that this `Attribute` resolves to a numeric scalar type (`int` or `float`) while explicitly excluding `bool` and `Enum` subclasses. It reads `self._variable_rooted_._type_` (raising `AmbiguousQueryAttribute` if rooted at a multi-variable query) and raises `NotNumberLikeFieldError` if the resolved type is missing or non-numeric, otherwise returning `self` for fluent chaining in numeric or probabilistic query builders.

**Contract (Docstring):** Assert this attribute resolves to an integer or floating-point type that is
neither a boolean nor an enumeration.

**Returns:** `Self` — This attribute.

**Implementation Details:**
- Key calls: `NotNumberLikeFieldError`, `isclass`, `issubclass`
- Raises: `AmbiguousQueryAttribute` (If this attribute is chain-rooted at a query that selects more than one variable, so it has no single subject to resolve its type from.); `NotNumberLikeFieldError` (If this attribute does not exist or is not number-like.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 7)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:473 (GraphOfBoundingBoxes.constrain_to_free_space)`
- Test references: `test/krrood_test/test_eql/test_core/test_mapped_variable.py:25 (test_number_like_field_resolves_a_numeric_field)`, `test/krrood_test/test_eql/test_core/test_mapped_variable.py:31 (test_number_like_field_rejects_a_non_numeric_field)`, `test/krrood_test/test_eql/test_core/test_mapped_variable.py:36 (test_number_like_field_rejects_a_missing_field)`, `test/krrood_test/test_eql/test_core/test_mapped_variable.py:45 (test_number_like_field_resolves_through_a_single_variable_query)`, `test/krrood_test/test_eql/test_core/test_mapped_variable.py:52 (test_number_like_field_rejects_a_query_selecting_multiple_variables)` (+2 more)

### Class `Index`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L863-L893`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L863-L893) | **Bases:** `MappedVariable[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 10 prod, 0 test

A variable created by indexing its child by a key.

What the key is decides how many values the indexing reaches, so the two kinds are
separate: see `IndexByValue` and `IndexByExpression`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_key_` | `Any` | *(required)* | The key to index with. |

#### `Index._update_type_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L876-L889`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L876-L889) (14 LOC)

```python
def _update_type_(self) -> None
```

**Explanation:** Narrow `_type_` to the child's element type: indexing a `List[X]`-like
attribute reaches a single `X`, not the container type itself.

Without this, an indexed attribute's `_type_` stayed the child's raw container
type (e.g. `List[PlanNode]`), which later broke any `issubclass()` check
against it -- subscripted generics aren't valid `issubclass()` arguments.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._type_`
- Key calls: `get_args`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._update_type_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._update_type_`

#### `Index._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L892-L893`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L892-L893) (2 LOC)

```python
@property
def _name_(self)
```

**Explanation:** Read-only property returning `f'{self._child_._var_._name_}[{repr(self._key_)}]'`.

**Returns:** The name of this symbolic expression.

**Implementation Details:**
- Key calls: `repr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.UnaryExpression._name_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`, `krrood.entity_query_language.core.base_expressions.Selectable._name_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1098 (Query._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:215 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:200 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:198 (QueryGraph.get_expression_name)`

### Class `IndexByValue`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L897-L911`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L897-L911) | **Bases:** `Index[T]`, `SingleValueMapping[T, IndexTerm]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 9 prod, 0 test

Indexing by a key that is a plain value, which reaches the one element stored under
it.

#### `IndexByValue._ground_term_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L903-L905`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L903-L905) (3 LOC)

```python
def _ground_term_(self, *, operand_values: tuple[Any, ...]) -> IndexTerm
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `operand_values`: `tuple[Any, ...]` — One value of each of `_ground_term_operands_`, in the same order.

**Returns:** `IndexTerm` — The ground term this expression reads for *operand_values*.

**Implementation Details:**
- Key calls: `IndexTerm`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_`

#### `IndexByValue._rebuild_on_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L907-L908`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L907-L908) (2 LOC)

```python
def _rebuild_on_(self, *, child: CanBehaveLikeAVariable) -> MappedVariable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child`: `CanBehaveLikeAVariable` — The expression to apply this mapping to.

**Returns:** `MappedVariable` — This mapping applied to `child`.

**Implementation Details:**
- Key calls: `child._get_mapped_variable_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._rebuild_on_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._rebuild_on_`

#### `IndexByValue._set_child_instance_value_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L910-L911`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L910-L911) (2 LOC)

```python
def _set_child_instance_value_(self, *, instance: Any, value: Any)
```

**Explanation (Inherited from `krrood.entity_query_language.core.mapped_variable.MappedVariable._set_child_instance_value_`):** Set the field of the instance using this operation to the given value.

This modifies instance in-place.

Two mappings name where their value is kept and so override this: an
`Attribute` names a field, and an `IndexByValue` names the key an
element is stored under. The other two do not, and a value cannot be written
through either: a `Call` computes its value, and an
`IndexByExpression` names which elements to reach rather than where one
of them lives.

Naming such a place is a separate question from how many values a mapping
reaches. A call reaches exactly one value and still cannot be written through,
because it computes that value rather than reading it from somewhere.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `instance`: `Any` — The instance to be updated.
- `value`: `Any` — The value to set.

**Implementation Details:**
- Raises: `ReadOnlyMapping` (If this mapping does not name where its value is kept.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._set_child_instance_value_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._set_child_instance_value_`

### Class `IndexByExpression`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L915-L946`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L915-L946) | **Bases:** `Index[T]`, `GroundTermExpression[IndexTerm, T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 1 prod, 0 test

Indexing by a key that is itself an expression, which reaches one element per value
that expression takes.

A row of a query is the exception: it is keyed by the expressions it binds, so
indexing it by one of them reaches the single value bound to it.

#### `IndexByExpression._ground_term_operands_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L925-L926`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L925-L926) (2 LOC)

```python
@property
def _ground_term_operands_(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Read-only property returning `(self._child_, self._key_)`.

**Returns:** `tuple[SymbolicExpression, ...]` — The expressions whose values are the arguments of the ground term.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_operands_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_operands_`

#### `IndexByExpression._ground_term_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L928-L930`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L928-L930) (3 LOC)

```python
def _ground_term_(self, *, operand_values: tuple[Any, ...]) -> IndexTerm
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `operand_values`: `tuple[Any, ...]` — One value of each of `_ground_term_operands_`, in the same order.

**Returns:** `IndexTerm` — The ground term this expression reads for *operand_values*.

**Implementation Details:**
- Key calls: `IndexTerm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:940 (IndexByExpression._apply_mapping_)`

#### `IndexByExpression._apply_mapping_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L932-L943`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L932-L943) (12 LOC)

```python
def _apply_mapping_(self, *, value: Any, sources: OperationResult | None=None) -> Iterable[T]
```

**Explanation (Inherited from `krrood.entity_query_language.core.mapped_variable.MappedVariable._apply_mapping_`):** Apply the mapping to a value from the child variable.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `value`: `Any` — The value to map.
- `sources`: `OperationResult | None` = `None` — The bindings from the evaluation context.

**Returns:** `Iterable[T]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._key_._evaluate_`, `EvaluationContext.current_value_of_term`, `self._ground_term_`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._apply_mapping_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._apply_mapping_`

#### `IndexByExpression._rebuild_on_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L945-L946`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L945-L946) (2 LOC)

```python
def _rebuild_on_(self, *, child: CanBehaveLikeAVariable) -> MappedVariable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child`: `CanBehaveLikeAVariable` — The expression to apply this mapping to.

**Returns:** `MappedVariable` — This mapping applied to `child`.

**Implementation Details:**
- Key calls: `child._get_mapped_variable_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._rebuild_on_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._rebuild_on_`

### Class `Call`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L950-L993`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L950-L993) | **Bases:** `MappedVariable[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 12 prod, 4 test

A variable created through a function call operation on its child variable.

What the arguments are decides how many values the call reaches, so the two kinds
are separate: see `CallWithValueArguments` and
`CallWithExpressionArguments`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_arguments_` | `CallArguments` | `field(default_factory=CallArguments)` | The arguments the called value is called with, as they were written. |

#### `Call._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L965-L966`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L965-L966) (2 LOC)

```python
@property
def _name_(self)
```

**Explanation:** Read-only property returning `f'{self._child_._var_._name_}()'`.

**Returns:** The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 1)
- Overrides: `krrood.entity_query_language.core.base_expressions.UnaryExpression._name_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`, `krrood.entity_query_language.core.base_expressions.Selectable._name_`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:117 (StatisticEndpoint.name)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:119 (StatisticEndpoint.name)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:77 (test_feature_extraction_with_aggregation_statistics)`

#### `Call._update_type_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L968-L993`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L968-L993) (26 LOC)

```python
def _update_type_(self) -> None
```

**Explanation:** Infers the static return type of a symbolic `Call` expression and stores it on `self._type_`. When `self._child_._type_` is known, it inspects `get_type_hints_of_object(called)`—falling back to `called.__call__` if `called` is a callable class lacking a direct return hint—to extract the `'return'` annotation. When the child is an `Attribute` naming a method (which carries no field type of its own), it resolves the return annotation via `get_method_return_type(self._child_._owner_class_, self._child_._attribute_name_)`.

**Contract (Docstring):** Read the called value's return type.

The child stands either for a callable itself - a function or method, whose own
hints carry the return type - or for an instance of a class that defines
`__call__`, where the return type is that method's. A method is not a field
though, so an attribute naming one resolves to no type of its own; the return
annotation is then read off the method on its owner class instead. An
unannotated callable leaves the type unknown.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._type_`
- Key calls: `isinstance`, `get_method_return_type`, `get_type_hints_of_object`, `isclass`, `dir`, `type_hints.get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._update_type_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._update_type_`

### Class `CallWithValueArguments`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L997-L1010`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L997-L1010) | **Bases:** `Call[T]`, `SingleValueMapping[T, CallTerm]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 1 prod, 2 test

A call whose arguments are all plain values, which reaches the one value the call
returns.

#### `CallWithValueArguments._ground_term_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1003-L1005`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1003-L1005) (3 LOC)

```python
def _ground_term_(self, *, operand_values: tuple[Any, ...]) -> CallTerm
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `operand_values`: `tuple[Any, ...]` — One value of each of `_ground_term_operands_`, in the same order.

**Returns:** `CallTerm` — The ground term this expression reads for *operand_values*.

**Implementation Details:**
- Key calls: `CallTerm.from_call`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_`

#### `CallWithValueArguments._rebuild_on_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1007-L1010`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1007-L1010) (4 LOC)

```python
def _rebuild_on_(self, *, child: CanBehaveLikeAVariable) -> MappedVariable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child`: `CanBehaveLikeAVariable` — The expression to apply this mapping to.

**Returns:** `MappedVariable` — This mapping applied to `child`.

**Implementation Details:**
- Key calls: `child._get_mapped_variable_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._rebuild_on_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._rebuild_on_`

### Class `CallWithExpressionArguments`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1014-L1153`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1014-L1153) | **Bases:** `Call[T]`, `GroundTermExpression[CallTerm, T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 1 prod, 2 test

A call some of whose arguments are expressions, which reaches one value per
combination of the values those expressions take in the current bindings.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_expression_arguments_` | `CallArguments` | `field(init=False)` | The arguments as they are evaluated: `_arguments_` with each argument that stands for an expression replaced by that expression's node in this call's graph. |

#### `CallWithExpressionArguments.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1026-L1033`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1026-L1033) (8 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Attach the expressions among the arguments as children of this call.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._expression_arguments_`
- Key calls: `self._arguments_.apply_to_each_argument`, `self._embedded_argument_`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable.__post_init__, krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__, krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable.__post_init__`, `krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`

#### `CallWithExpressionArguments._embedded_argument_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1035-L1044`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1035-L1044) (10 LOC)

```python
def _embedded_argument_(self, *, argument: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `argument`: `Any` — One argument as it was written.

**Returns:** `Any` — The node of the expression the argument stands for, attached as a child of this call, or the argument itself when it is a plain value.

**Implementation Details:**
- Key calls: `self._update_children_`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1032 (CallWithExpressionArguments.__post_init__)`

#### `CallWithExpressionArguments._arguments_that_are_expressions_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1047-L1058`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1047-L1058) (12 LOC)

```python
@property
def _arguments_that_are_expressions_(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** The expressions among the arguments, positional ones first.

**Returns:** `tuple[SymbolicExpression, ...]` — Returns `tuple((argument for argument in (*self._expression_arguments_.positional, *self._expression_arguments_.keyword.values()) if isinstance(argument, SymbolicExpression)))`.

**Implementation Details:**
- Key calls: `tuple`, `self._expression_arguments_.keyword.values`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1080 (CallWithExpressionArguments._ground_term_operands_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1125 (CallWithExpressionArguments._apply_mapping_)`

#### `CallWithExpressionArguments._call_term_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1060-L1076`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1060-L1076) (17 LOC)

```python
def _call_term_(self, *, bindings: Bindings) -> CallTerm
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bindings`: `Bindings` — Bindings that hold a value for the called child and for every expression among the arguments.

**Returns:** `CallTerm` — The call of the bound child, with each expression among the arguments replaced by its bound value.

**Implementation Details:**
- Key calls: `CallTerm.from_call`, `self._expression_arguments_.apply_to_each_argument`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1083 (CallWithExpressionArguments._ground_term_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1098 (CallWithExpressionArguments._values_returned_)`

#### `CallWithExpressionArguments._ground_term_operands_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1079-L1080`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1079-L1080) (2 LOC)

```python
@property
def _ground_term_operands_(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Read-only property returning `(self._child_, *self._arguments_that_are_expressions_)`.

**Returns:** `tuple[SymbolicExpression, ...]` — The expressions whose values are the arguments of the ground term.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_operands_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1086 (CallWithExpressionArguments._ground_term_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1113 (CallWithExpressionArguments._evaluate__)`

#### `CallWithExpressionArguments._ground_term_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1082-L1088`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1082-L1088) (7 LOC)

```python
def _ground_term_(self, *, operand_values: tuple[Any, ...]) -> CallTerm
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `operand_values`: `tuple[Any, ...]` — One value of each of `_ground_term_operands_`, in the same order.

**Returns:** `CallTerm` — The ground term this expression reads for *operand_values*.

**Implementation Details:**
- Key calls: `self._call_term_`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_`

#### `CallWithExpressionArguments._values_returned_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1090-L1101`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1090-L1101) (12 LOC)

```python
def _values_returned_(self, *, bindings: Bindings) -> Iterable[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bindings`: `Bindings` — Bindings that hold a value for the called child and for every expression among the arguments.

**Returns:** `Iterable[T]` — The value the call returns with those arguments, or nothing when the state the evaluation reads gives the call no value.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `EvaluationContext.current_value_of_term`, `self._call_term_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1115 (CallWithExpressionArguments._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1127 (CallWithExpressionArguments._apply_mapping_)`

#### `CallWithExpressionArguments._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1103-L1119`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1103-L1119) (17 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Overrides `MappedVariable._evaluate__`: the bindings the arguments take
are kept in each result.

**Parameters:**
- `sources`: `OperationResult`

**Returns:** `Iterable[OperationResult]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `cartesian_product_while_passing_the_bindings_around`, `self._values_returned_`, `self._build_operation_result_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._evaluate__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

#### `CallWithExpressionArguments._apply_mapping_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1121-L1129`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1121-L1129) (9 LOC)

```python
def _apply_mapping_(self, *, value: Any, sources: OperationResult | None=None) -> Iterable[T]
```

**Explanation (Inherited from `krrood.entity_query_language.core.mapped_variable.MappedVariable._apply_mapping_`):** Apply the mapping to a value from the child variable.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `value`: `Any` — The value to map.
- `sources`: `OperationResult | None` = `None` — The bindings from the evaluation context.

**Returns:** `Iterable[T]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `cartesian_product_while_passing_the_bindings_around`, `self._values_returned_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._apply_mapping_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._apply_mapping_`

#### `CallWithExpressionArguments._rebuild_on_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1131-L1134`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1131-L1134) (4 LOC)

```python
def _rebuild_on_(self, *, child: CanBehaveLikeAVariable) -> MappedVariable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child`: `CanBehaveLikeAVariable` — The expression to apply this mapping to.

**Returns:** `MappedVariable` — This mapping applied to `child`.

**Implementation Details:**
- Key calls: `child._get_mapped_variable_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.MappedVariable._rebuild_on_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.MappedVariable._rebuild_on_`

#### `CallWithExpressionArguments._replace_child_field_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1136-L1153`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1136-L1153) (18 LOC)

```python
def _replace_child_field_(self, *, old_child: SymbolicExpression, new_child: SymbolicExpression) -> None
```

**Explanation:** Extends `UnaryExpression._replace_child_field_` to the expressions among
the arguments.

**Parameters:**
- `old_child`: `SymbolicExpression` — The old child expression.
- `new_child`: `SymbolicExpression` — The new child expression.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._expression_arguments_`
- Key calls: `self._expression_arguments_.apply_to_each_argument`, `isinstance`, `super()._replace_child_field_`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.UnaryExpression._replace_child_field_, krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.UnaryExpression._replace_child_field_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`

### Class `MappedVariableCacheItem`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L1157-L1171`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py#L1157-L1171) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

What identifies a mapped variable among those taken from one variable: two writings
of the same mapping give equal cache items.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mapping_type` | `type[MappedVariable]` | *(required)* | The mapping to create, e.g. `Attribute` or `Call`. |
| `constructor_arguments` | `CallArguments` | *(required)* | The arguments the mapping is constructed with, its child first. |

*No methods defined directly on this class (pure data/enum/marker class).*
