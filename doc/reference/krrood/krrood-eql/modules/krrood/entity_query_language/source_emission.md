[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.source_emission`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py) (336 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 15 classes, 0 top-level functions, 20 total functions/methods (20 active, 0 test-only, 0 unreferenced)

## Overview

Implements the `ast`-based `SourceEmitter` hierarchy converting live EQL condition expressions and rule branches back into idiomatic Python source ASTs (`ConditionEmissionContext`, `LiteralSourceEmitter`, `VariableSourceEmitter`, `AttributeSourceEmitter`, `ComparisonSourceEmitter`, `ConjunctionSourceEmitter`, `DisjunctionSourceEmitter`, `NegationSourceEmitter`, and `Refinement`/`Alternative`/`Next` branch emitters). Drives RDR Python-module serialization.

> **Module docstring:** Emitters that build the `ast` expression rebuilding an EQL condition, or a rule-
tree branch, in the syntax conditions and rule trees are authored in by hand.

## Contents

- **Classes:** [`ConditionEmissionContext`](#class-conditionemissioncontext) (0 methods), [`ConditionSourceEmitter`](#class-conditionsourceemitter) (0 methods), [`LiteralSourceEmitter`](#class-literalsourceemitter) (1 methods), [`VariableSourceEmitter`](#class-variablesourceemitter) (2 methods), [`AttributeSourceEmitter`](#class-attributesourceemitter) (1 methods), [`ComparisonSourceEmitter`](#class-comparisonsourceemitter) (2 methods), [`FactoryCallSourceEmitter`](#class-factorycallsourceemitter) (3 methods), [`ConnectiveSourceEmitter`](#class-connectivesourceemitter) (1 methods), [`ConjunctionSourceEmitter`](#class-conjunctionsourceemitter) (1 methods), [`DisjunctionSourceEmitter`](#class-disjunctionsourceemitter) (1 methods), [`NegationSourceEmitter`](#class-negationsourceemitter) (2 methods), [`BranchSourceEmitter`](#class-branchsourceemitter) (3 methods), [`RefinementBranchSourceEmitter`](#class-refinementbranchsourceemitter) (1 methods), [`AlternativeBranchSourceEmitter`](#class-alternativebranchsourceemitter) (1 methods), [`NextBranchSourceEmitter`](#class-nextbranchsourceemitter) (1 methods)

## Classes

### Class `ConditionEmissionContext`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L64-L72`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L64-L72) | **Bases:** `SourceEmissionContext` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 3 test

What the emitters of one generated condition source share.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable_names_by_id` | `dict[UUID, str]` | *(required)* | The source name of each bound variable, keyed by the variable's id. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConditionSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L79-L87`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L79-L87) | **Bases:** `SourceEmitter[NodeType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 5 test

The family of emitters for the nodes of a condition.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `ConditionEmissionContext` | *(required)* | The state shared by every emitter of the generated source. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LiteralSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L91-L99`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L91-L99) | **Bases:** `ConditionSourceEmitter[Literal]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Emits a literal as the value it holds.

#### `LiteralSourceEmitter.emit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L96-L99`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L96-L99) (4 LOC)

```python
def emit(self, *, subject: Literal) -> ast.expr
```

**Explanation (Inherited from `krrood.code_generation.source_emission.SourceEmitter.emit`):** Build the expression that rebuilds `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `Literal` — An object of `emitted_type`.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Implementation Details:**
- Key calls: `ValueSourceEmitter.emit_source`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.emit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.emit`

### Class `VariableSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L103-L122`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L103-L122) | **Bases:** `ConditionSourceEmitter[Variable]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Emits a bound variable as its source name.

#### `VariableSourceEmitter.can_emit_source_for_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L109-L119`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L109-L119) (11 LOC)

```python
@classmethod
def can_emit_source_for_object(cls, *, subject: Any, context: ConditionEmissionContext) -> bool
```

