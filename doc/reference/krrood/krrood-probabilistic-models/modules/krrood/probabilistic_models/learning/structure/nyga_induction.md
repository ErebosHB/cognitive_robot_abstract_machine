[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.nyga_induction`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py) (612 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 26 total functions/methods (23 active, 3 test-only, 0 unreferenced)

## Overview

Implements `NygaInduction` and `InductionStep` for fitting deterministic piecewise-uniform (`UniformDistribution`) histogram circuits over univariate continuous data (or `DiracDeltaDistribution` on degenerate single-value data). Uses exact PELT-pruned optimal partitioning (`optimal_segment_boundaries`) below `maximum_unique_values_for_optimal_partition` and greedy recursive splitting above it.

> **Module docstring:** Learning a Nyga distribution, a deterministic mixture of uniform distributions over one
continuous variable, by inducing its intervals from the sorted samples.

## Contents

- **Classes:** [`InductionStep`](#class-inductionstep) (21 methods), [`NygaInduction`](#class-nygainduction) (5 methods)

## Classes

### Class `InductionStep`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L40-L390`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L40-L390) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 9 test

A segment of the sorted, unique data that the induction either splits in two or
models with one uniform distribution.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data` | `npt.NDArray` | *(required)* | The entire sorted and unique data points. |
| `cumulative_weights` | `npt.NDArray` | *(required)* | The cumulative weights of the unique data points, starting at 0. |
| `begin_index` | `int` | *(required)* | Included index of the first data point of the segment. |
| `end_index` | `int` | *(required)* | Excluded index of the last data point of the segment. |
| `nyga_induction` | `NygaInduction` | *(required)* | The Nyga Distribution to mount the quantile distributions into and read the parameters from. |
| `minimum_split_gain` | `float` | *(required)* | The minimal gain in weighted log likelihood a split of this segment needs to be made. |

#### `InductionStep.variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L78-L82`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L78-L82) (5 LOC)

```python
@property
def variable(self) -> Continuous
```

**Explanation:** The variable of the distribution.

**Returns:** `Continuous` — Returns `self.nyga_induction.variable`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:185 (InductionStep.create_uniform_distribution_from_indices)`

#### `InductionStep.minimum_samples_per_quantile`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L85-L89`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L85-L89) (5 LOC)

```python
@property
def minimum_samples_per_quantile(self) -> int
```

**Explanation:** The minimal number of unique values on each side of a split.

**Returns:** `int` — Returns `self.nyga_induction.minimum_samples_per_quantile`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 3, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:223 (InductionStep.compute_best_split)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:224 (InductionStep.compute_best_split)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:336 (InductionStep.optimal_segment_boundaries)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:367 (InductionStep.optimal_segment_boundaries)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:356 (InductionStep.optimal_segment_boundaries)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:196 (test_leaf_node_splits_continuous_variables_with_their_split_penalty)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:170 (test_best_split_of_too_few_samples_is_none)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:206 (test_fit_has_at_most_one_piece_per_quantile)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:472 (best_penalized_log_likelihood_by_enumeration)`

#### `InductionStep.total_weights`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L92-L96`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L92-L96) (5 LOC)

```python
@property
def total_weights(self) -> float
```

**Explanation:** The total weight of the data points in the segment.

**Returns:** `float` — Returns `self.sum_weights_from_indices(self.begin_index, self.end_index)`.

**Implementation Details:**
- Key calls: `self.sum_weights_from_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:212 (InductionStep.log_likelihood_of_segments)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:284 (InductionStep.mount_uniform_distribution)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:112 (test_sum_of_weights)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:366 (test_gain_of_a_split_is_the_weighted_divergence_of_its_two_sides)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:374 (test_gain_of_a_split_is_the_weighted_divergence_of_its_two_sides)`

#### `InductionStep.left_connecting_point`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L98-L102`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L98-L102) (5 LOC)

```python
def left_connecting_point(self) -> float
```

**Explanation:** Calculate the left connecting point of the segment.

**Returns:** `float` — Returns `float(self.left_connecting_point_from_index(self.begin_index))`.

**Implementation Details:**
- Key calls: `float`, `self.left_connecting_point_from_index`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:76 (test_connecting_points_of_the_whole_data_are_its_ends)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:369 (test_gain_of_a_split_is_the_weighted_divergence_of_its_two_sides)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:368 (test_gain_of_a_split_is_the_weighted_divergence_of_its_two_sides)`

#### `InductionStep.right_connecting_point`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L104-L108`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L104-L108) (5 LOC)

