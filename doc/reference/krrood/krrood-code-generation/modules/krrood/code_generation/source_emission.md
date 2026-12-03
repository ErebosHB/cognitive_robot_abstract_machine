[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.source_emission`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py) (248 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 11 classes, 0 top-level functions, 16 total functions/methods (16 active, 0 test-only, 0 unreferenced)

## Overview

Defines an extensible specificity-ranked AST emitter hierarchy rooted at `SourceEmitter[EmittedType]` (combining `SubClassSafeGeneric` and `SpecificityRankedAlternative`) and `SourceEmissionContext`. Ships the `ValueSourceEmitter` family covering `None`, `bool`, `int`, `float`, `str` constants (excluding `Enum` subclasses from constant emission), `Enum` members, and recursive dataclass constructor calls while recording `referenced_types`.

> **Module docstring:** Families of emitters that build the `ast` expression rebuilding an
object: each concrete emitter binds the type it handles, and its family picks
the one with the most specific type that applies to a subject.

## Contents

- **Classes:** [`SourceEmissionContext`](#class-sourceemissioncontext) (0 methods), [`SourceEmitter`](#class-sourceemitter) (9 methods), [`ValueSourceEmitter`](#class-valuesourceemitter) (2 methods), [`ConstantSourceEmitter`](#class-constantsourceemitter) (2 methods), [`NoneSourceEmitter`](#class-nonesourceemitter) (0 methods), [`BoolSourceEmitter`](#class-boolsourceemitter) (0 methods), [`IntSourceEmitter`](#class-intsourceemitter) (0 methods), [`FloatSourceEmitter`](#class-floatsourceemitter) (0 methods), [`StrSourceEmitter`](#class-strsourceemitter) (0 methods), [`EnumSourceEmitter`](#class-enumsourceemitter) (1 methods), [`DataclassSourceEmitter`](#class-dataclasssourceemitter) (2 methods)

## Classes

### Class `SourceEmissionContext`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L38-L43`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L38-L43) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 5 test

What the emitters of one generated source share.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `referenced_types` | `set[type]` | `field(default_factory=set)` | The types the emitted source names, which the generated module has to import. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SourceEmitter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L50-L135`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L50-L135) | **Bases:** `Generic[EmittedType]`, `SubClassSafeGeneric`, `SpecificityRankedAlternative`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Builds the expression that rebuilds a subject of its bound type, within
a family of emitters that `emit_source` chooses from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `SourceEmissionContext` | *(required)* | The state shared by every emitter of the generated source. |

#### `SourceEmitter.emitted_type`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L60-L62`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L60-L62) (3 LOC)

```python
@classproperty
def emitted_type(cls) -> type
```

**Explanation:** The type of the subjects this emitter handles.

**Returns:** `type` — Returns `cls.get_type_of_generic_parameter(parameter=EmittedType)`.

**Implementation Details:**
- Key calls: `cls.get_type_of_generic_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:92 (SourceEmitter.specificity)`, `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:113 (SourceEmitter.can_emit_source_for_object)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:283 (BranchSourceEmitter.can_emit_source_for_object)`
- Test references: `test/krrood_test/test_code_generation/test_source_emission.py:84 (test_supported_scalar_types_are_the_types_the_scalar_emitters_bind)`, `test/krrood_test/test_eql/test_core/test_condition_source_emission.py:88 (test_every_conclusion_selector_has_a_branch_emitter)`

#### `SourceEmitter.family`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L65-L70`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L65-L70) (6 LOC)

```python
@classproperty
def family(cls) -> type[SourceEmitter]
```

**Explanation:** The direct subclass of `SourceEmitter` this emitter descends
from, whose concrete subclasses `emit_source` chooses from.

**Returns:** `type[SourceEmitter]` — Returns `next((ancestor for ancestor in cls.__mro__ if SourceEmitter in ancestor.__bases__))`.

**Implementation Details:**
- Key calls: `next`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 4)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:78 (SourceEmitter.alternatives)`, `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:101 (SourceEmitter.unsupported_subject_error)`
- Test references: `test/krrood_test/test_code_generation/test_source_emission.py:131 (test_value_emitter_belongs_to_the_value_family)`, `test/krrood_test/test_eql/test_core/test_condition_source_emission.py:62 (test_emitting_a_variable_without_a_source_name_raises)`, `test/krrood_test/test_eql/test_core/test_condition_source_emission.py:67 (test_condition_emitter_belongs_to_the_condition_family)`, `test/krrood_test/test_eql/test_core/test_condition_source_emission.py:76 (test_branch_emitter_belongs_to_the_branch_family)`

#### `SourceEmitter.alternatives`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L73-L80`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L73-L80) (8 LOC)