**Explanation:** Like `SourceEmitter.can_emit_source_for_object`, and only for a variable
`ConditionEmissionContext.variable_names_by_id` names.

**Parameters:**
- `subject`: `Any` — The object to rebuild.
- `context`: `ConditionEmissionContext` — The shared emission state.

**Returns:** `bool` — Whether `subject` is of `emitted_type`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().can_emit_source_for_object`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.can_emit_source_for_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.can_emit_source_for_object`

#### `VariableSourceEmitter.emit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L121-L122`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L121-L122) (2 LOC)

```python
def emit(self, *, subject: Variable) -> ast.expr
```

**Explanation (Inherited from `krrood.code_generation.source_emission.SourceEmitter.emit`):** Build the expression that rebuilds `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `Variable` — An object of `emitted_type`.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Implementation Details:**
- Key calls: `ast_load_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.emit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.emit`

### Class `AttributeSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L126-L135`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L126-L135) | **Bases:** `ConditionSourceEmitter[Attribute]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Emits an attribute access on the emitted expression it reads from.

#### `AttributeSourceEmitter.emit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L131-L135`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L131-L135) (5 LOC)

```python
def emit(self, *, subject: Attribute) -> ast.expr
```

**Explanation (Inherited from `krrood.code_generation.source_emission.SourceEmitter.emit`):** Build the expression that rebuilds `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `Attribute` — An object of `emitted_type`.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Implementation Details:**
- Key calls: `ast_attribute_access`, `self.emit_source`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.emit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.emit`

### Class `ComparisonSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L139-L162`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L139-L162) | **Bases:** `ConditionSourceEmitter[Comparator]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Emits a comparator as a comparison of its emitted operands.

#### `ComparisonSourceEmitter.can_emit_source_for_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L145-L155`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L145-L155) (11 LOC)

```python
@classmethod
def can_emit_source_for_object(cls, *, subject: Any, context: ConditionEmissionContext) -> bool
```

**Explanation:** Like `SourceEmitter.can_emit_source_for_object`, and only for a comparator
whose operation has a Python comparison operator.

**Parameters:**
- `subject`: `Any` — The object to rebuild.
- `context`: `ConditionEmissionContext` — The shared emission state.

**Returns:** `bool` — Whether `subject` is of `emitted_type`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().can_emit_source_for_object`, `super`, `ast_comparison_operator_class`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.can_emit_source_for_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.can_emit_source_for_object`

#### `ComparisonSourceEmitter.emit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L157-L162`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L157-L162) (6 LOC)

```python
def emit(self, *, subject: Comparator) -> ast.expr
```

**Explanation (Inherited from `krrood.code_generation.source_emission.SourceEmitter.emit`):** Build the expression that rebuilds `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `Comparator` — An object of `emitted_type`.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Implementation Details:**
- Key calls: `ast_compare`, `self.emit_source`, `ast_comparison_operator_class`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.emit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.emit`

### Class `FactoryCallSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L166-L194`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L166-L194) | **Bases:** `ConditionSourceEmitter[NodeType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Emits a node as a call of the factory that builds it on its emitted operands.

#### `FactoryCallSourceEmitter.factory`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L173-L176`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L173-L176) (4 LOC)

```python
@classproperty
@abstractmethod
def factory(cls) -> Callable[..., SymbolicExpression]
```

**Explanation:** The factory that builds a node of `emitted_type`.

**Returns:** `Callable[..., SymbolicExpression]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.source_emission.ConjunctionSourceEmitter.factory`, `krrood.entity_query_language.source_emission.DisjunctionSourceEmitter.factory`, `krrood.entity_query_language.source_emission.NegationSourceEmitter.factory`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:189 (FactoryCallSourceEmitter.emit)`

#### `FactoryCallSourceEmitter.factory_operands`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L179-L185`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L179-L185) (7 LOC)

```python
@abstractmethod
def factory_operands(self, *, subject: NodeType) -> list[SymbolicExpression]
```