```python
def right_connecting_point(self) -> float
```

**Explanation:** Calculate the right connecting point of the segment.

**Returns:** `float` — Returns `float(self.right_connecting_point_from_index(self.end_index))`.

**Implementation Details:**
- Key calls: `float`, `self.right_connecting_point_from_index`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:77 (test_connecting_points_of_the_whole_data_are_its_ends)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:369 (test_gain_of_a_split_is_the_weighted_divergence_of_its_two_sides)`

#### `InductionStep.left_connecting_point_from_index`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L110-L121`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L110-L121) (12 LOC)

```python
def left_connecting_point_from_index(self, index: int | npt.NDArray) -> npt.NDArray
```

**Explanation:** Calculate the left connecting point of segments beginning at some indices.

**Parameters:**
- `index`: `int | npt.NDArray` — The indices of the first data point of each segment.

**Returns:** `npt.NDArray` — The connecting points, in the shape of the indices.

**Implementation Details:**
- Key calls: `np.where`, `np.maximum`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:102 (InductionStep.left_connecting_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:170 (InductionStep.create_uniform_distribution_from_indices)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:211 (InductionStep.log_likelihood_of_segments)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:81 (test_connecting_points_lie_between_neighbouring_data)`

#### `InductionStep.right_connecting_point_from_index`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L123-L138`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L123-L138) (16 LOC)

```python
def right_connecting_point_from_index(self, index: int | npt.NDArray) -> npt.NDArray
```

**Explanation:** Calculate the right connecting point of segments ending at some indices.

**Parameters:**
- `index`: `int | npt.NDArray` — The excluded indices of the last data point of each segment.

**Returns:** `npt.NDArray` — The connecting points, in the shape of the indices.

**Implementation Details:**
- Key calls: `np.where`, `len`, `np.minimum`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:108 (InductionStep.right_connecting_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:175 (InductionStep.create_uniform_distribution_from_indices)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:209 (InductionStep.log_likelihood_of_segments)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:82 (test_connecting_points_lie_between_neighbouring_data)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:364 (test_gain_of_a_split_is_the_weighted_divergence_of_its_two_sides)`

#### `InductionStep.create_uniform_distribution`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L140-L146`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L140-L146) (7 LOC)

```python
def create_uniform_distribution(self) -> UniformDistribution
```

**Explanation:** Create a uniform distribution from this induction step.

**Returns:** `UniformDistribution` — Returns `self.create_uniform_distribution_from_indices(self.begin_index, self.end_index)`.

**Implementation Details:**
- Key calls: `self.create_uniform_distribution_from_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:289 (InductionStep.mount_uniform_distribution)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:86 (test_a_single_piece_spans_the_unconstrained_support)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:93 (test_a_single_piece_is_clipped_to_a_given_support)`

#### `InductionStep.create_uniform_distribution_from_indices`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L148-L185`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L148-L185) (38 LOC)

```python
def create_uniform_distribution_from_indices(self, begin_index: int, end_index: int) -> UniformDistribution
```

**Explanation:** Builds a `UniformDistribution` covering unique sorted data points from `begin_index` to `end_index`. Interior boundaries are placed at connecting midpoints (`left_connecting_point_from_index`, `right_connecting_point_from_index`) while outer endpoints start at `-inf`/`+inf` and are clipped by `self.nyga_induction.support`, with half-open `[lower, upper)` bounds on non-final segments and closed `[lower, upper]` on the last piece so consecutive pieces partition the support without overlap or gaps.

**Contract (Docstring):** Create a uniform distribution from the datapoint at `begin_index` to the
datapoint at `end_index`.

The piece touching the globally first or last datapoint of the induction is
built unbounded on that side and then intersected with
`NygaInduction.support`, so that widening the support to absorb float
instabilities - or narrowing it to stay clear of a sibling distribution
elsewhere in a larger circuit - is expressed entirely through that one
interval rather than through a separate adjustment step.

**Parameters:**
- `begin_index`: `int` — The index of the first datapoint.
- `end_index`: `int` — The index of the last datapoint.

**Returns:** `UniformDistribution`

**Implementation Details:**
- Key calls: `UniformDistribution`, `interval.intersection_with`, `SimpleInterval.from_data`, `float`, `self.right_connecting_point_from_index`, `self.left_connecting_point_from_index`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:144 (InductionStep.create_uniform_distribution)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:103 (test_an_internal_piece_spans_its_connecting_points)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:517 (optimal_pieces)`

#### `InductionStep.sum_weights_from_indices`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L187-L193`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L187-L193) (7 LOC)

