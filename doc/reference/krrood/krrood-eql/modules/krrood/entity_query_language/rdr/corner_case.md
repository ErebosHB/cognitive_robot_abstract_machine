[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rdr.corner_case`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py) (107 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (1 active, 3 test-only, 0 unreferenced)

## Overview

Implements `CornerCaseStore`, the provenance registry associating each EQL-RDR rule condition node with the exception corner case that motivated its creation, plus positional serialization helpers (`to_ordered_sources`, `from_ordered_cases`) aligned with `DecomposedRuleTree.rule_conditions`.

> **Module docstring:** Corner-case provenance store for the EQL-native RDR.

Every rule is created for one exception case, its *corner case*; `CornerCaseStore`
records it against the rule's condition, keyed for saving by the rule's position in
`krrood.entity_query_language.rules.decomposition.DecomposedRuleTree.rule_conditions`.

## Contents

- **Classes:** [`CornerCaseStore`](#class-cornercasestore) (4 methods)

## Classes

### Class `CornerCaseStore`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py:L26-L107`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py#L26-L107) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 8 test

Maps each rule's condition-node id to the case instance that triggered it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cases` | `dict[UUID, Any]` | `field(default_factory=dict)` | Live in-memory mapping from condition-node `_id_` to corner case instance. |
| `serializer` | `ObjectSourceSerializer` | `field(default_factory=DataclassConstructorSerializer)` | Pluggable serialization strategy.  Default: `krrood.code_generation.dataclass_source.DataclassConstructorSerializer`. |

#### `CornerCaseStore.record_corner_case`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py:L45-L52`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py#L45-L52) (8 LOC)

```python
def record_corner_case(self, node: SymbolicExpression, case: Any) -> None
```

**Explanation:** Record `case` as the corner case for the rule whose condition is `node`.

**Parameters:**
- `node`: `SymbolicExpression` — The condition node of the newly created rule.
- `case`: `Any` — The concrete case instance that triggered the rule's creation.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_test/test_eql_rdr/test_corner_case.py:25 (test_get_corner_case_for_node_returns_the_case_recorded_for_a_node)`, `test/krrood_test/test_eql_rdr/test_corner_case.py:50 (test_to_ordered_sources_only_includes_nodes_with_a_recorded_case)`, `test/krrood_test/test_eql_rdr/test_serialization.py:348 (test_recorded_corner_case_is_embedded_in_the_generated_source)`, `test/krrood_test/test_eql_rdr/test_serialization.py:367 (test_recorded_corner_case_with_an_enum_field_round_trips_through_the_generated_source)`

#### `CornerCaseStore.get_corner_case_for_node`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py:L54-L63`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py#L54-L63) (10 LOC)

```python
def get_corner_case_for_node(self, node_id: UUID | None) -> Any | None
```

**Explanation:** Return the corner case recorded for `node_id`, or `None` if absent.

**Parameters:**
- `node_id`: `UUID | None` — The `_id_` of a rule's condition node, or `None`.

**Returns:** `Any | None` — The recorded corner case, or `None`.

**Implementation Details:**
- Key calls: `self.cases.get`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_test/test_eql_rdr/test_corner_case.py:27 (test_get_corner_case_for_node_returns_the_case_recorded_for_a_node)`, `test/krrood_test/test_eql_rdr/test_corner_case.py:34 (test_get_corner_case_for_node_returns_none_for_a_node_with_no_recorded_case)`, `test/krrood_test/test_eql_rdr/test_corner_case.py:40 (test_get_corner_case_for_node_returns_none_for_a_none_node_id)`, `test/krrood_test/test_eql_rdr/test_corner_case.py:65 (test_from_ordered_cases_rebuilds_a_store_keyed_by_node_id)`, `test/krrood_test/test_eql_rdr/test_corner_case.py:66 (test_from_ordered_cases_rebuilds_a_store_keyed_by_node_id)`

#### `CornerCaseStore.to_ordered_sources`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py:L65-L84`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py#L65-L84) (20 LOC)

```python
def to_ordered_sources(self, ordered_nodes: list[SymbolicExpression]) -> dict[int, ObjectSource]
```

**Explanation:** Emit constructor source for every node that has a recorded corner case.

Delegates to `self.serializer.to_source` for each recorded case.

**Parameters:**
- `ordered_nodes`: `list[SymbolicExpression]` — Rule condition nodes in the order returned by `krrood.entity_query_language.rules.decomposition.DecomposedRuleTree.rule_conditions`.

**Returns:** `dict[int, ObjectSource]` — Mapping from index to `krrood.code_generation.dataclass_source.ObjectSource` for nodes that have a recorded corner case; nodes without one are absent.

**Implementation Details:**
- Key calls: `enumerate`, `self.cases.get`, `self.serializer.to_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:269 (RippleDownRulesSerializer._render_corner_cases)`
- Test references: `test/krrood_test/test_eql_rdr/test_corner_case.py:52 (test_to_ordered_sources_only_includes_nodes_with_a_recorded_case)`

#### `CornerCaseStore.from_ordered_cases`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py:L87-L107`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py#L87-L107) (21 LOC)

```python
@classmethod
def from_ordered_cases(cls, ordered_nodes: list[SymbolicExpression], cases_by_index: dict[int, Any]) -> CornerCaseStore
```

**Explanation:** Rebuild a store from a positional index map loaded from a saved file.

**Parameters:**
- `ordered_nodes`: `list[SymbolicExpression]` — Rule condition nodes in the same emission order used at save time (from `krrood.entity_query_language.rules.decomposition.DecomposedRuleTree.rule_conditions` over the freshly loaded rule tree).
- `cases_by_index`: `dict[int, Any]` — Mapping from positional index to case instance (as loaded from the `RDR_CORNER_CASES` module-level dict).

**Returns:** `CornerCaseStore` — A new `CornerCaseStore` keyed by node `_id_`.

**Implementation Details:**
- Key calls: `enumerate`, `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_eql_rdr/test_corner_case.py:63 (test_from_ordered_cases_rebuilds_a_store_keyed_by_node_id)`
