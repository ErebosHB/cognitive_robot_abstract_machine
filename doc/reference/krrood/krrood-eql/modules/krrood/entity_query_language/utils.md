[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.utils`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py) (204 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 8 top-level functions, 12 total functions/methods (9 active, 0 test-only, 3 unreferenced)

## Overview

Houses core runtime helpers for the EQL evaluation engine: `cartesian_product_while_passing_the_bindings_around` and `chain_stages` (the foundational lazy relational-join generator pipeline), collection coercers (`make_list`, `make_set`, `make_tuple`, `is_iterable`), `camel_case_to_words`, `generate_combinations`, and `IDGenerator`.

> **Module docstring:** Utilities for hashing, rendering, and general helpers used by the symbolic query engine.

## Contents

- **Top-Level Functions:** [`generate_combinations`](#generate_combinations), [`make_list`](#make_list), [`is_iterable`](#is_iterable), [`make_tuple`](#make_tuple), [`make_set`](#make_set), [`cartesian_product_while_passing_the_bindings_around`](#cartesian_product_while_passing_the_bindings_around), [`chain_stages`](#chain_stages), [`camel_case_to_words`](#camel_case_to_words)
- **Classes:** [`IDGenerator`](#class-idgenerator) (1 methods)

## Top-Level Functions

### `generate_combinations`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L51-L62`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L51-L62) (12 LOC)

```python
def generate_combinations(generators_dict: dict[str, Iterable[Any]]) -> Iterator[dict[str, Any]]
```

**Explanation:** Yield all combinations of generator values as keyword-argument dictionaries.

**Parameters:**
- `generators_dict`: `dict[str, Iterable[Any]]` — A mapping of names to iterables of candidate values.

**Returns:** `Iterator[dict[str, Any]]` — An iterator of dictionaries, each mapping names to one combination of values.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `itertools.product`, `generators_dict.values`, `dict`, `zip`, `generators_dict.keys`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `make_list`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L65-L72`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L65-L72) (8 LOC)

```python
def make_list(value: Any) -> list
```

**Explanation:** Make a list from a value.

**Parameters:**
- `value`: `Any` — The value to make a list from.

**Returns:** `list` — A list wrapping the value, or a one-element list if not iterable.

**Implementation Details:**
- Key calls: `is_iterable`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:331 (SymbolicExpression.tolist)`, `krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:76 (Evaluable.tolist)`

### `is_iterable`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L75-L85`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L75-L85) (11 LOC)

```python
def is_iterable(obj: Any) -> bool
```

**Explanation:** Check if an object is iterable.

**Parameters:**
- `obj`: `Any` — The object to check.

**Returns:** `bool` — `True` if the object is a non-string, non-type iterable, `False` otherwise.

