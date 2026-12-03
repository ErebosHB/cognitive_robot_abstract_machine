[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.query.result_transformers`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py) (136 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements composable post-evaluation stream stages (`ResultTransformer`, `Ordering`, `Quantification`) executed sequentially over a query's produced `OperationResult` stream so sorting and cardinality enforcement remain cleanly decoupled from row generation.

> **Module docstring:** Composable result-stream transformers for the Entity Query Language.

A query produces a stream of result rows from its cartesian product; ordering and
quantification are expressed as `ResultTransformer` stages applied to that
stream. A query owns an ordered list of transformers and runs them in sequence, so each
stage stays single-responsibility and the query node itself stays thin and inspectable.

## Contents

- **Classes:** [`ResultTransformer`](#class-resulttransformer) (1 methods), [`Ordering`](#class-ordering) (2 methods), [`Quantification`](#class-quantification) (1 methods)

## Classes

### Class `ResultTransformer`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:L29-L42`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py#L29-L42) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

A single stage in a query's result pipeline that maps a stream of result rows to
another stream.

#### `ResultTransformer.transform`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:L36-L42`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py#L36-L42) (7 LOC)

```python
@abstractmethod
def transform(self, *, results: Iterator[OperationResult]) -> Iterator[OperationResult]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `results`: `Iterator[OperationResult]` — The incoming result rows.

**Returns:** `Iterator[OperationResult]` — The transformed result rows.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.query.result_transformers.Ordering.transform`, `krrood.entity_query_language.query.result_transformers.Quantification.transform`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:773 (Query._produce_results_)`

### Class `Ordering`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:L46-L91`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py#L46-L91) | **Bases:** `ResultTransformer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Sorts a query's results by the value of an ordering variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Selectable` | *(required)* | The variable whose value the results are ordered by. |
| `descending` | `bool` | `False` | Whether to order the results in descending order. |
| `key` | `Callable \| None` | `None` | An optional function extracting the comparison key from the ordering variable's value. |

#### `Ordering.transform`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:L67-L74`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py#L67-L74) (8 LOC)

```python
def transform(self, *, results: Iterator[OperationResult]) -> Iterator[OperationResult]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `results`: `Iterator[OperationResult]` — The incoming result rows.

**Returns:** `Iterator[OperationResult]` — The transformed result rows.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `sorted`, `self._sort_key_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.query.result_transformers.ResultTransformer.transform`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:773 (Query._produce_results_)`

#### `Ordering._sort_key_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:L76-L91`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py#L76-L91) (16 LOC)

```python
def _sort_key_(self, *, result: OperationResult) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `OperationResult` — A result row to order.

**Returns:** `Any` — The comparison key for *result*, resolving the ordering variable against the row's bindings (evaluating it when not already bound) and applying the optional key function.

**Implementation Details:**
- Key calls: `self.key`, `next`, `self.variable._evaluate_`, `OperationResult`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:72 (Ordering.transform)`

### Class `Quantification`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:L95-L136`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py#L95-L136) | **Bases:** `ResultTransformer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Enforces a query's result-count constraint (`an`/`the` and custom
quantifications), passing rows through while asserting the constraint is satisfied.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `quantifier_type` | `type` | *(required)* | The quantifier kind (`An` / `The`) this stage enforces, kept so the pipeline stays inspectable. |
| `constraint` | `ResultQuantificationConstraint \| None` | `None` | The result-count constraint to enforce, or `None` to accept any number of results. |
| `owner` | `Any \| None` | `None` | The query this stage quantifies, reported in quantification errors. |

#### `Quantification.transform`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:L117-L136`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py#L117-L136) (20 LOC)

```python
def transform(self, *, results: Iterator[OperationResult]) -> Iterator[OperationResult]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `results`: `Iterator[OperationResult]` — The incoming result rows.

**Returns:** `Iterator[OperationResult]` — The transformed result rows.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.constraint.assert_satisfaction`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.query.result_transformers.ResultTransformer.transform`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:773 (Query._produce_results_)`
