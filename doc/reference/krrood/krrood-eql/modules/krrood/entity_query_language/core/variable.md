[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.core.variable`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py) (583 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 11 classes, 0 top-level functions, 33 total functions/methods (32 active, 0 test-only, 1 unreferenced)

## Overview

Defines variable, literal, domain, and constructor-instantiation AST nodes: `VariableDomain` implementations (`ListedValues`, `ExistingValues`, `InstancesOfType` querying `SymbolGraph`, and `ExpressionDomain` ranging over dynamic expression values), `Variable`, `Literal`, `InstantiatedVariable` (evaluating factories/predicates over cartesian products of child variables), and `ExternallySetVariable` (populated by rule conclusions or deduction).

> **Module docstring:** This module defines variable and literal representations for the Entity Query Language.

It contains classes for simple variables, constant literals, and variables that are
instantiated from other expressions.

## Contents

- **Classes:** [`DomainValue`](#class-domainvalue) (0 methods), [`VariableDomain`](#class-variabledomain) (2 methods), [`ListedValues`](#class-listedvalues) (2 methods), [`ExistingValues`](#class-existingvalues) (1 methods), [`InstancesOfType`](#class-instancesoftype) (2 methods), [`ExpressionDomain`](#class-expressiondomain) (4 methods), [`CanHaveDomainSource`](#class-canhavedomainsource) (1 methods), [`Variable`](#class-variable) (7 methods), [`Literal`](#class-literal) (3 methods), [`InstantiatedVariable`](#class-instantiatedvariable) (9 methods), [`ExternallySetVariable`](#class-externallysetvariable) (2 methods)

## Classes

### Class `DomainValue`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L74-L87`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L74-L87) | **Bases:** `Generic[T]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

A value a variable takes, with the result it was found under.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `T` | *(required)* | The value the variable takes. |
| `sources` | `OperationResult` | *(required)* | The result the value was found under, whose bindings the variable's result keeps. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VariableDomain`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L90-L110`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L90-L110) | **Bases:** `ABC`, `Generic[T]` | **Class references:** 6 prod, 0 test

The values a `Variable` ranges over.

#### `VariableDomain.values_with_sources`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L96-L102`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L96-L102) (7 LOC)

```python
@abstractmethod
def values_with_sources(self, *, sources: OperationResult) -> Iterator[DomainValue[T]]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `sources`: `OperationResult` — The bindings the variable is evaluated under.

**Returns:** `Iterator[DomainValue[T]]` — Every value the variable takes under `sources`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.variable.ListedValues.values_with_sources`, `krrood.entity_query_language.core.variable.ExpressionDomain.values_with_sources`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:331 (Variable._evaluate__)`

#### `VariableDomain.listed_values`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L106-L110`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L106-L110) (5 LOC)

```python
@property
@abstractmethod
def listed_values(self) -> Iterable[T]
```

**Explanation:** The values that are known without evaluating any other expression, which are
none for a domain that depends on another expression.

**Returns:** `Iterable[T]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.variable.ListedValues.listed_values`, `krrood.entity_query_language.core.variable.ExpressionDomain.listed_values`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:360 (Variable._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:134 (VariableRule._domain_choice)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:520 (DomainValueExtractor.extract_from_literal)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:543 (DomainValueExtractor.extract_from_variable)`

### Class `ListedValues`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L114-L126`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L114-L126) | **Bases:** `ReEnterableLazyIterable[T]`, `VariableDomain[T]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A domain of given values, each read as it is in every evaluation.

#### `ListedValues.values_with_sources`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L119-L122`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L119-L122) (4 LOC)

```python
def values_with_sources(self, *, sources: OperationResult) -> Iterator[DomainValue[T]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `sources`: `OperationResult` — The bindings the variable is evaluated under.

**Returns:** `Iterator[DomainValue[T]]` — Every value the variable takes under `sources`.

**Implementation Details:**
- Key calls: `DomainValue`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.variable.VariableDomain.values_with_sources) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.variable.VariableDomain.values_with_sources`

