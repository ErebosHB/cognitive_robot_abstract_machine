[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rdr.underspecified`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py) (140 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 9 total functions/methods (6 active, 2 test-only, 1 unreferenced)

## Overview

Implements `RippleDownRulesMatchParser`, the adapter connecting an underspecified EQL `Match` containing `...` (`Ellipsis`) inference targets (e.g., `an(Animal)(hair=True, species=...).from_(animals)`) to RDR attribute inference. Resolves the match on initialization, identifies inference targets and single-target guards, extracts concrete conditions, and yields domain-filtered cases.

> **Module docstring:** Adapter from an underspecified EQL `Match` to RDR attribute inference.

An underspecified query marks the attributes to infer with `...` (Ellipsis) and may
carry concrete attribute constraints plus a domain of instances, e.g.::

    an(Animal)(hair=True, species=...).from_(animals)

This adapter reads that query: it locates the `...` inference targets, keeps the
concrete attributes as an ordinary EQL filter (the ellipsis conditions stripped out), and
streams the domain instances that pass the filter — the cases an RDR backend then fills.

Single-class RDR fills a single, scalar attribute; an `...` slot whose declared type is
an unbounded iterable (`list`/`set`/...) is rejected here and left to a future
`MultiClassRDR`.

## Contents

- **Classes:** [`RippleDownRulesMatchParser`](#class-rippledownrulesmatchparser) (9 methods)

## Classes

### Class `RippleDownRulesMatchParser`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L43-L140`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py#L43-L140) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 10 test

Reads an underspecified `Match` for RDR-based attribute inference.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `match` | `Match` | *(required)* | The underspecified query whose `...` attributes are inferred. |

#### `RippleDownRulesMatchParser.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L53-L55`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py#L53-L55) (3 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Eagerly calls `self.match.resolve()` upon parser initialization so downstream properties can inspect the lowered variables, attribute matches, and conditions of an underspecified `Match` pattern.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.match.resolve`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RippleDownRulesMatchParser.case_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L58-L62`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py#L58-L62) (5 LOC)

```python
@property
def case_type(self) -> Type
```

**Explanation:** The type whose instances are being completed (e.g. `Animal`).

**Returns:** `Type` — Returns `self.match._type_`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:89 (RippleDownRulesMatchParser.single_target)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:132 (RippleDownRulesMatchParser._guard_single_valued)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:135 (RippleDownRulesMatchParser._guard_single_valued)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:139 (RippleDownRulesMatchParser._guard_single_valued)`
- Test references: `test/krrood_test/test_eql_rdr/test_underspecified_match.py:91 (test_case_type_and_variable_reflect_the_underlying_match)`, `test/krrood_test/test_eql_rdr/test_underspecified_match.py:132 (test_unbounded_iterable_ellipsis_attribute_raises_unsupported_inference_target)`, `test/krrood_test/test_eql_rdr/test_underspecified_match.py:142 (test_a_target_on_a_case_type_that_is_not_a_dataclass_is_undeclared)`, `test/krrood_test/test_eql_rdr/test_underspecified_match.py:154 (test_a_target_that_is_not_a_field_of_the_case_type_is_undeclared)`

#### `RippleDownRulesMatchParser.variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L65-L69`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py#L65-L69) (5 LOC)

```python
@property
def variable(self) -> Variable
```

**Explanation:** The EQL variable the query ranges over.

**Returns:** `Variable` — Returns `self.match._variable_`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:108 (RippleDownRulesMatchParser.filtered_cases)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:122 (RippleDownRulesMatchParser._concrete_conditions)`
- Test references: `test/krrood_test/test_eql_rdr/test_underspecified_match.py:92 (test_case_type_and_variable_reflect_the_underlying_match)`

#### `RippleDownRulesMatchParser.inference_targets`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L72-L83`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py#L72-L83) (12 LOC)

```python
@cached_property
def inference_targets(self) -> List[AttributeMatch]
```

**Explanation:** The `...` attribute leaves to infer (each validated as single-valued).

**Returns:** `List[AttributeMatch]` — Returns `targets`.

**Implementation Details:**
- Key calls: `self._guard_single_valued`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:87 (RippleDownRulesMatchParser.single_target)`
- Test references: `test/krrood_test/test_eql_rdr/test_underspecified_match.py:102 (test_single_ellipsis_attribute_is_the_sole_inference_target)`, `test/krrood_test/test_eql_rdr/test_underspecified_match.py:103 (test_single_ellipsis_attribute_is_the_sole_inference_target)`

#### `RippleDownRulesMatchParser.single_target`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L85-L94`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py#L85-L94) (10 LOC)

```python
def single_target(self) -> AttributeMatch
```

**Explanation:** Implementation defined in source.

**Returns:** `AttributeMatch` — The sole inference target, enforcing the single-class invariant.

**Implementation Details:**
- Key calls: `len`, `MultipleInferenceTargets`, `NoInferenceTarget`
- Raises: `MultipleInferenceTargets`; `NoInferenceTarget`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:101 (RippleDownRulesMatchParser.target_attribute_name)`
- Test references: `test/krrood_test/test_eql_rdr/test_underspecified_match.py:103 (test_single_ellipsis_attribute_is_the_sole_inference_target)`, `test/krrood_test/test_eql_rdr/test_underspecified_match.py:112 (test_no_ellipsis_attribute_raises_no_inference_target)`, `test/krrood_test/test_eql_rdr/test_underspecified_match.py:120 (test_multiple_ellipsis_attributes_raise_multiple_inference_targets)`, `test/krrood_test/test_eql_rdr/test_underspecified_match.py:131 (test_unbounded_iterable_ellipsis_attribute_raises_unsupported_inference_target)`, `test/krrood_test/test_eql_rdr/test_underspecified_match.py:141 (test_a_target_on_a_case_type_that_is_not_a_dataclass_is_undeclared)` (+1 more)

#### `RippleDownRulesMatchParser.target_attribute_name`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L97-L101`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py#L97-L101) (5 LOC)

```python
@property
def target_attribute_name(self) -> str
```

**Explanation:** The name of the single attribute this query asks to infer.

**Returns:** `str` — Returns `self.single_target().attribute_name`.

**Implementation Details:**
- Key calls: `self.single_target`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_eql_rdr/test_underspecified_match.py:104 (test_single_ellipsis_attribute_is_the_sole_inference_target)`

#### `RippleDownRulesMatchParser.filtered_cases`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L103-L112`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py#L103-L112) (10 LOC)

```python
def filtered_cases(self) -> Iterator[Any]
```

**Explanation:** Lazily yield the domain instances that satisfy the concrete (non-`...`)
constraints — ordinary EQL evaluation, with the ellipsis conditions stripped.

**Returns:** `Iterator[Any]` — Returns `query.evaluate()`.

**Implementation Details:**
- Key calls: `query.evaluate`, `query.where`, `self._concrete_conditions`, `entity`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_eql_rdr/test_underspecified_match.py:165 (test_filtered_cases_keeps_only_instances_matching_the_concrete_constraints)`, `test/krrood_test/test_eql_rdr/test_underspecified_match.py:176 (test_filtered_cases_with_no_concrete_constraints_yields_the_whole_domain)`

#### `RippleDownRulesMatchParser._concrete_conditions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L114-L124`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py#L114-L124) (11 LOC)

```python
def _concrete_conditions(self) -> List[Any]
```

**Explanation:** Fresh comparator nodes for the concrete attribute constraints (`...` dropped).

**Returns:** `List[Any]` — Returns `conditions`.

**Implementation Details:**
- Key calls: `getattr`, `conditions.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:109 (RippleDownRulesMatchParser.filtered_cases)`

#### `RippleDownRulesMatchParser._guard_single_valued`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L126-L140`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py#L126-L140) (15 LOC)

```python
def _guard_single_valued(self, *, target: AttributeMatch) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `target`: `AttributeMatch`

**Returns:** `None`

**Implementation Details:**
- Key calls: `UnsupportedInferenceTarget`, `UndeclaredInferenceTarget`, `get_wrapped_field`
- Raises: `UndeclaredInferenceTarget` (If `target` is not a declared field of the case type.); `UnsupportedInferenceTarget` (If `target`'s field holds a collection.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:82 (RippleDownRulesMatchParser.inference_targets)`