```python
@classmethod
def alternatives(cls) -> list[type[SourceEmitter]]
```

**Explanation:** Like `SpecificityRankedAlternative.alternatives`, but the
concrete subclasses of `family` that bind the emitted type.

**Returns:** `list[type[SourceEmitter]]` — The concrete alternative subclasses of this family, transitively, with abstract family bases excluded.

**Implementation Details:**
- Key calls: `concrete_subclasses`, `isinstance`, `emitter.get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRankedAlternative.alternatives`
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:152 (ValueSourceEmitter.supported_scalar_types)`
- Test references: `test/krrood_test/test_eql/test_core/test_condition_source_emission.py:88 (test_every_conclusion_selector_has_a_branch_emitter)`, `test/krrood_test/test_patterns/test_specificity_rule.py:175 (test_alternatives_are_the_concrete_rules_of_the_family)`

#### `SourceEmitter.guard`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L83-L85`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L83-L85) (3 LOC)

```python
@classproperty
def guard(cls) -> Callable[..., bool]
```

**Explanation:** `can_emit_source_for_object`.

**Returns:** `Callable[..., bool]` — Returns `cls.can_emit_source_for_object`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRankedAlternative.guard) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRankedAlternative.guard`

#### `SourceEmitter.specificity`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L88-L92`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L88-L92) (5 LOC)

```python
@classproperty
def specificity(cls) -> int
```

**Explanation:** Like `SpecificityRankedAlternative.specificity`, but the class
depth of `emitted_type`, so the emitter of the most specific type
that applies wins.

**Returns:** `int` — Returns `mro_depth(cls.emitted_type)`.

**Implementation Details:**
- Key calls: `mro_depth`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRankedAlternative.specificity`
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:166 (SpecificityRankedAlternative.most_applicable)`

#### `SourceEmitter.unsupported_subject_error`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L95-L101`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L95-L101) (7 LOC)

```python
@classmethod
def unsupported_subject_error(cls, *, subject: Any) -> Exception
```

**Explanation:** The error raised when no emitter of the family applies to a subject.

**Parameters:**
- `subject`: `Any` — The subject no emitter applies to.

**Returns:** `Exception` — The error to raise.

**Implementation Details:**
- Key calls: `NoApplicableSourceEmitterError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.code_generation.source_emission.ValueSourceEmitter.unsupported_subject_error`
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:126 (SourceEmitter.emit_source)`

#### `SourceEmitter.can_emit_source_for_object`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L104-L113`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L104-L113) (10 LOC)

```python
@classmethod
def can_emit_source_for_object(cls, *, subject: Any, context: SourceEmissionContext) -> bool
```

**Explanation:** Whether this emitter can rebuild `subject`.

**Parameters:**
- `subject`: `Any` — The object to rebuild.
- `context`: `SourceEmissionContext` — The shared emission state.

**Returns:** `bool` — Whether `subject` is of `emitted_type`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `krrood.code_generation.source_emission.ConstantSourceEmitter.can_emit_source_for_object`, `krrood.code_generation.source_emission.DataclassSourceEmitter.can_emit_source_for_object`, `krrood.entity_query_language.source_emission.VariableSourceEmitter.can_emit_source_for_object`, `krrood.entity_query_language.source_emission.ComparisonSourceEmitter.can_emit_source_for_object`, `krrood.entity_query_language.source_emission.BranchSourceEmitter.can_emit_source_for_object`
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:85 (SourceEmitter.guard)`, `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:176 (ConstantSourceEmitter.can_emit_source_for_object)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:117 (VariableSourceEmitter.can_emit_source_for_object)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:153 (ComparisonSourceEmitter.can_emit_source_for_object)`

#### `SourceEmitter.emit_source`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L116-L127`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L116-L127) (12 LOC)

```python
@classmethod
def emit_source(cls, *, subject: Any, context: SourceEmissionContext) -> ast.expr
```

**Explanation:** Build the expression that rebuilds `subject` with the emitter of
`family` whose type is the most specific among those that apply.