**Implementation Details:**
- Key calls: `callable`, `getattr`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:568 (SymbolicExpression._result_is_false_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/helpers.py:45 (_resolve_domain)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:221 (ExpressionDomain._elements_in_value_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:320 (Variable._update_domain_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:85 (Comparator.get_operation_result)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:84 (Comparator.get_operation_result)` (+5 more)

### `make_tuple`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L88-L95`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L88-L95) (8 LOC)

```python
def make_tuple(value: Any) -> Any
```

**Explanation:** Make a tuple from a value.

**Parameters:**
- `value`: `Any` — The value to make a tuple from.

**Returns:** `Any` — A tuple wrapping the value, or a one-element tuple if not iterable.

**Implementation Details:**
- Key calls: `is_iterable`, `tuple`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `make_set`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L98-L105`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L98-L105) (8 LOC)

```python
def make_set(value: Any) -> set
```

**Explanation:** Make a set from a value.

**Parameters:**
- `value`: `Any` — The value to make a set from.

**Returns:** `set` — A set wrapping the value, or a one-element set if not iterable.

**Implementation Details:**
- Key calls: `is_iterable`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1154 (SymbolicExpression._unique_variables_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:88 (Comparator.get_operation_result)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:87 (Comparator.get_operation_result)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:306 (PropertyDescriptor.add_relation_to_the_graph_and_apply_implications)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:355 (PropertyDescriptor._ensure_monitored_type)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:368 (PropertyDescriptor.write)`

### `cartesian_product_while_passing_the_bindings_around`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L108-L149`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L108-L149) (42 LOC)

```python
def cartesian_product_while_passing_the_bindings_around(expressions: Iterable[SymbolicExpression], sources: OperationResult | None) -> Iterator[OperationResult]
```

**Explanation:** Core relational join primitive of the native EQL engine that streams the cartesian product of `expressions` while threading accumulated bindings forward from each stage into the next. Wraps each expression in a closure stage calling `inner_expression._evaluate_(sources=prev)` and merging `prev` into each yielded `OperationResult`, then executes the pipeline via `chain_stages`.

**Contract (Docstring):** Evaluate the symbolic expressions by generating combinations of values from their
evaluation generators while passing the bindings from the previous evaluated
generator to the next.

**Parameters:**
- `expressions`: `Iterable[SymbolicExpression]` — The symbolic expressions to evaluate.
- `sources`: `OperationResult | None` — The current OperationResult carrying bindings, or None.

**Returns:** `Iterator[OperationResult]` — An Iterable of Bindings for each combination of values.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `chain_stages`, `_make_stage`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:740 (SymbolicExpression._results_with_conclusion_variables_bound_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1112 (CallWithExpressionArguments._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1124 (CallWithExpressionArguments._apply_mapping_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:169 (QuantifiedConditional._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:105 (PerformsCartesianProduct._evaluate_product_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:397 (Alternative._evaluate__)` (+1 more)
- Test references: `test/krrood_test/test_eql/test_core/test_queries.py:1369 (test_chain_evaluate_variables)`

#### `cartesian_product_while_passing_the_bindings_around.<locals>._make_stage`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L122-L143`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L122-L143) (22 LOC)

```python
def _make_stage(inner_expression: SymbolicExpression) -> Callable[[OperationResult | None], Iterator[OperationResult]]
```

**Explanation:** Create a new evaluation stage for the given expression that combines the
bindings from the previous stage with the current evaluation result.

A stage is a function that takes a previous result and returns an iterator of
results.

**Parameters:**
- `inner_expression`: `SymbolicExpression`

**Returns:** `Callable[[OperationResult | None], Iterator[OperationResult]]` — Returns `stage`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `cartesian_product_while_passing_the_bindings_around` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `cartesian_product_while_passing_the_bindings_around._make_stage.<locals>.stage`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L133-L141`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L133-L141) (9 LOC)

```python
def stage(prev: OperationResult | None) -> Iterator[OperationResult]
```

**Explanation:** Evaluate the inner expression and combine its bindings with the previous
stage's bindings.

**Parameters:**
- `prev`: `OperationResult | None`

**Returns:** `Iterator[OperationResult]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `inner_expression._evaluate_`, `result.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `cartesian_product_while_passing_the_bindings_around._make_stage` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `chain_stages`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L155-L189`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L155-L189) (35 LOC)

```python
def chain_stages(stages: list[Callable[[OperationResult | None], Iterator[OperationResult]]], initial: OperationResult | None) -> Iterator[OperationResult]
```

**Explanation:** Recursively composes an ordered list of generator `stages` starting from an `initial` `OperationResult | None`. At `stage_index == len(stages)` it yields `current_result`; otherwise it iterates over `stages[stage_index](current_result)` and delegates recursively via `yield from evaluate_next_stage_or_yield(stage_index + 1, next_result)`, streaming full cartesian-product combinations lazily.

**Contract (Docstring):** Chains a sequence of stages into a single pipeline.

This function takes a list of computational stages and an initial binding, passing
the result of each computation stage to the next one. It produces an iterator of
bindings by applying each stage in sequence to the current binding.

**Parameters:**
- `stages`: `list[Callable[[OperationResult | None], Iterator[OperationResult]]]` — A list of stages where each stage is a callable that accepts a Binding and produces an iterator of Bindings.
- `initial`: `OperationResult | None` — The initial binding to start the computation with.

**Returns:** `Iterator[OperationResult]` — An iterator over the bindings resulting from applying all stages in sequence.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `evaluate_next_stage_or_yield`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/utils.py:149 (cartesian_product_while_passing_the_bindings_around)`

#### `chain_stages.<locals>.evaluate_next_stage_or_yield`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L173-L187`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L173-L187) (15 LOC)

```python
def evaluate_next_stage_or_yield(stage_index: int, current_result: OperationResult | None) -> Iterator[OperationResult]
```

**Explanation:** Recursively evaluates the next stage or yields the current binding if all stages
are done.

**Parameters:**
- `stage_index`: `int` — The index of the current stage.
- `current_result`: `OperationResult | None` — The current binding to be processed.

**Returns:** `Iterator[OperationResult]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Recursive implementation.
- Key calls: `stages[stage_index]`, `evaluate_next_stage_or_yield`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `chain_stages` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `camel_case_to_words`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L192-L204`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L192-L204) (13 LOC)

```python
def camel_case_to_words(name: str) -> str
```

**Explanation:** Converts a CamelCase identifier (such as `'HasRole'` or `'IsReachable'`) into space-separated lowercase words (`'has role'`, `'is reachable'`) using `re.sub(r'([A-Z])', r' \1', name).strip().lower()`. Used across EQL verbalization, `Triple` predicates, and cross-package modules.

**Contract (Docstring):** Convert a CamelCase class name to space-separated lowercase words.

Examples::

    camel_case_to_words("HasRole")     # → "has role"
    camel_case_to_words("IsReachable") # → "is reachable"

**Parameters:**
- `name`: `str` — CamelCase identifier string.

**Returns:** `str` — Space-separated lowercase words.

**Implementation Details:**
- Key calls: `re.sub('([A-Z])', ' \\1', name).strip().lower`, `re.sub('([A-Z])', ' \\1', name).strip`, `re.sub`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 3, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:101 (PartQuery.whole_name)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:127 (PartRelationshipInspector.part_name)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:432 (ViewDependentSpatialRelation._verbalization_fragment_)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:465 (Triple._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:438 (function_as_noun)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:593 (predicate_clause)`

## Classes

### Class `IDGenerator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L29-L48`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L29-L48) | **Class references:** 0 prod, 0 test

A class that generates incrementing, unique IDs and caches them for every object
this is called on.

#### `IDGenerator.__call__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L40-L48`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/utils.py#L40-L48) (9 LOC)

```python
def __call__(self, obj: Any) -> int
```

**Explanation:** Creates a unique ID and caches it for every object this is called on.

**Parameters:**
- `obj`: `Any` — The object to generate a unique ID for, must be hashable.

**Returns:** `int` — The unique ID.

**Implementation Details:**
- Mutates state: `self._counter`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