```python
def sum_weights_from_indices(self, begin_index: int | npt.NDArray, end_index: int | npt.NDArray) -> float | npt.NDArray
```

**Explanation:** Sum the weights from `begin_index` (included) to `end_index` (excluded).

**Parameters:**
- `begin_index`: `int | npt.NDArray`
- `end_index`: `int | npt.NDArray`

**Returns:** `float | npt.NDArray` — Returns `self.cumulative_weights[end_index] - self.cumulative_weights[begin_index]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:96 (InductionStep.total_weights)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:208 (InductionStep.log_likelihood_of_segments)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:113 (test_sum_of_weights)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:365 (test_gain_of_a_split_is_the_weighted_divergence_of_its_two_sides)`

#### `InductionStep.log_likelihood_of_segments`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L195-L212`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L195-L212) (18 LOC)

```python
def log_likelihood_of_segments(self, begin_indices: npt.NDArray, end_indices: npt.NDArray) -> npt.NDArray
```

**Explanation:** The weighted log likelihood of the data in each segment from a begin index
(included) to an end index (excluded), under a uniform distribution over the
segment between its connecting points, weighted by the segment's share of this
step's total weight.

**Parameters:**
- `begin_indices`: `npt.NDArray` — The index of the first data point of each segment.
- `end_indices`: `npt.NDArray` — The excluded index of the last data point of each segment.

**Returns:** `npt.NDArray` — The log likelihood of each segment.

**Implementation Details:**
- Key calls: `np.log`, `self.right_connecting_point_from_index`, `self.left_connecting_point_from_index`, `self.sum_weights_from_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:234 (InductionStep.compute_best_split)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:232 (InductionStep.compute_best_split)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:246 (InductionStep.log_likelihood_without_split)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:353 (InductionStep.optimal_segment_boundaries)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:131 (split_side_log_likelihood)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:360 (test_gain_of_a_split_is_the_weighted_divergence_of_its_two_sides)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:359 (test_gain_of_a_split_is_the_weighted_divergence_of_its_two_sides)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:451 (penalized_log_likelihood)`

#### `InductionStep.compute_best_split`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L214-L238`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L214-L238) (25 LOC)

```python
def compute_best_split(self) -> tuple[float, int | None]
```

**Explanation:** Finds the single split point within `[begin_index + minimum_samples_per_quantile, end_index - minimum_samples_per_quantile]` that maximizes the summed log-likelihood of the left and right uniform segments. Evaluates all admissible split indices in one vectorized pass using `log_likelihood_of_segments`, returning `(-inf, None)` if too few unique samples remain or `(max_ll, best_split_index)` otherwise.

**Contract (Docstring):** Compute the best split of the data.

The best split of the data is computed by evaluating the log likelihood of every
possible split at once and memorizing the best one.

**Returns:** `tuple[float, int | None]` — The maximum log likelihood and the best split index.

**Implementation Details:**
- Key calls: `float`, `int`, `np.argmax`, `self.log_likelihood_of_segments`, `np.full_like`, `np.arange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 9)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:302 (InductionStep.induce)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_impurity.py:81 (test_a_numeric_split_between_two_clusters_removes_all_variance)`, `test/krrood_probabilistic_models_test/test_jpts/test_impurity.py:86 (test_a_numeric_split_puts_one_cluster_left_of_it)`, `test/krrood_probabilistic_models_test/test_jpts/test_impurity.py:100 (test_a_symbolic_split_moves_the_separated_value_to_the_front)`, `test/krrood_probabilistic_models_test/test_jpts/test_impurity.py:113 (test_no_split_is_admissible_with_too_few_samples_per_side)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:165 (test_best_split)` (+4 more)

#### `InductionStep.log_likelihood_without_split`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L240-L249`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L240-L249) (10 LOC)

```python
def log_likelihood_without_split(self) -> float
```

**Explanation:** Implementation defined in source.

**Returns:** `float` — The weighted log likelihood of the segment under one uniform distribution.