**Parameters:**
- `subject`: `Any` — The object to rebuild.
- `context`: `SourceEmissionContext` — The shared emission state.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Implementation Details:**
- Key calls: `emitter(context=context).emit`, `emitter`, `cls.unsupported_subject_error`, `cls.most_applicable`
- Raises: `cls.unsupported_subject_error`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py:90 (DataclassConstructorSerializer.to_source)`, `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:242 (DataclassSourceEmitter.emit)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:105 (RuleTreeSourceEmitter.emit_rule_body)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:113 (RuleTreeSourceEmitter.emit_rule_body)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:223 (RippleDownRulesSerializer.to_source)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:97 (LiteralSourceEmitter.emit)` (+5 more)
- Test references: `test/krrood_test/test_code_generation/test_source_emission.py:60 (test_emitted_value_evaluates_back_to_the_value)`, `test/krrood_test/test_code_generation/test_source_emission.py:74 (test_emitting_an_enum_member_references_its_enum_type)`, `test/krrood_test/test_code_generation/test_source_emission.py:105 (test_emitted_dataclass_rebuilds_an_equal_instance_and_references_its_types)`, `test/krrood_test/test_code_generation/test_source_emission.py:123 (test_emitting_a_value_no_emitter_applies_to_raises)`, `test/krrood_test/test_eql/test_core/test_condition_source_emission.py:46 (test_emitted_condition_reads_as_the_authored_condition)` (+1 more)

#### `SourceEmitter.emit`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L130-L135`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L130-L135) (6 LOC)

```python
@abstractmethod
def emit(self, *, subject: EmittedType) -> ast.expr
```

**Explanation:** Build the expression that rebuilds `subject`.

**Parameters:**
- `subject`: `EmittedType` — An object of `emitted_type`.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.code_generation.source_emission.ConstantSourceEmitter.emit`, `krrood.code_generation.source_emission.EnumSourceEmitter.emit`, `krrood.code_generation.source_emission.DataclassSourceEmitter.emit`, `krrood.entity_query_language.source_emission.LiteralSourceEmitter.emit`, `krrood.entity_query_language.source_emission.VariableSourceEmitter.emit`, `krrood.entity_query_language.source_emission.AttributeSourceEmitter.emit`, `krrood.entity_query_language.source_emission.ComparisonSourceEmitter.emit`, `krrood.entity_query_language.source_emission.FactoryCallSourceEmitter.emit` (+1 more)
- Polymorphic/dynamic production references: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:127 (SourceEmitter.emit_source)`

### Class `ValueSourceEmitter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L142-L162`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L142-L162) | **Bases:** `SourceEmitter[EmittedType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 7 test

The family of emitters for plain values: `None`, scalars, enum members
and dataclass instances made of these.

#### `ValueSourceEmitter.supported_scalar_types`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L147-L155`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L147-L155) (9 LOC)

```python
@classproperty
def supported_scalar_types(cls) -> tuple[type, ...]
```

**Explanation:** The scalar types the family emits, besides `None` and dataclass
instances.

**Returns:** `tuple[type, ...]` — Returns `tuple((emitter.emitted_type for emitter in ValueSourceEmitter.alternatives() if issubclass(emitter, (ConstantSourceEmitter, EnumSourceEmitter)) and emitter is not NoneSourceEmitter`.

**Implementation Details:**
- Key calls: `tuple`, `ValueSourceEmitter.alternatives`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py:84 (DataclassConstructorSerializer.supported_scalar_types)`, `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:162 (ValueSourceEmitter.unsupported_subject_error)`
- Test references: `test/krrood_test/test_code_generation/test_source_emission.py:83 (test_supported_scalar_types_are_the_types_the_scalar_emitters_bind)`

#### `ValueSourceEmitter.unsupported_subject_error`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L158-L162`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L158-L162) (5 LOC)

```python
@classmethod
def unsupported_subject_error(cls, *, subject: Any) -> Exception
```

**Explanation:** Like `SourceEmitter.unsupported_subject_error`, but the
`ObjectNotSerializableError` that names the supported scalar
types.

**Parameters:**
- `subject`: `Any` — The subject no emitter applies to.

**Returns:** `Exception` — The error to raise.

**Implementation Details:**
- Key calls: `ObjectNotSerializableError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.unsupported_subject_error) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.unsupported_subject_error`

### Class `ConstantSourceEmitter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L166-L181`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L166-L181) | **Bases:** `ValueSourceEmitter[EmittedType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Emits a value that is written as a Python constant.

#### `ConstantSourceEmitter.can_emit_source_for_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L170-L178`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L170-L178) (9 LOC)