**Explanation:** The operands `factory` is called on to rebuild `subject`.

**Parameters:**
- `subject`: `NodeType` — The node to rebuild.

**Returns:** `list[SymbolicExpression]` — The operands, in the order the factory takes them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.source_emission.ConnectiveSourceEmitter.factory_operands`, `krrood.entity_query_language.source_emission.NegationSourceEmitter.factory_operands`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:192 (FactoryCallSourceEmitter.emit)`

#### `FactoryCallSourceEmitter.emit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L187-L194`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L187-L194) (8 LOC)

```python
def emit(self, *, subject: NodeType) -> ast.expr
```

**Explanation (Inherited from `krrood.code_generation.source_emission.SourceEmitter.emit`):** Build the expression that rebuilds `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `NodeType` — An object of `emitted_type`.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Implementation Details:**
- Key calls: `ast_call`, `self.emit_source`, `self.factory_operands`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.emit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.emit`

### Class `ConnectiveSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L198-L204`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L198-L204) | **Bases:** `FactoryCallSourceEmitter[ConnectiveType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Emits a binary logical connective as a factory call on its two operands.

#### `ConnectiveSourceEmitter.factory_operands`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L203-L204`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L203-L204) (2 LOC)

```python
def factory_operands(self, *, subject: ConnectiveType) -> list[SymbolicExpression]
```

**Explanation (Inherited from `krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory_operands`):** The operands `factory` is called on to rebuild `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `ConnectiveType` — The node to rebuild.

**Returns:** `list[SymbolicExpression]` — The operands, in the order the factory takes them.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory_operands) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory_operands`

### Class `ConjunctionSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L208-L218`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L208-L218) | **Bases:** `ConnectiveSourceEmitter[AND]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Emits a conjunction as an `and_(...)` call.

#### `ConjunctionSourceEmitter.factory`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L214-L218`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L214-L218) (5 LOC)

```python
@classproperty
def factory(cls) -> Callable[..., SymbolicExpression]
```

**Explanation:** `krrood.entity_query_language.factories.and_`.

**Returns:** `Callable[..., SymbolicExpression]` — Returns `and_`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory`

### Class `DisjunctionSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L222-L232`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L222-L232) | **Bases:** `ConnectiveSourceEmitter[OR]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Emits a disjunction as an `or_(...)` call.

#### `DisjunctionSourceEmitter.factory`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L228-L232`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L228-L232) (5 LOC)

```python
@classproperty
def factory(cls) -> Callable[..., SymbolicExpression]
```

**Explanation:** `krrood.entity_query_language.factories.or_`.

**Returns:** `Callable[..., SymbolicExpression]` — Returns `or_`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory`

### Class `NegationSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L236-L249`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L236-L249) | **Bases:** `FactoryCallSourceEmitter[Not]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Emits a negation as a `not_(...)` call.

#### `NegationSourceEmitter.factory`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L242-L246`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L242-L246) (5 LOC)

```python
@classproperty
def factory(cls) -> Callable[..., SymbolicExpression]
```

**Explanation:** `krrood.entity_query_language.factories.not_`.

**Returns:** `Callable[..., SymbolicExpression]` — Returns `not_`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory`

#### `NegationSourceEmitter.factory_operands`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L248-L249`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L248-L249) (2 LOC)

```python
def factory_operands(self, *, subject: Not) -> list[SymbolicExpression]
```

**Explanation (Inherited from `krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory_operands`):** The operands `factory` is called on to rebuild `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `Not` — The node to rebuild.

**Returns:** `list[SymbolicExpression]` — The operands, in the order the factory takes them.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory_operands) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.factory_operands`

### Class `BranchSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L256-L294`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L256-L294) | **Bases:** `SourceEmitter[ConclusionSelectorType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 3 test