**Implementation Details:**
- Key calls: `float`, `self.log_likelihood_of_segments`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:275 (InductionStep.improvement_is_good_enough)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:138 (test_log_likelihood_without_split)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:361 (test_gain_of_a_split_is_the_weighted_divergence_of_its_two_sides)`

#### `InductionStep.construct_left_induction_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L251-L257`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L251-L257) (7 LOC)

```python
def construct_left_induction_step(self, split_index: int) -> Self
```

**Explanation:** Construct the left induction step.

**Parameters:**
- `split_index`: `int` — The index of the split.

**Returns:** `Self` — Returns `replace(self, end_index=split_index)`.

**Implementation Details:**
- Key calls: `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:309 (InductionStep.induce)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:185 (test_induction_steps_of_the_sides_share_the_data)`

#### `InductionStep.construct_right_induction_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L259-L265`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L259-L265) (7 LOC)

```python
def construct_right_induction_step(self, split_index: int) -> Self
```

**Explanation:** Construct the right induction step.

**Parameters:**
- `split_index`: `int` — The index of the split.

**Returns:** `Self` — Returns `replace(self, begin_index=split_index)`.

**Implementation Details:**
- Key calls: `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:310 (InductionStep.induce)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:186 (test_induction_steps_of_the_sides_share_the_data)`

#### `InductionStep.improvement_is_good_enough`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L267-L277`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L267-L277) (11 LOC)

```python
def improvement_is_good_enough(self, maximum_log_likelihood: float) -> bool
```

**Explanation:** Check if a split gains more than `minimum_split_gain`.

**Parameters:**
- `maximum_log_likelihood`: `float` — The log likelihood of the best split.

**Returns:** `bool` — Whether the split gains enough.

**Implementation Details:**
- Key calls: `self.log_likelihood_without_split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:304 (InductionStep.induce)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:416 (test_split_has_to_outweigh_the_penalty)`

#### `InductionStep.mount_uniform_distribution`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L279-L293`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L279-L293) (15 LOC)

```python
def mount_uniform_distribution(self) -> None
```

**Explanation:** Mount a uniform distribution over the segment into the root of the induced
circuit, weighted by the segment's share of the weight of the entire data.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.nyga_induction.root_unit.add_subcircuit`, `UnivariateContinuousLeaf`, `self.create_uniform_distribution`, `np.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:305 (InductionStep.induce)`

#### `InductionStep.induce`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L295-L311`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L295-L311) (17 LOC)

```python
def induce(self) -> list[Self]
```

**Explanation:** Perform one induction step: split the segment if that gains enough, otherwise
mount a uniform distribution over it.

**Returns:** `list[Self]` — The (possibly empty) list of new induction steps.

**Implementation Details:**
- Key calls: `self.construct_left_induction_step`, `self.construct_right_induction_step`, `self.improvement_is_good_enough`, `self.mount_uniform_distribution`, `self.compute_best_split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:320 (InductionStep.mount_greedy_partition)`

#### `InductionStep.mount_greedy_partition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L313-L320`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L313-L320) (8 LOC)

```python
def mount_greedy_partition(self) -> None
```

**Explanation:** Split the segment recursively at the best split until no split gains enough, and
mount a uniform distribution over each resulting segment.

**Returns:** `None`

**Implementation Details:**
- Key calls: `len`, `induction_steps.extend`, `induction_steps.popleft().induce`, `induction_steps.popleft`, `collections.deque`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:551 (NygaInduction.fit)`

#### `InductionStep.optimal_segment_boundaries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L322-L379`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L322-L379) (58 LOC)

```python
def optimal_segment_boundaries(self) -> list[int]
```

**Explanation:** Computes the globally optimal piecewise-uniform histogram partition of `[begin_index, end_index)` maximizing log-likelihood minus `minimum_split_gain` per split using dynamic programming (Jackson et al. 2005) accelerated by exact PELT pruning (Killick et al. 2012). Tracks active candidate starts and delayed pruning thresholds (`dominated_from`) respecting `minimum_samples_per_quantile`, then backtracks `previous_boundary` to return sorted boundary indices.

**Contract (Docstring):** Find the partition of the segment that maximizes the log likelihood minus
`minimum_split_gain` for every split, among all partitions whose parts
each hold at least `minimum_samples_per_quantile` unique values.

> **Note:**
    This is optimal partitioning :cite:p:`jackson2005algorithm` with PELT
    pruning :cite:p:`killick2012optimal`. Pruning is exact here, since a split
    never lowers the log likelihood.

**Returns:** `list[int]` — The indices that bound the parts, `begin_index` and `end_index` included.

**Implementation Details:**
- Key calls: `boundaries.append`, `int`, `range`, `self.log_likelihood_of_segments`, `np.full_like`, `np.any`, `np.argmax`, `np.where`, `np.minimum`, `np.isfinite` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:386 (InductionStep.mount_optimal_partition)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:488 (test_optimal_segment_boundaries_maximize_the_penalized_likelihood)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:519 (optimal_pieces)`

