[Master Index](../../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.hyperrectangle_array`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py) (219 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Defines `HyperrectangleArray`, representing batches of axis-aligned multi-dimensional boxes via `interval` (`(..., d, 2)`) and open/closed `bounds` (`(..., d, 2)`). Provides vectorized broadcasting box intersection (`intersection_with`), open/closed point containment (`contains`), `SimpleEvent` conversion, variable projection (`over`), broadcasting, translation, and scaling.

> **Module docstring:** Hyperrectangles a multivariate Gaussian layer is integrated over, stored as an array.

## Contents

- **Classes:** [`HyperrectangleArray`](#class-hyperrectanglearray) (14 methods)

## Classes

### Class `HyperrectangleArray`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L26-L219`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L26-L219) | **Decorators:** `@dataclass` | **Class references:** 20 prod, 11 test

Hyperrectangles, which are axis-aligned boxes, over the variables in the scope of a
layer: one simple interval per variable and hyperrectangle.

The leading axes enumerate the hyperrectangles: a single one has the shape
(#variables of the layer, 2), one per node (#nodes, #variables of the layer, 2).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interval` | `NodeScopeIntervals` | *(required)* | The lower and upper bound of every interval. |
| `bounds` | `NodeScopeIntervalBounds` | *(required)* | Whether the lower and upper bound of every interval are open or closed. |

#### `HyperrectangleArray.of_simple_intervals`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L46-L60`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L46-L60) (15 LOC)

```python
@classmethod
def of_simple_intervals(cls, intervals: Sequence[SimpleInterval]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `intervals`: `Sequence[SimpleInterval]` — One simple interval per variable in the scope of a layer.

**Returns:** `Self` — The hyperrectangle they span.

**Implementation Details:**
- Key calls: `cls`, `np.array`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:171 (AbstractMultivariateGaussianLayer.hyperrectangles_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:147 (TruncatedMultivariateGaussianLayer.from_distributions)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:20 (hyperrectangle_of)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:61 (hyperrectangles_of)`

#### `HyperrectangleArray.stack`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L63-L71`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L63-L71) (9 LOC)

```python
@classmethod
def stack(cls, hyperrectangles: list[Self]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `hyperrectangles`: `list[Self]` — Single hyperrectangles over the same variables.

**Returns:** `Self` — All of them along a new first axis, one per node.

**Implementation Details:**
- Key calls: `cls`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:145 (TruncatedMultivariateGaussianLayer.from_distributions)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:49 (per_node)`

#### `HyperrectangleArray.concatenate`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L74-L82`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L74-L82) (9 LOC)

```python
@classmethod
def concatenate(cls, arrays: list[Self]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arrays`: `list[Self]` — Hyperrectangles over the same variables, one per node each.

**Returns:** `Self` — All of their hyperrectangles, in order.

**Implementation Details:**
- Key calls: `cls`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:191 (TruncatedMultivariateGaussianLayer.concatenate)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:67 (test_concatenate_joins_the_nodes_in_order)`

#### `HyperrectangleArray.lower`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L85-L89`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L85-L89) (5 LOC)

```python
@property
def lower(self) -> np.ndarray
```

**Explanation:** Read-only property returning `self.interval[..., 0]`.

**Returns:** `np.ndarray` — The lower bound of every interval.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 1, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:103 (HyperrectangleArray.is_whole_space)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:113 (HyperrectangleArray.intersection_with)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:158 (HyperrectangleArray.contains)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:132 (MultivariateGaussianArray.log_probability_of_hyperrectangles)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:133 (MultivariateGaussianArray.log_probability_of_hyperrectangles)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:157 (MultivariateGaussianArray.log_probability_of_hyperrectangles)` (+3 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:62 (test_lower_and_upper_are_the_ends_of_the_intervals)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:85 (test_translated_moves_both_ends_of_every_interval)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:93 (test_scaled_multiplies_both_ends_of_every_interval)`

#### `HyperrectangleArray.upper`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L92-L96`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L92-L96) (5 LOC)

```python
@property
def upper(self) -> np.ndarray
```

**Explanation:** Read-only property returning `self.interval[..., 1]`.

**Returns:** `np.ndarray` — The upper bound of every interval.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 1, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:103 (HyperrectangleArray.is_whole_space)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:114 (HyperrectangleArray.intersection_with)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:159 (HyperrectangleArray.contains)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:132 (MultivariateGaussianArray.log_probability_of_hyperrectangles)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:134 (MultivariateGaussianArray.log_probability_of_hyperrectangles)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:156 (MultivariateGaussianArray.log_probability_of_hyperrectangles)` (+3 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:63 (test_lower_and_upper_are_the_ends_of_the_intervals)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:86 (test_translated_moves_both_ends_of_every_interval)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:94 (test_scaled_multiplies_both_ends_of_every_interval)`

#### `HyperrectangleArray.is_whole_space`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L99-L103`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L99-L103) (5 LOC)

```python
@property
def is_whole_space(self) -> bool
```

**Explanation:** Read-only property returning `bool(np.all(self.lower == -np.inf) and np.all(self.upper == np.inf))`.

**Returns:** `bool` — Whether every hyperrectangle leaves every variable unbounded.

**Implementation Details:**
- Key calls: `bool`, `np.all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:210 (MultivariateGaussianLayer.type_of_layer_truncated_to_hyperrectangle)`

#### `HyperrectangleArray.intersection_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L105-L146`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L105-L146) (42 LOC)

```python
def intersection_with(self, other: HyperrectangleArray) -> HyperrectangleArray
```