#### `ListedValues.listed_values`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L125-L126`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L125-L126) (2 LOC)

```python
@property
def listed_values(self) -> Iterable[T]
```

**Explanation (Inherited from `krrood.entity_query_language.core.variable.VariableDomain.listed_values`):** The values that are known without evaluating any other expression, which are
none for a domain that depends on another expression.

Read-only property returning `self`.

**Returns:** `Iterable[T]` — Returns `self`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.variable.VariableDomain.listed_values) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.variable.VariableDomain.listed_values`

### Class `ExistingValues`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L130-L141`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L130-L141) | **Bases:** `ListedValues[T]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A domain whose values are read, in every evaluation that iterates it, through the
evaluation's `krrood.entity_query_language.ground_term.TermReader`, so a
value that does not exist in the evaluation, such as an object a state removes, is
left out.

#### `ExistingValues.__iter__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L138-L141`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L138-L141) (4 LOC)

```python
def __iter__(self) -> Iterator[T]
```

**Explanation (Inherited from `krrood.entity_query_language.cache_data.ReEnterableLazyIterable.__iter__`):** Iterate over the values, materializing them as they are iterated over.

This allows multiple iterations over the iterable simultaneously, and it also
allows for efficient access to previously materialized values.

When a re-iterable source has no iteration left in flight its live iterator is
released, so a source that only holds a heavy object in its suspended frame (for
example a location generator that deep-copied the world) does not keep it alive;
a later iteration recreates the source and skips the already-materialized
values.

Returns an iterator over the elements of this object.

**Returns:** `Iterator[T]` — An iterator over the values.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `EvaluationContext.current_term_reader().existing_values`, `EvaluationContext.current_term_reader`, `super().__iter__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.cache_data.ReEnterableLazyIterable.__iter__`
- Overridden by: `krrood.entity_query_language.core.variable.InstancesOfType.__iter__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:164 (InstancesOfType.__iter__)`

### Class `InstancesOfType`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L145-L173`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L145-L173) | **Bases:** `ExistingValues[T]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The domain of every instance of a type in the evaluation that iterates it: the
instances the live `krrood.symbol_graph.symbol_graph.SymbolGraph` holds that
exist in the evaluation, then those the evaluation adds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type_` | `type[T]` | *(required)* | The type whose instances make up the domain. |

#### `InstancesOfType.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L157-L160`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L157-L160) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the lazy domain of an `InstancesOfType` descriptor by binding its iterable to `SymbolGraph().get_instances_of_type(type_=self.type_)` via `self.set_iterable(...)`. This connects untethered `Symbol` variables directly to all live instances currently tracked by the process-wide `SymbolGraph`.

**Implementation Details:**
- Key calls: `self.set_iterable`, `SymbolGraph().get_instances_of_type`, `SymbolGraph`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `InstancesOfType.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L162-L173`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L162-L173) (12 LOC)

```python
def __iter__(self) -> Iterator[T]
```

**Explanation (Inherited from `krrood.entity_query_language.cache_data.ReEnterableLazyIterable.__iter__`):** Iterate over the values, materializing them as they are iterated over.

This allows multiple iterations over the iterable simultaneously, and it also
allows for efficient access to previously materialized values.

When a re-iterable source has no iteration left in flight its live iterator is
released, so a source that only holds a heavy object in its suspended frame (for
example a location generator that deep-copied the world) does not keep it alive;
a later iteration recreates the source and skips the already-materialized
values.

Returns an iterator over the elements of this object.

