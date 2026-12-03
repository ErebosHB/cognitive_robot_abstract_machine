[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.testing.result_verification`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py) (190 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 2 top-level functions, 8 total functions/methods (5 active, 3 test-only, 0 unreferenced)

## Overview

Provides exhaustive package-wide verbalization test verification (`VerbalizationResult`, `VerbalizationResultsOfPackage`, `placeholder_operands`, `first_order_form`). Discovers all `Verbalizable` callables in a package, instantiates value-agnostic first-order placeholder operands, and asserts both 100% coverage and exact English sentence regression stability.

> **Module docstring:** Exhaustive verbalization-result verification for any package, and the first-order
(value-agnostic) rendering it builds on.

## Contents

- **Top-Level Functions:** [`placeholder_operands`](#placeholder_operands), [`first_order_form`](#first_order_form)
- **Classes:** [`VerbalizationResult`](#class-verbalizationresult) (0 methods), [`VerbalizationResultsOfPackage`](#class-verbalizationresultsofpackage) (6 methods)

## Top-Level Functions

### `placeholder_operands`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L24-L46`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py#L24-L46) (23 LOC)

```python
def placeholder_operands(cls: type[SymbolicCallable]) -> dict[str, Any]
```

**Explanation:** One placeholder operand per public init dataclass field, from the field's declared type
endpoint alone — a fresh variable of that type (`object` when the endpoint is not
a plain class), so the result reads the operand as *"a <TypeName>"*.

>>> operands = placeholder_operands(IsReachable)
>>> operands["location"]._type_, operands["body"]._type_
(<class 'object'>, <class 'object'>)

**Returns:** `dict[str, Any]` — The operand to pass for each init field, keyed by field name.

**Implementation Details:**
- Key calls: `DataclassOnlyIntrospector().discover`, `DataclassOnlyIntrospector`, `WrappedField`, `isinstance`, `variable`, `WrappedClass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:61 (first_order_form)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:142 (VerbalizationResultsOfPackage.placeholder_operands)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:145 (test_placeholder_operands_uses_the_field_type_by_default)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1361 (test_a_relation_named_for_its_object_still_reads_as_a_sentence)`

### `first_order_form`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L49-L61`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py#L49-L61) (13 LOC)

```python
def first_order_form(cls: type[SymbolicCallable]) -> str
```

**Explanation:** Verbalize *cls* value-agnostically — the *first-order form*: every operand named
from its declared field type alone (`placeholder_operands`), with no
constructed instance or bound literal in hand.

>>> first_order_form(IsReachable)
'a location is reachable for a body'

**Returns:** `str` — The sentence *cls* renders with placeholder operands.

**Implementation Details:**
- Key calls: `verbalize_expression`, `cls`, `placeholder_operands`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:151 (test_first_order_form_verbalizes_from_declared_field_types)`, `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:160 (test_first_order_form_expands_an_abstract_declared_field_type)`, `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:178 (test_first_order_form_and_value_using_form_agree_when_types_match)`, `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:193 (test_first_order_form_ignores_a_class_example_operand_values_override)`, `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:231 (test_snapshot_rendered_result_respects_a_registered_override)`

## Classes

### Class `VerbalizationResult`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L65-L79`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py#L65-L79) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 6 prod, 20 test

One symbolic callable and the sentence it verbalizes to — a committed snapshot
entry.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `callable_class` | `type[SymbolicCallable]` | *(required)* | The symbolic function or predicate whose result this records. |
| `sentence` | `str` | *(required)* | The approved sentence it renders with the snapshot's placeholder operands. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VerbalizationResultsOfPackage`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L83-L190`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py#L83-L190) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 9 test

Exhaustive verbalization-result check for the symbolic callables a package defines.

Discovers every concrete `krrood.entity_query_language.predicate.SymbolicCallable` in
`package`, renders each with placeholder operands, and checks the rendering against the
committed `results`. Use the three `assert_*` methods as the bodies of three tests.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package` | `ModuleType` | *(required)* | The package whose symbolic callables are discovered and checked. |
| `results` | `Sequence[VerbalizationResult]` | *(required)* | The committed expected results, one per covered class. |
| `operand_overrides` | `dict[type[SymbolicCallable], dict[str, Any]]` | `field(default_factory=dict)` | Example values scoped to this snapshot alone, keyed by the class and then the field name, consulted after each class's own `_example_operand_values_` -- for an example specific to this snapshot (a test-only mimic class, say) rather than a class-level truth. |

#### `VerbalizationResultsOfPackage.discovered_callables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L112-L122`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py#L112-L122) (11 LOC)

```python
def discovered_callables(self) -> tuple[type[SymbolicCallable], ...]
```

**Explanation:** verbalization fragment, if at all), sorted by qualified name.

**Returns:** `tuple[type[SymbolicCallable], ...]` — every concrete symbolic callable the package defines (abstract only in its

**Implementation Details:**
- Key calls: `tuple`, `sorted`, `classes_of_package`, `isinstance`, `issubclass`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:107 (VerbalizationResultGenerator.covered_callables)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:161 (VerbalizationResultsOfPackage.assert_results_cover_every_callable)`

#### `VerbalizationResultsOfPackage.has_fragment`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L125-L132`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py#L125-L132) (8 LOC)

```python
@staticmethod
def has_fragment(*, cls: type[SymbolicCallable]) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — whether *cls* decided its result by implementing its own fragment.

**Implementation Details:**
- Key calls: `class_implements_own_method`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:108 (VerbalizationResultGenerator.covered_callables)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:162 (VerbalizationResultsOfPackage.assert_results_cover_every_callable)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:184 (VerbalizationResultsOfPackage.assert_declared_results_render_as_stated)`

#### `VerbalizationResultsOfPackage.placeholder_operands`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L134-L145`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py#L134-L145) (12 LOC)

```python
def placeholder_operands(self, *, cls: type[SymbolicCallable]) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — `placeholder_operands` for *cls*, with *cls*'s own `krrood.entity_query_language.predicate.SymbolicCallable._example_operand_values_` overwriting the fields they name, then this snapshot's registered `operand_overrides` overwriting them again.

**Implementation Details:**
- Recursive implementation.
- Key calls: `operands.update`, `self.operand_overrides.get`, `cls._example_operand_values_`, `placeholder_operands`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:152 (VerbalizationResultsOfPackage.rendered_result)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:198 (test_snapshot_placeholder_operands_applies_a_class_example_operand_values_override)`, `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:216 (test_snapshot_placeholder_operands_lets_a_registered_override_overwrite_a_field)`

#### `VerbalizationResultsOfPackage.rendered_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L147-L152`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py#L147-L152) (6 LOC)

```python
def rendered_result(self, *, cls: type[SymbolicCallable]) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — the sentence *cls* renders with this snapshot's (possibly overridden) operands.

**Implementation Details:**
- Key calls: `verbalize_expression`, `cls`, `self.placeholder_operands`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:120 (VerbalizationResultGenerator.covered_results)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:185 (VerbalizationResultsOfPackage.assert_declared_results_render_as_stated)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:180 (VerbalizationResultsOfPackage.assert_declared_results_render_as_stated)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:203 (test_snapshot_rendered_result_applies_a_class_example_operand_values_override)`, `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:230 (test_snapshot_rendered_result_respects_a_registered_override)`, `test/krrood_test/test_eql/test_verbalization/test_first_order_form.py:231 (test_snapshot_rendered_result_respects_a_registered_override)`, `test/krrood_test/test_eql/test_verbalization/test_result_generation.py:58 (test_placeholder_example_value_names_itself_instead_of_a_placeholder)`, `test/krrood_test/test_eql/test_verbalization/test_result_generation.py:60 (test_placeholder_example_value_names_itself_instead_of_a_placeholder)`

#### `VerbalizationResultsOfPackage.assert_results_cover_every_callable`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L154-L172`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py#L154-L172) (19 LOC)

```python
def assert_results_cover_every_callable(self) -> None
```

**Explanation:** Assert the declared results are exactly the discovered callables — a new class
with no entry, or an entry for a class that no longer exists, is a red test.

**Returns:** `None`

**Implementation Details:**
- Key calls: `sorted`, `module_and_class_name`, `self.discovered_callables`, `self.has_fragment`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_result_generation.py:41 (test_generated_results_pass_their_own_snapshot_verification)`

#### `VerbalizationResultsOfPackage.assert_declared_results_render_as_stated`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L174-L190`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py#L174-L190) (17 LOC)

```python
def assert_declared_results_render_as_stated(self) -> None
```

**Explanation:** Assert every declared sentence matches what its class renders, so any wording
change is re-approved by updating the entry and reviewing the diff.

**Returns:** `None`

**Implementation Details:**
- Key calls: `module_and_class_name`, `self.rendered_result`, `self.has_fragment`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_result_generation.py:42 (test_generated_results_pass_their_own_snapshot_verification)`