**Explanation:** Computes the element-wise axis-aligned intersection of `self` with a broadcast-compatible `other` `HyperrectangleArray`. Broadcasts lower/upper coordinates and open/closed flags, picks tighter endpoints (`maximum` of lowers, `minimum` of uppers) with `Bound.OPEN` taking precedence via `np.maximum` whenever endpoints coincide, and returns the intersected `HyperrectangleArray`.

**Parameters:**
- `other`: `HyperrectangleArray` — Hyperrectangles whose shape broadcasts against these.

**Returns:** `HyperrectangleArray` — The intersection of every hyperrectangle with the matching one of `other`. Where two bounds coincide the result is open if either of them is. `Bound.OPEN` is the larger value, so that is a maximum.

**Implementation Details:**
- Key calls: `HyperrectangleArray`, `np.stack`, `np.maximum`, `np.minimum`, `np.where`, `np.broadcast_arrays`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 12, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:263 (TruncatedMultivariateGaussianLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:351 (TruncatedMultivariateGaussianLayer.log_truncated_of_hyperrectangle)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:178 (test_overlapping_components_are_reported_with_their_overlap)`, `test/krrood_test/test_random_events/test_interval.py:16 (SimpleIntervalTestCase.test_intersection)`, `test/krrood_test/test_random_events/test_interval.py:22 (SimpleIntervalTestCase.test_intersection)`, `test/krrood_test/test_random_events/test_interval.py:141 (IntervalTestCase.test_intersection_with_self)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:124 (test_stages_cover_the_ripeness_scale_without_overlap)`

#### `HyperrectangleArray.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L148-L160`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L148-L160) (13 LOC)

```python
def contains(self, values: SampleScopeValues) -> SampleNodeMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `SampleScopeValues` — Points over the variables of the hyperrectangles, shape (#samples, #variables of the layer).

**Returns:** `SampleNodeMask` — Whether every hyperrectangle, one per node, contains every point, shape (#samples, #nodes).

**Implementation Details:**
- Key calls: `(left & right).all`, `np.where`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:225 (TruncatedMultivariateGaussianLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:388 (TruncatedMultivariateGaussianLayer.log_conditional_of_values)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:100 (test_contains_respects_open_ends)`

#### `HyperrectangleArray.simple_event_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L162-L178`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L162-L178) (17 LOC)

```python
def simple_event_of(self, index: int, variables: Sequence[Variable]) -> SimpleEvent
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `index`: `int` — The index of a hyperrectangle along the first axis.
- `variables`: `Sequence[Variable]` — The variables of the hyperrectangle.

**Returns:** `SimpleEvent` — That hyperrectangle as a simple event.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `SimpleInterval.from_data(lower=float(self.interval[index, position, 0]), upper=float(self.interval[index, position, 1]),`, `SimpleInterval.from_data`, `float`, `Bound`, `int`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:120 (TruncatedMultivariateGaussianLayer.node_distribution)`

#### `HyperrectangleArray.select`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L180-L185`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L180-L185) (6 LOC)

```python
def select(self, indices: NodeSelection) -> HyperrectangleArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `indices`: `NodeSelection` — A mask or index array over the first axis.

**Returns:** `HyperrectangleArray` — The selected hyperrectangles.

**Implementation Details:**
- Key calls: `HyperrectangleArray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:175 (TruncatedMultivariateGaussianLayer.with_nodes)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_collision_matrix_tool.py:133 (wait_until_ready)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:108 (test_select_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:67 (test_concatenate_joins_the_nodes_in_order)`

#### `HyperrectangleArray.over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L187-L194`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L187-L194) (8 LOC)

```python
def over(self, positions: NodeIndices) -> HyperrectangleArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `positions`: `NodeIndices` — Positions of variables of the hyperrectangles.

**Returns:** `HyperrectangleArray` — The hyperrectangles over only those variables, in that order.

**Implementation Details:**
- Key calls: `HyperrectangleArray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:388 (TruncatedMultivariateGaussianLayer.log_conditional_of_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:398 (TruncatedMultivariateGaussianLayer.log_conditional_of_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:427 (TruncatedMultivariateGaussianLayer.reorder_scope)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:77 (test_over_keeps_the_variables_in_the_given_order)`

#### `HyperrectangleArray.translated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L196-L201`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L196-L201) (6 LOC)

```python
def translated(self, offsets: np.ndarray) -> HyperrectangleArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `offsets`: `np.ndarray` — What to move every variable by.

**Returns:** `HyperrectangleArray` — The moved hyperrectangles.

**Implementation Details:**
- Key calls: `HyperrectangleArray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:435 (TruncatedMultivariateGaussianLayer.apply_translation_own)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:84 (test_translated_moves_both_ends_of_every_interval)`

#### `HyperrectangleArray.scaled`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L203-L208`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L203-L208) (6 LOC)

```python
def scaled(self, factors: np.ndarray) -> HyperrectangleArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `factors`: `np.ndarray` — What to multiply every variable by.

**Returns:** `HyperrectangleArray` — The scaled hyperrectangles.

**Implementation Details:**
- Key calls: `HyperrectangleArray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:443 (TruncatedMultivariateGaussianLayer.apply_scaling_own)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:102 (test_scaled_multiplies_every_entry_once_per_index)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:92 (test_scaled_multiplies_both_ends_of_every_interval)`

#### `HyperrectangleArray.broadcast_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:L210-L219`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py#L210-L219) (10 LOC)

```python
def broadcast_to(self, number_of_hyperrectangles: int) -> HyperrectangleArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `number_of_hyperrectangles`: `int` — How many copies to make of this single hyperrectangle.

**Returns:** `HyperrectangleArray` — The copies, one per entry of the first axis.

**Implementation Details:**
- Key calls: `HyperrectangleArray`, `np.tile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:226 (MultivariateGaussianLayer.log_truncated_of_hyperrectangle)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:61 (hyperrectangles_of)`