**Returns:** `Iterator[T]` — An iterator over the values.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Delegates partially to `super()`.
- Key calls: `EvaluationContext.current_term_reader().added_instances_of`, `EvaluationContext.current_term_reader`, `id`, `super().__iter__`, `super`, `existing_ids.add`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.variable.ExistingValues.__iter__, krrood.entity_query_language.cache_data.ReEnterableLazyIterable.__iter__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.variable.ExistingValues.__iter__`, `krrood.entity_query_language.cache_data.ReEnterableLazyIterable.__iter__`

### Class `ExpressionDomain`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L177-L234`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L177-L234) | **Bases:** `VariableDomain[T]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 0 test

The domain of the elements, for each binding of an expression, of the value it
evaluates to, that are instances of a type.

A value declared as one value, or of undeclared kind and not a collection, is its
only element. A value that is `None` has no elements.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `CanBehaveLikeAVariable` | *(required)* | The expression whose values hold the domain's values. |
| `element_type` | `type[T] \| Callable \| None` | `None` | The type the values are instances of, or no type filter when it is not a class. |

#### `ExpressionDomain.values_with_sources`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L196-L207`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L196-L207) (12 LOC)

```python
def values_with_sources(self, *, sources: OperationResult) -> Iterator[DomainValue[T]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `sources`: `OperationResult` — The bindings the variable is evaluated under.

**Returns:** `Iterator[DomainValue[T]]` — Every value the variable takes under `sources`.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.expression._evaluate_`, `self._elements_in_value_`, `isclass`, `InstanceFilteredDomain`, `DomainValue`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.variable.VariableDomain.values_with_sources) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.variable.VariableDomain.values_with_sources`

#### `ExpressionDomain._elements_in_value_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L209-L223`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L209-L223) (15 LOC)

```python
def _elements_in_value_(self, *, value: Any) -> Iterable[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A value the expression evaluated to.

**Returns:** `Iterable[T]` — The elements of the value: the value's own when the expression is declared to hold a collection, or is of undeclared kind and the value is a collection, else the value alone.

**Implementation Details:**
- Key calls: `is_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:200 (ExpressionDomain.values_with_sources)`

#### `ExpressionDomain.declared_element_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L226-L230`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L226-L230) (5 LOC)

```python
@property
def declared_element_type(self) -> Any
```

**Explanation:** The type the expression is declared to hold its elements as.

**Returns:** `Any` — Returns `CollectionKind.declared_element_type(annotation=self.expression._type_)`.

**Implementation Details:**
- Key calls: `CollectionKind.declared_element_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:316 (Variable._update_domain_)`

#### `ExpressionDomain.listed_values`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L233-L234`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L233-L234) (2 LOC)

```python
@property
def listed_values(self) -> Iterable[T]
```

**Explanation (Inherited from `krrood.entity_query_language.core.variable.VariableDomain.listed_values`):** The values that are known without evaluating any other expression, which are
none for a domain that depends on another expression.

Read-only property returning `()`.

**Returns:** `Iterable[T]` — Returns `()`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.variable.VariableDomain.listed_values) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.variable.VariableDomain.listed_values`

### Class `CanHaveDomainSource`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L238-L257`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L238-L257) | **Bases:** `CanBehaveLikeAVariable[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 3 prod, 0 test

A superclass for variables that can have a domain source.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_type_` | `type[T] \| Callable` | `field(kw_only=True, default=None)` | The values type of the variable.  (The value of `T`) |
| `_domain_source_` | `DomainSource \| None` | `field(default=None, kw_only=True)` | The source type of the domain (e.g., EXPLICIT, DEDUCED, ...etc.). |

#### `CanHaveDomainSource.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L255-L257`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L255-L257) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Post-initialization hook for domain-backed expressions that sets `self._var_ = self` before delegating to `super().__post_init__()`. Marks the expression as its own variable anchor so type inference and selection treat it as a primary selectable.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._var_`
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`
- Overridden by: `krrood.entity_query_language.core.variable.Variable.__post_init__`, `krrood.entity_query_language.core.variable.Literal.__post_init__`, `krrood.entity_query_language.core.variable.InstantiatedVariable.__post_init__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:289 (Variable.__post_init__)`

### Class `Variable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L262-L363`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L262-L363) | **Bases:** `CanHaveDomainSource[T]` | **Decorators:** `@monitored`, `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 50 prod, 8 test

An atomic expression of EQL that has a domain of possible values.

