[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.role_predicates`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py) (115 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Provides EQL predicates operating over `krrood.patterns.role.Role` composition objects: `IsSameSemanticEntity` (checking underlying semantic entity identity across role wrappers) and `IsSubClassOrRole` (testing subclass or role-taker membership via `holds`), complete with structured `_verbalization_fragment_` English clauses.

> **Module docstring:** Entity query language predicates about `krrood.patterns.role.Role` objects.

## Contents

- **Classes:** [`IsSameSemanticEntity`](#class-issamesemanticentity) (2 methods), [`IsSubClassOrRole`](#class-issubclassorrole) (4 methods)

## Classes

### Class `IsSameSemanticEntity`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:L25-L59`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py#L25-L59) | **Bases:** `Predicate` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 7 test

Whether two operands are the same underlying entity, as decided by
`krrood.patterns.role.Role.is_same_semantic_entity`, usable both as a direct
boolean and symbolically inside a query.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `first_entity` | `Any` | *(required)* | The first operand; unwrapped to its root persistent entity when it is a role. |
| `second_entity` | `Any` | *(required)* | The second operand; unwrapped to its root persistent entity when it is a role. |

#### `IsSameSemanticEntity.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:L42-L45`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py#L42-L45) (4 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `Role.is_same_semantic_entity(first_entity=self.first_entity, second_entity=self.second_entity)`.

**Implementation Details:**
- Key calls: `Role.is_same_semantic_entity`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `IsSameSemanticEntity._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:L48-L59`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py#L48-L59) (12 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** <second_entity>"*.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — the clause *"<first_entity> is the same semantic entity as

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `Noun.the`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `IsSubClassOrRole`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:L63-L115`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py#L63-L115) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 11 test

Predicate asserting that a class is a subclass of any of others in the sense of an
ontology: it inherits from one, or it is a `krrood.patterns.role.Role`
whose role takers are of a subclass of one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sub_class` | `type` | *(required)* | The class that is checked. |
| `super_classes` | `tuple[type, ...]` | *(required)* | The checked class must be a subclass of at least one of these classes. |

#### `IsSubClassOrRole.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:L80-L81`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py#L80-L81) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.holds(sub_class=self.sub_class, super_classes=self.super_classes)`.

**Implementation Details:**
- Key calls: `self.holds`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `IsSubClassOrRole.holds`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:L84-L93`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py#L84-L93) (10 LOC)

```python
@staticmethod
def holds(*, sub_class: type, super_classes: tuple[type, ...]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `sub_class`: `type`
- `super_classes`: `tuple[type, ...]`

**Returns:** `bool` — Whether *sub_class* inherits from any of *super_classes*, or is a role whose role takers are of a subclass of one, see `Role.is_role_for`.

**Implementation Details:**
- Key calls: `sub_class.is_role_for`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:81 (IsSubClassOrRole.__call__)`
- Test references: `test/krrood_test/test_patterns/test_is_subclass_or_role.py:25 (test_a_subclass_is_a_subclass_or_role)`, `test/krrood_test/test_patterns/test_is_subclass_or_role.py:32 (test_a_role_is_a_subclass_or_role_of_the_type_of_its_role_taker)`, `test/krrood_test/test_patterns/test_is_subclass_or_role.py:40 (test_a_role_of_a_role_is_a_subclass_or_role_of_the_root_role_taker_type)`, `test/krrood_test/test_patterns/test_is_subclass_or_role.py:49 (test_an_unrelated_class_is_not_a_subclass_or_role)`, `test/krrood_test/test_patterns/test_is_subclass_or_role.py:58 (test_a_class_is_a_subclass_or_role_of_a_tuple_when_it_is_one_of_any_member)`

#### `IsSubClassOrRole._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:L96-L107`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py#L96-L107) (12 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** <super_classes>"*.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — the clause *"<sub_class> is a subclass of or a role for

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

#### `IsSubClassOrRole._example_operand_values_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:L110-L115`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py#L110-L115) (6 LOC)

```python
@classmethod
def _example_operand_values_(cls) -> dict[str, Any]
```

**Explanation:** A tuple of classes stands for `super_classes`, see
`.SymbolicCallable._example_operand_values_`.

**Returns:** `dict[str, Any]` — The example value to substitute for each such field, keyed by field name. Empty by default.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.predicate.SymbolicCallable._example_operand_values_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:143 (VerbalizationResultsOfPackage.placeholder_operands)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1362 (test_a_relation_named_for_its_object_still_reads_as_a_sentence)`
