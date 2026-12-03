[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.query_cache`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py) (112 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 1 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements per-pass DAG memoization for layered circuit traversals via `QueryCacheKey`, `QueryCache`, and the `@memoized` decorator. Keys cached results by `(method, id(layer))` so shared child layers in a DAG are evaluated exactly once per pass, while allowing subclasses of `QueryCache` to intercept stored results via `stored_result`.

> **Module docstring:** The results of the queries one pass over the layers of a circuit has evaluated, which
the memoized queries of the layers read and store.

## Contents

- **Top-Level Functions:** [`memoized`](#memoized)
- **Classes:** [`QueryCacheKey`](#class-querycachekey) (1 methods), [`QueryCache`](#class-querycache) (2 methods)

## Top-Level Functions

### `memoized`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py:L87-L112`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py#L87-L112) (26 LOC)

```python
def memoized(method: Callable) -> Callable
```

**Explanation:** Decorator that memoizes a `Layer` query method within a single DAG traversal using a `QueryCache` keyword argument (creating a fresh cache when omitted). Computes `QueryCacheKey(query=method, layer_id=id(self))`, computes and transforms the result through `cache.stored_result` on cache miss, and returns the cached result on repeated visits to shared layers.

**Contract (Docstring):** Memoize a query of a layer by the method and the identity of the layer.

**Parameters:**
- `method`: `Callable` — The method that evaluates the query.

**Returns:** `Callable` — The memoized method.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (59 sites) (cross-pkg: 0, intra-pkg: 59, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:831 (InnerLayer.remap_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:858 (InnerLayer.node_scopes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:268 (ProductLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:280 (ProductLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:292 (ProductLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:315 (ProductLayer.support_of_nodes)` (+53 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_query_cache.py:46 (FixedAnswer.answer)`

#### `memoized.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py:L96-L110`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py#L96-L110) (15 LOC)

```python
@functools.wraps(method)
def wrapper(self: Any, *args: Any, cache: QueryCache | None=None, **kwargs: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `*args`: `Any`
- `cache`: `QueryCache | None` = `None`
- `**kwargs`: `Any`

**Returns:** `Any` — The result of the query for this layer in the pass of the cache, evaluated once per pass.

**Implementation Details:**
- Key calls: `cache.stored_result`, `method`, `QueryCacheKey`, `id`, `QueryCache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `memoized` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `QueryCacheKey`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py:L18-L45`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py#L18-L45) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 8 prod, 4 test

Which query, evaluated for which layer, an entry of a `QueryCache` is the
result of.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Callable` | *(required)* | The method that evaluated the query. |
| `layer_id` | `int` | *(required)* | The `id` of the layer it was evaluated for.  Layers are keyed by identity rather than by value: a pass has to evaluate a layer that is the child of several parents once, and two layers that happen to hold equal parameters are still two layers with two results. |

#### `QueryCacheKey.from_query`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py:L39-L45`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py#L39-L45) (7 LOC)

```python
@classmethod
def from_query(cls, *, query: Callable, layer: Any) -> QueryCacheKey
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `Callable` — A memoized query of a layer type.
- `layer`: `Any` — A layer the query is evaluated for.

**Returns:** `QueryCacheKey` — The key of the result of the query for the layer.

**Implementation Details:**
- Key calls: `cls`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:176 (TensorizedExpectationMaximization.total_log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py:72 (QueryCache.result_of)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_query_cache.py:101 (test_the_key_of_a_query_names_the_query_and_the_layer)`

### Class `QueryCache`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py:L49-L81`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py#L49-L81) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 6 test

The results one pass over the layers has computed so far.

Layers form a directed acyclic graph, not a tree: a layer that is the child of
several parents must only be evaluated once per pass. Every method that walks the
graph takes this cache as a `cache` keyword argument and hands it down to the
calls it makes on its own children; the top level caller may omit it and gets a
fresh one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `results` | `dict[QueryCacheKey, Any]` | `field(default_factory=dict)` | The result of every query evaluated so far, per layer. |

#### `QueryCache.result_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py:L65-L72`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py#L65-L72) (8 LOC)

```python
def result_of(self, *, query: Callable, layer: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `Callable` — A memoized query of a layer type, such as `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.marginal`.
- `layer`: `Any` — A layer the query was evaluated for in this pass.

**Returns:** `Any` — What the query returned for the layer.

**Implementation Details:**
- Key calls: `QueryCacheKey.from_query`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1053 (LayeredProbabilisticCircuit.remove_variables_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_query_cache.py:66 (test_a_query_returns_and_caches_its_result_unchanged_by_default)`

#### `QueryCache.stored_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py:L74-L81`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py#L74-L81) (8 LOC)

```python
def stored_result(self, *, key: QueryCacheKey, result: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `key`: `QueryCacheKey` — Which query, evaluated for which layer, gave the result.
- `result`: `Any` — What the query computed.

**Returns:** `Any` — What the pass stores and returns as the result, the result itself; a cache that changes results on their way up the circuit overrides it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.NodeCountQueryCache.stored_result`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py:107 (memoized.wrapper)`