It can be evaluated to yield values from its domain. A domain that is an expression
is read as an `ExpressionDomain` of the variable's `_type_`, and a
variable given no type takes the type the expression declares its elements as.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_domain_` | `DomainType \| VariableDomain[T]` | `field(default_factory=list)` | The domain as given, or as last given to `_update_domain_`. |
| `_values_domain_` | `VariableDomain[T]` | `field(init=False, default_factory=ExistingValues, repr=False)` | The values the variable ranges over, read from `_domain_`. |
| `_domain_source_` | `DomainSource` | `field(init=False, default=DomainSource.EXPLICIT)` | The source of the domain for Variable is always EXPLICIT. |

#### `Variable.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L288-L291`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L288-L291) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Completes `Variable` initialization by calling `super().__post_init__()` and passing `self._domain_` to `self._update_domain_(domain=self._domain_)`. Normalizes raw iterables, `SymbolGraph` domains, or nested `SymbolicExpression` domains into the internal domain source representation.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._update_domain_`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.variable.CanHaveDomainSource.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`
- Overridden by: `krrood.entity_query_language.core.variable.Literal.__post_init__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:394 (Literal.__post_init__)`

#### `Variable._listed_values_type_`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L294-L298`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L294-L298) (5 LOC)

```python
@classproperty
def _listed_values_type_(cls) -> type[ListedValues]
```

**Explanation:** The domain that given values are read as.