```python
@classmethod
def can_emit_source_for_object(cls, *, subject: Any, context: SourceEmissionContext) -> bool
```

**Explanation:** Like `SourceEmitter.can_emit_source_for_object`, but never for an enum member,
which `EnumSourceEmitter` writes by its name even when it is
also a constant, as an `IntEnum` member is.

**Parameters:**
- `subject`: `Any` — The object to rebuild.
- `context`: `SourceEmissionContext` — The shared emission state.

**Returns:** `bool` — Whether `subject` is of `emitted_type`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().can_emit_source_for_object`, `super`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.can_emit_source_for_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.can_emit_source_for_object`

#### `ConstantSourceEmitter.emit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L180-L181`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L180-L181) (2 LOC)

```python
def emit(self, *, subject: EmittedType) -> ast.expr
```

**Explanation (Inherited from `krrood.code_generation.source_emission.SourceEmitter.emit`):** Build the expression that rebuilds `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `EmittedType` — An object of `emitted_type`.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Implementation Details:**
- Key calls: `ast.Constant`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.emit`
- Polymorphic/dynamic production references: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:127 (SourceEmitter.emit_source)`

### Class `NoneSourceEmitter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L185-L186`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L185-L186) | **Bases:** `ConstantSourceEmitter[NoneType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Emits `None`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BoolSourceEmitter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L190-L191`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L190-L191) | **Bases:** `ConstantSourceEmitter[bool]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Emits a boolean.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IntSourceEmitter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L195-L196`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L195-L196) | **Bases:** `ConstantSourceEmitter[int]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 3 test

Emits an integer.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FloatSourceEmitter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L200-L201`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L200-L201) | **Bases:** `ConstantSourceEmitter[float]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Emits a floating-point number.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StrSourceEmitter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L205-L206`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L205-L206) | **Bases:** `ConstantSourceEmitter[str]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Emits a string.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EnumSourceEmitter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L210-L216`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L210-L216) | **Bases:** `ValueSourceEmitter[enum.Enum]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Emits an enum member as `EnumType.MEMBER`, which needs its enum type
imported.

#### `EnumSourceEmitter.emit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L214-L216`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L214-L216) (3 LOC)

```python
def emit(self, *, subject: enum.Enum) -> ast.expr
```

**Explanation (Inherited from `krrood.code_generation.source_emission.SourceEmitter.emit`):** Build the expression that rebuilds `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `enum.Enum` — An object of `emitted_type`.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Implementation Details:**
- Key calls: `ast_enum_member`, `self.context.referenced_types.add`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.emit`
- Polymorphic/dynamic production references: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:127 (SourceEmitter.emit_source)`

### Class `DataclassSourceEmitter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L220-L248`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L220-L248) | **Bases:** `ValueSourceEmitter[object]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Emits a dataclass instance as a call of its constructor with every field
passed by keyword.

> **Warning:**
    Every field has to be settable through the constructor.

#### `DataclassSourceEmitter.can_emit_source_for_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L229-L234`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L229-L234) (6 LOC)

```python
@classmethod
def can_emit_source_for_object(cls, *, subject: Any, context: SourceEmissionContext) -> bool
```

**Explanation:** Whether `subject` is a dataclass instance, not a dataclass
type.

**Parameters:**
- `subject`: `Any` — The object to rebuild.
- `context`: `SourceEmissionContext` — The shared emission state.

**Returns:** `bool` — Whether `subject` is of `emitted_type`.

**Implementation Details:**
- Key calls: `dataclasses.is_dataclass`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.code_generation.source_emission.SourceEmitter.can_emit_source_for_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.can_emit_source_for_object`

#### `DataclassSourceEmitter.emit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:L236-L248`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py#L236-L248) (13 LOC)

```python
def emit(self, *, subject: Any) -> ast.expr
```

**Explanation (Inherited from `krrood.code_generation.source_emission.SourceEmitter.emit`):** Build the expression that rebuilds `subject`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `subject`: `Any` — An object of `emitted_type`.

**Returns:** `ast.expr` — The expression that rebuilds `subject`.

**Implementation Details:**
- Key calls: `ast_call`, `type`, `self.emit_source`, `getattr`, `dataclasses.fields`, `self.context.referenced_types.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.code_generation.source_emission.SourceEmitter.emit`
- Polymorphic/dynamic production references: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:127 (SourceEmitter.emit_source)`