#### `InductionStep.mount_optimal_partition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L381-L390`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L381-L390) (10 LOC)

```python
def mount_optimal_partition(self) -> None
```

**Explanation:** Mount a uniform distribution over each part of
`optimal_segment_boundaries`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `itertools.pairwise`, `replace(self, begin_index=begin_index, end_index=end_index).mount_uniform_distribution`, `replace`, `self.optimal_segment_boundaries`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:549 (NygaInduction.fit)`

### Class `NygaInduction`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L397-L612`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L397-L612) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 25 test

A Nyga distribution is a way to learn a deterministic mixture of uniform
distributions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Continuous` | *(required)* | The variable of the distribution. |
| `split_penalty_factor` | `float` | `1.0` | The factor on the penalty a split has to outweigh in log likelihood.  At 1 the penalty is the Bayesian information criterion :cite:p:`schwarz1978estimating` of the two parameters a split adds. |
| `minimum_samples_per_quantile` | `int` | `2` | The minimal number of unique values on each side of a split. |
| `tolerance_at_extremes` | `float` | `1e-06` | The tolerance at the extremes of the entire distribution.  This makes the support of the distribution bigger by this value to ensure that there are no likelihood errors due to float precision. |
| `support` | `SimpleInterval` | `field(default_factory=lambda: reals().simple_sets[0])` | The allowed span of the distribution's support.  Every uniform piece the induction creates is intersected with this interval, so a sibling distribution for the same variable elsewhere in a larger circuit (e.g. another leaf of a `krrood.probabilistic_models.learning.structure.jpt.jpt.JointProbabilityTree`) can be kept from being overlapped by simply narrowing this interval instead of it.  Defaults to the entire real line; `fit` always narrows it further to at most the data's own range widened by `tolerance_at_extremes` on both sides. |
| `maximum_unique_values_for_optimal_partition` | `int` | `5000` | The largest number of unique values `fit` finds the partition with the highest penalized log likelihood for.  Data with more unique values is split greedily. |
| `probabilistic_circuit` | `ProbabilisticCircuit` | `field(init=False, default_factory=ProbabilisticCircuit, compare=False)` | The probabilistic circuit to mount the distribution into. |
| `root_unit` | `SumUnit \| None` | `field(init=False, default=None, compare=False)` | Direct reference to the circuit's root SumUnit, set once in `fit`.  Leaves are attached through this instead of `probabilistic_circuit.root` to avoid that property's O(graph size) rescan on every attach (see the note in `InductionStep.mount_uniform_distribution`). |

#### `NygaInduction.minimum_split_gain`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L466-L482`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L466-L482) (17 LOC)

```python
def minimum_split_gain(self, weights: npt.NDArray) -> float
```

**Explanation:** The gain in weighted log likelihood a split of data with these weights has to
exceed: `split_penalty_factor` times the logarithm of the effective sample
size, in the scale of the weights.

**Parameters:**
- `weights`: `npt.NDArray` — The weight of every data point.

**Returns:** `float` — The minimal gain.

**Implementation Details:**
- Key calls: `float`, `np.log`, `np.square(weights).sum`, `np.square`, `weights.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:508 (NygaInduction.initial_induction_step)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:396 (test_minimum_split_gain_of_unit_weights_is_the_bayesian_information_criterion)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:405 (test_minimum_split_gain_scales_with_the_weights)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:404 (test_minimum_split_gain_scales_with_the_weights)`

#### `NygaInduction.initial_induction_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L484-L509`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L484-L509) (26 LOC)

```python
def initial_induction_step(self, data: npt.ArrayLike, weights: npt.ArrayLike | None=None) -> InductionStep
```

**Explanation:** Prepares the root `InductionStep` from 1D sample array `data` and optional sample `weights` (defaulting to ones). Deduplicates and sorts `data` via `np.unique(..., return_inverse=True)`, sums weights per unique value using `np.bincount`, computes prefix `cumulative_weights` (leading zero), and derives `minimum_split_gain(weights)`.

**Parameters:**
- `data`: `npt.ArrayLike` — The data to fit the distribution to.
- `weights`: `npt.ArrayLike | None` = `None` — The weight of every data point; every point weighs 1 if not given.