**Returns:** `type[ListedValues]` — Returns `ExistingValues`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.variable.Literal._listed_values_type_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:318 (Variable._update_domain_)`

#### `Variable._update_domain_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L300-L321`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L300-L321) (22 LOC)

```python
def _update_domain_(self, *, domain: DomainType | VariableDomain[T]) -> None
```

**Explanation:** Range the variable over `domain` instead of its current domain.

A value that is not a collection is the only value of the domain.

**Parameters:**
- `domain`: `DomainType | VariableDomain[T]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._domain_`, `self._type_`, `self._values_domain_`
- Key calls: `isinstance`, `ExpressionDomain`, `self._update_children_`, `self._listed_values_type_`, `self._values_domain_.set_iterable`, `is_iterable`, `tuple`, `domain_expression._remove_parent_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:291 (Variable.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:516 (Match._create_or_update_variable_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:550 (Match._select_satisfying_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py:61 (GuardCondition.holds_for)`
- Test references: `test/krrood_test/test_eql_rdr/test_backward_inference.py:431 (test_guard_expressions_evaluate_to_plain_values_never_operation_results)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:435 (test_guard_expressions_evaluate_to_plain_values_never_operation_results)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:440 (test_guard_expressions_evaluate_to_plain_values_never_operation_results)`

#### `Variable._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L323-L335`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L323-L335) (13 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Yield an OperationResult for each value of the domain.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._values_domain_.values_with_sources`, `self._build_operation_result_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

#### `Variable._expression_read_from_`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L338-L345`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L338-L345) (8 LOC)

```python
@property
def _expression_read_from_(self) -> CanBehaveLikeAVariable | None
```

**Explanation:** Overrides `CanBehaveLikeAVariable._expression_read_from_`: the expression
a domain that is one reads the variable's values from.

**Returns:** `CanBehaveLikeAVariable | None`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.CanBehaveLikeAVariable._expression_read_from_`

#### `Variable._replace_child_field_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L347-L353`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L347-L353) (7 LOC)

```python
def _replace_child_field_(self, *, old_child: SymbolicExpression, new_child: SymbolicExpression)
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`):** Replace every child field that holds *old_child* with *new_child*.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `old_child`: `SymbolicExpression` — The old child expression.
- `new_child`: `SymbolicExpression` — The new child expression.

**Implementation Details:**
- Mutates state: `self._domain_`, `self._values_domain_`
- Key calls: `ExpressionDomain`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`

#### `Variable._name_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L356-L363`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L356-L363) (8 LOC)

```python
@cached_property
def _name_(self) -> str
```

**Explanation:** Cached property producing a concise human-readable name for a `Variable`. Returns `self._type_.__name__` when `_type_` is declared; otherwise it peeks at the first element of `self._values_domain_.listed_values` to format `Variable(<ElementType>, ...)`, falling back to `Variable()` when the domain is empty.

**Returns:** `str` — The name of this symbolic expression.

**Implementation Details:**
- Key calls: `next`, `iter`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 9, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.Selectable._name_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`
- Overridden by: `krrood.entity_query_language.core.variable.Literal._name_`
- Cross-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:118 (SceneObject.named_by)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:408 (Literal._name_)`

### Class `Literal`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L367-L408`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L367-L408) | **Bases:** `Variable[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 50 prod, 28 test

Literals are variables that do not necessarily have a type but they must have a
domain.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_value_` | `T` | `field(kw_only=True)` | The value of the literal. |
| `_domain_` | `list[T]` | `field(init=False, repr=False)` | The domain of the literal.  It is constructed from the `_value_` and is always a singleton iterable. |
| `_name__` | `str \| None` | `field(default=None, kw_only=True)` | The name to use for the variable. |

#### `Literal.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L390-L394`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L390-L394) (5 LOC)

```python
def __post_init__(self)
```

**Explanation:** Wraps the constant `self._value_` in a single-element list `[self._value_]` as `self._domain_` before invoking `super().__post_init__()`. Treating literals as single-element variables lets them participate uniformly in expression binding and unification.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._domain_`
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.variable.Variable.__post_init__, krrood.entity_query_language.core.variable.CanHaveDomainSource.__post_init__, krrood.entity_query_language.core.base_expressions.Selectable.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.variable.Variable.__post_init__`, `krrood.entity_query_language.core.variable.CanHaveDomainSource.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`

#### `Literal._listed_values_type_`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L397-L402`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L397-L402) (6 LOC)

```python
@classproperty
def _listed_values_type_(cls) -> type[ListedValues]
```

**Explanation:** The literal's value is read even in an evaluation in which it does not exist,
since a literal names one object rather than ranging over a domain.

**Returns:** `type[ListedValues]` — Returns `ListedValues`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.variable.Variable._listed_values_type_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.variable.Variable._listed_values_type_`

#### `Literal._name_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L405-L408`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L405-L408) (4 LOC)

```python
@cached_property
def _name_(self) -> str
```

**Explanation:** Computes and returns the `_name_` value via `super`.

**Returns:** `str` — The name of this symbolic expression.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 0)
- Overrides: `krrood.entity_query_language.core.variable.Variable._name_`, `krrood.entity_query_language.core.base_expressions.Selectable._name_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:1041 (AttributeMatch.name_from_variable_access_path)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:215 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:200 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:198 (QueryGraph.get_expression_name)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1235 (SelectedAttributesParameters.variables)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1234 (SelectedAttributesParameters.variables)` (+2 more)

### Class `InstantiatedVariable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L413-L560`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L413-L560) | **Bases:** `MultiArityExpressionThatPerformsACartesianProduct`, `CanHaveDomainSource[T]`, `HasFactoryAndKwargs[T]`, `GroundTermExpression[CallTerm, T]` | **Decorators:** `@monitored`, `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 45 prod, 4 test

A variable which does not have an explicit domain, but builds its values by calling
`_factory_` with the `_kwargs_` that are provided.

The `_kwargs_` are variables that can be used to generate combinations of bindings
to create instances for each combination. By definition this variable is inferred.
It also represents Predicates and symbolic functions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_factory_` | `Callable[..., T]` | `field(kw_only=True)` | The callable that builds the values this variable binds, such as a type, a factory method or a symbolic function. |
| `_declared_factory_` | `Callable[..., Any] \| None` | `field(default=None, kw_only=True)` | The callable as the query states it: the decorated function for a `krrood.entity_query_language.predicate.symbolic_function`, otherwise `_factory_` when not given. |
| `_type_` | `type[T] \| None` | `field(default=None, kw_only=True)` | The type of the values this variable binds (the value of `T`), always a type.  When not given, it is the type `_factory_` builds (see `krrood.patterns.factory_and_kwargs.HasFactoryAndKwargs._type_built_by_`). |
| `_child_variables_` | `dict[str, SymbolicExpression]` | `field(default_factory=dict, init=False, repr=False)` | A dictionary mapping child variable names to variables, these are from the _kwargs_ dictionary. |
| `_domain_source_` | `DomainSource` | `field(init=False, default=DomainSource.DEDUCTION)` | The source of the domain for InstantiatedVariable is always DEDUCED. |

#### `InstantiatedVariable.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L462-L479`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L462-L479) (18 LOC)

```python
def __post_init__(self)
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._declared_factory_`, `self._operation_children_`, `self._type_`
- Key calls: `super().__post_init__`, `super`, `tuple`, `self._child_variables_.values`, `self._update_child_variables_from_kwargs_`, `isinstance`, `ResultTypeIsNotAType`, `ResultTypeCannotBeDetermined`, `self._type_built_by_`
- Raises: `ResultTypeCannotBeDetermined` (If no `_type_` is given and `_factory_` names no type it builds.); `ResultTypeIsNotAType` (If the given `_type_` is not a type.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.MultiArityExpression.__post_init__, krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__, krrood.entity_query_language.core.variable.CanHaveDomainSource.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.MultiArityExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.variable.CanHaveDomainSource.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`

#### `InstantiatedVariable._update_child_variables_from_kwargs_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L481-L488`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L481-L488) (8 LOC)

```python
def _update_child_variables_from_kwargs_(self)
```

**Explanation:** Set the child variables from the kwargs dictionary.

**Implementation Details:**
- Key calls: `self._kwargs_.items`, `SymbolicExpression._as_operand_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:476 (InstantiatedVariable.__post_init__)`

#### `InstantiatedVariable._ground_term_operands_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L491-L492`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L491-L492) (2 LOC)

```python
@property
def _ground_term_operands_(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Read-only property returning `tuple(self._child_variables_.values())`.

**Returns:** `tuple[SymbolicExpression, ...]` — The expressions whose values are the arguments of the ground term.

**Implementation Details:**
- Key calls: `tuple`, `self._child_variables_.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_operands_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_operands_`

#### `InstantiatedVariable._ground_term_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L494-L500`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L494-L500) (7 LOC)

```python
def _ground_term_(self, *, operand_values: tuple[Any, ...]) -> CallTerm
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `operand_values`: `tuple[Any, ...]` — One value of each of `_ground_term_operands_`, in the same order.

**Returns:** `CallTerm` — The ground term this expression reads for *operand_values*.

**Implementation Details:**
- Key calls: `CallTerm.from_call`, `CallArguments`, `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTermExpression._ground_term_`

#### `InstantiatedVariable._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L502-L509`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L502-L509) (8 LOC)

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
- Key calls: `self._instantiate_using_child_variables_and_yield_results_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

#### `InstantiatedVariable._instantiate_using_child_variables_and_yield_results_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L511-L536`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L511-L536) (26 LOC)

```python
def _instantiate_using_child_variables_and_yield_results_(self, *, sources: OperationResult) -> Iterator[OperationResult]
```

**Explanation:** Evaluates an `InstantiatedVariable` (such as an `inference(...)` rule head) by streaming combinations of bound child variables from `self._evaluate_product_(sources=sources)`. For each combination, it collects keyword arguments for every child variable present in `child_result.bindings` (omitting unbound optional arguments so defaults apply), constructs the instance through `EvaluationContext.current_value_of_term(term=CallTerm.from_call(...))`, merges `{self._id_: instance}` with `child_result.bindings`, and yields a linked `OperationResult` with `previous_operation_result = child_result`.

**Contract (Docstring):** Create new instances of the variable type and using as keyword arguments the
child variables values.

**Parameters:**
- `sources`: `OperationResult`

**Returns:** `Iterator[OperationResult]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._evaluate_product_`, `self._child_variables_.items`, `EvaluationContext.current_value_of_term`, `CallTerm.from_call`, `CallArguments`, `self._build_operation_result_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:507 (InstantiatedVariable._evaluate__)`

#### `InstantiatedVariable._replace_child_field_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L538-L546`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L538-L546) (9 LOC)

```python
def _replace_child_field_(self, *, old_child: SymbolicExpression, new_child: SymbolicExpression)
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`):** Replace every child field that holds *old_child* with *new_child*.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `old_child`: `SymbolicExpression` — The old child expression.
- `new_child`: `SymbolicExpression` — The new child expression.

**Implementation Details:**
- Key calls: `self._child_variables_.items`, `MultiArityExpressionThatPerformsACartesianProduct._replace_child_field_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.MultiArityExpression._replace_child_field_, krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.MultiArityExpression._replace_child_field_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`

#### `InstantiatedVariable._name_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L549-L550`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L549-L550) (2 LOC)

```python
@cached_property
def _name_(self)
```

**Explanation:** Cached property returning `self._factory_.__name__`.

**Returns:** The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.core.base_expressions.MultiArityExpression._name_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`, `krrood.entity_query_language.core.base_expressions.Selectable._name_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1098 (Query._name_)`
- Test references: `test/krrood_test/test_eql/test_core/test_instantiated_variable_type_and_factory.py:99 (test_symbolic_function_is_named_after_its_function)`

#### `InstantiatedVariable.apply_mapping_on_external_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L552-L560`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L552-L560) (9 LOC)

```python
def apply_mapping_on_external_root(self, *args, **kwargs: dict[str, Any]) -> Any
```

**Explanation:** Invokes `self._factory_(*args, **kwargs)` directly to construct a value using this instantiated variable's underlying factory callable outside standard query evaluation. Provides a uniform external-application hook parallel to `MappedVariable.apply_mapping_on_external_root`.

**Contract (Docstring):** Build a value with this variable's factory from the given arguments.

**Parameters:**
- `*args` — Positional arguments for the factory.
- `**kwargs`: `dict[str, Any]` — Keyword arguments for the factory.

**Returns:** `Any` — The built value.

**Implementation Details:**
- Key calls: `self._factory_`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 13)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/plan_transformations.py:359 (OpenDrawerBeforeMoveAndPickUp._pick_up_target_shared_by_candidates_of)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:362 (OpenDrawerBeforeMoveAndPickUp._pick_up_target_shared_by_candidates_of)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:253 (AggregationStatistic.apply_mapping)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:290 (compute_aggregation_statistics)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:345 (FeatureExtractor.apply_mapping)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:338 (FeatureExtractor.apply_mapping)` (+2 more)
- Test references: `test/krrood_test/test_eql/test_core/test_access_path_values.py:31 (test_chain_of_attributes_reaches_its_value)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:49 (test_chain_through_an_index_by_a_value_reaches_its_value)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:72 (test_chain_through_an_index_by_an_expression_has_no_single_value)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:89 (test_chain_through_a_flattened_attribute_has_no_single_value)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:107 (test_chain_through_a_flattened_attribute_is_rejected_whatever_the_collection_holds)` (+8 more)

### Class `ExternallySetVariable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L564-L583`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L564-L583) | **Bases:** `CanHaveDomainSource[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 8 prod, 0 test

A variable that is externally set by another expression or another part of the
application and can be used in the query language.

#### `ExternallySetVariable._replace_child_field_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L570-L573`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L570-L573) (4 LOC)

```python
def _replace_child_field_(self, *, old_child: SymbolicExpression, new_child: SymbolicExpression)
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`):** Replace every child field that holds *old_child* with *new_child*.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `old_child`: `SymbolicExpression` — The old child expression.
- `new_child`: `SymbolicExpression` — The new child expression.

**Implementation Details:**
- Key calls: `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`

#### `ExternallySetVariable._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L575-L583`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py#L575-L583) (9 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** As this variable is externally set, it does not produce any results on its own,
it just yields from an empty list to indicate that it has no results.

It's important to note that this function will only be called when `_evaluate_`
is called, and there's no value in the bindings `sources` for this variable.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