The family of emitters for the factory call that opens a rule-tree branch, such as
`refinement(condition)`, for the conclusion-selector type that added the branch.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `ConditionEmissionContext` | *(required)* | The state shared by every emitter of the generated source. |

#### `BranchSourceEmitter.factory`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L269-L272`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L269-L272) (4 LOC)

```python
@classproperty
@abstractmethod
def factory(cls) -> Callable[..., SymbolicExpression]
```

**Explanation:** The factory that adds a branch of `emitted_type`.

**Returns:** `Callable[..., SymbolicExpression]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.source_emission.RefinementBranchSourceEmitter.factory`, `krrood.entity_query_language.source_emission.AlternativeBranchSourceEmitter.factory`, `krrood.entity_query_language.source_emission.NextBranchSourceEmitter.factory`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:288 (BranchSourceEmitter.emit)`

#### `BranchSourceEmitter.can_emit_source_for_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L275-L284`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L275-L284) (10 LOC)

```python
@classmethod
def can_emit_source_for_object(cls, *, subject: Any, context: SourceEmissionContext) -> bool
```

**Explanation:** Whether `subject` is a branch added by a conclusion selector of
`emitted_type`.

**Parameters:**
- `subject`: `Any` — The object to rebuild.
- `context`: `SourceEmissionContext` — The shared emission state.

**Returns:** `bool` — Whether `subject` is of `emitted_type`.

**Implementation Details:**
- Key calls: `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.can_emit_source_for_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.can_emit_source_for_object`

#### `BranchSourceEmitter.emit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L286-L294`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L286-L294) (9 LOC)

```python
def emit(self, *, subject: ConclusionSelectorBranch) -> ast.expr
```

**Explanation (Inherited from `krrood.code_generation.source_emission.SourceEmitter.emit`):** Build the expression that rebuilds `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `ConclusionSelectorBranch` — An object of `emitted_type`.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Implementation Details:**
- Key calls: `ast_call`, `ConditionSourceEmitter.emit_source`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.emit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.emit`

### Class `RefinementBranchSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L298-L308`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L298-L308) | **Bases:** `BranchSourceEmitter[Refinement]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Emits a refinement branch as a `refinement(...)` call.

#### `RefinementBranchSourceEmitter.factory`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L304-L308`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L304-L308) (5 LOC)

```python
@classproperty
def factory(cls) -> Callable[..., SymbolicExpression]
```

**Explanation:** `krrood.entity_query_language.factories.refinement`.

**Returns:** `Callable[..., SymbolicExpression]` — Returns `refinement`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.source_emission.BranchSourceEmitter.factory) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.source_emission.BranchSourceEmitter.factory`

### Class `AlternativeBranchSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L312-L322`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L312-L322) | **Bases:** `BranchSourceEmitter[Alternative]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Emits an alternative branch as an `alternative(...)` call.

#### `AlternativeBranchSourceEmitter.factory`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L318-L322`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L318-L322) (5 LOC)

```python
@classproperty
def factory(cls) -> Callable[..., SymbolicExpression]
```

**Explanation:** `krrood.entity_query_language.factories.alternative`.

**Returns:** `Callable[..., SymbolicExpression]` — Returns `alternative`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.source_emission.BranchSourceEmitter.factory) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.source_emission.BranchSourceEmitter.factory`

### Class `NextBranchSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L326-L336`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L326-L336) | **Bases:** `BranchSourceEmitter[Next]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Emits a next-rule branch as a `next_rule(...)` call.

#### `NextBranchSourceEmitter.factory`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:L332-L336`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py#L332-L336) (5 LOC)

```python
@classproperty
def factory(cls) -> Callable[..., SymbolicExpression]
```

**Explanation:** `krrood.entity_query_language.factories.next_rule`.

**Returns:** `Callable[..., SymbolicExpression]` — Returns `next_rule`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.source_emission.BranchSourceEmitter.factory) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.source_emission.BranchSourceEmitter.factory`