**Returns:** `InductionStep` — The induction step over all the data, where every unique value weighs the sum of its points' weights.

**Implementation Details:**
- Key calls: `InductionStep`, `np.insert`, `np.cumsum`, `len`, `self.minimum_split_gain`, `np.bincount`, `inverse.reshape`, `np.unique`, `np.ones`, `np.asarray(weights, dtype=float).reshape` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:522 (NygaInduction.fit)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:43 (induction_step_over)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:69 (spiked_induction_step)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:379 (test_weights_of_duplicate_values_add_up)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:382 (test_weights_of_duplicate_values_add_up)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:414 (test_split_has_to_outweigh_the_penalty)` (+2 more)

#### `NygaInduction.fit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L511-L554`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L511-L554) (44 LOC)

```python
def fit(self, data: npt.ArrayLike, weights: npt.ArrayLike | None=None) -> ProbabilisticCircuit
```

**Explanation:** Fits a deterministic univariate Nyga distribution (`ProbabilisticCircuit`) to continuous 1D `data` and optional `weights`. If only one unique value exists it returns a single `DiracDeltaDistribution` leaf; otherwise it intersects `self.support` with `[min - tolerance, max + tolerance]`, creates a root `SumUnit`, dispatches to `mount_optimal_partition()` when unique values do not exceed `maximum_unique_values_for_optimal_partition` (else `mount_greedy_partition()`), and normalizes the circuit.

**Contract (Docstring):** Fit the distribution to the data.

**Parameters:**
- `data`: `npt.ArrayLike` — The data to fit the distribution to.
- `weights`: `npt.ArrayLike | None` = `None` — The weight of every data point; every point weighs 1 if not given.

**Returns:** `ProbabilisticCircuit` — The fitted distribution.

**Implementation Details:**
- Mutates state: `self.root_unit`, `self.support`
- Key calls: `self.probabilistic_circuit.normalize`, `len`, `initial_induction_step.mount_optimal_partition`, `initial_induction_step.mount_greedy_partition`, `SumUnit`, `self.support.intersection_with`, `SimpleInterval.from_data`, `DiracDeltaDistribution`, `UnivariateContinuousLeaf`, `self.initial_induction_step`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 16)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/scripts/mlflow_example.py:51 (<module>)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:455 (JointProbabilityTree.create_leaf_node)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:193 (test_leaf_node_splits_continuous_variables_with_their_split_penalty)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:203 (test_fit_without_an_improving_split_is_one_leaf)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:211 (test_fit_has_at_most_one_leaf_per_minimal_number_of_samples)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:290 (test_serialization_round_trip)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:209 (test_fit_has_at_most_one_piece_per_quantile)` (+11 more)

#### `NygaInduction.empty_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L556-L560`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L556-L560) (5 LOC)

```python
def empty_copy(self) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — An induction with the same parameters and an empty circuit.

**Implementation Details:**
- Key calls: `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:771 (SumUnit.mount_with_interaction_terms)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:438 (test_empty_copy_keeps_every_parameter)`

#### `NygaInduction.from_uniform_mixture`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L563-L612`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py#L563-L612) (50 LOC)

```python
@staticmethod
def from_uniform_mixture(mixture: ProbabilisticCircuit) -> ProbabilisticCircuit
```

**Explanation:** Converts an arbitrary (possibly overlapping/non-deterministic) univariate `ProbabilisticCircuit` of `UniformDistribution` leaves into an equivalent deterministic Nyga histogram circuit. Collects and sorts all leaf interval endpoints into elementary disjoint bins (`closed_open`, with final bin `closed`), evaluates each bin's exact probability under `mixture.probability_of_simple_event`, and wires each uniform bin leaf under a root `SumUnit` with weight `log(weight)`.

**Contract (Docstring):** Construct a Nyga Distribution from a mixture of uniform distributions.

The mixture does not have to be deterministic.

**Parameters:**
- `mixture`: `ProbabilisticCircuit` — An arbitrary, univariate mixture of uniform distributions

**Returns:** `ProbabilisticCircuit` — A Nyga Distribution describing the same function.

**Implementation Details:**
- Key calls: `enumerate`, `zip`, `len`, `closed`, `closed_open`, `UniformDistribution`, `UnivariateContinuousLeaf`, `mixture.probability_of_simple_event`, `SimpleEvent.from_data`, `root.add_subcircuit` (+8 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:242 (test_from_mixture_of_overlapping_uniform_distributions)`
