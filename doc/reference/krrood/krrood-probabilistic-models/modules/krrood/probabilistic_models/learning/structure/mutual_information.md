[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.mutual_information`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py) (228 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 4 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Defines pairwise mutual-information estimators (`MutualInformationEstimator`, `BinnedMutualInformation`, `GaussianMutualInformation`, `NearestNeighbourMutualInformation`) returning symmetric zero-diagonal MI matrices for Chow-Liu tree construction and LearnSPN independence testing across continuous and symbolic data.

> **Module docstring:** Estimators of the mutual information between every pair of variables of a dataset, which
Chow-Liu trees are built on.

## Contents

- **Classes:** [`MutualInformationEstimator`](#class-mutualinformationestimator) (1 methods), [`BinnedMutualInformation`](#class-binnedmutualinformation) (3 methods), [`GaussianMutualInformation`](#class-gaussianmutualinformation) (1 methods), [`NearestNeighbourMutualInformation`](#class-nearestneighbourmutualinformation) (2 methods)

## Classes

### Class `MutualInformationEstimator`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L29-L44`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L29-L44) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 5 test

A way of estimating the mutual information in nats between every pair of columns of
a dataset.

#### `MutualInformationEstimator.estimate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L36-L44`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L36-L44) (9 LOC)

```python
@abstractmethod
def estimate(self, *, variables: SortedSet, data: npt.NDArray[np.float64]) -> npt.NDArray[np.float64]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `variables`: `SortedSet` — The variables, one per column.
- `data`: `npt.NDArray[np.float64]` — The rows, encoded as the circuits read them.

**Returns:** `npt.NDArray[np.float64]` — The symmetric matrix of mutual information, zero on the diagonal.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Overridden by: `krrood.probabilistic_models.learning.structure.mutual_information.BinnedMutualInformation.estimate`, `krrood.probabilistic_models.learning.structure.mutual_information.GaussianMutualInformation.estimate`, `krrood.probabilistic_models.learning.structure.mutual_information.NearestNeighbourMutualInformation.estimate`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:427 (HiddenChowLiuTree.build_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:57 (test_chow_liu_tree_joins_the_most_dependent_pairs)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:268 (test_every_estimate_is_symmetric_with_a_zero_diagonal)`

### Class `BinnedMutualInformation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L48-L129`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L48-L129) | **Bases:** `MutualInformationEstimator` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 13 test

The mutual information of the empirical distribution of the rows discretized by the
`krrood.probabilistic_models.causal_structure.discretization.Discretizer`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_bins` | `int` | `10` | The number of quantile bins a continuous variable with many values is cut into. |
| `rows_per_chunk` | `int` | `65536` | The number of rows counted at once, which bounds the memory of the count to about four bytes per row of a chunk and level of every variable. |

#### `BinnedMutualInformation.discretize_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L65-L85`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L65-L85) (21 LOC)

```python
def discretize_rows(self, *, variables: SortedSet, data: npt.NDArray[np.float64]) -> npt.NDArray[np.int64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet` — The variables, one per column.
- `data`: `npt.NDArray[np.float64]` — The rows, encoded as the circuits read them.

**Returns:** `npt.NDArray[np.int64]` — The level of every value, counted from zero per variable; every state of a symbolic variable is a level of its own.

**Implementation Details:**
- Key calls: `levels.to_numpy`, `Discretizer(bin_count=self.number_of_bins).fit_transform`, `Discretizer`, `pd.DataFrame`, `isinstance`, `data[:, index].astype`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:603 (LearnSumProductNetwork.build_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:91 (BinnedMutualInformation.estimate)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:72 (test_continuous_column_with_many_values_is_cut_into_equally_populated_bins)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:87 (test_symbolic_column_keeps_a_level_per_state_however_many_states_it_has)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:129 (test_clustering_of_binned_continuous_rows_finds_few_clusters)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:204 (test_independent_groups_are_the_pairs_that_copy_each_other)`

#### `BinnedMutualInformation.estimate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L87-L92`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L87-L92) (6 LOC)

```python
def estimate(self, *, variables: SortedSet, data: npt.NDArray[np.float64]) -> npt.NDArray[np.float64]
```

**Explanation:** Estimates the pairwise mutual information matrix across mixed `variables` on `data` by discretizing columns into integer levels with `self.discretize_rows` and passing them to `self.estimate_from_levels`.

**Parameters:**
- `variables`: `SortedSet` — The variables, one per column.
- `data`: `npt.NDArray[np.float64]` — The rows, encoded as the circuits read them.

**Returns:** `npt.NDArray[np.float64]` — The symmetric matrix of mutual information, zero on the diagonal.

**Implementation Details:**
- Key calls: `self.estimate_from_levels`, `self.discretize_rows`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overrides: `krrood.probabilistic_models.learning.structure.mutual_information.MutualInformationEstimator.estimate`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:127 (FoundationPoseEstimator.estimate_pose)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:103 (test_binned_mutual_information_of_a_copy_is_its_entropy_and_of_noise_is_small)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:117 (test_binned_mutual_information_counted_in_chunks_is_that_of_all_rows_at_once)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:120 (test_binned_mutual_information_counted_in_chunks_is_that_of_all_rows_at_once)`

#### `BinnedMutualInformation.estimate_from_levels`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L94-L129`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L94-L129) (36 LOC)

```python
def estimate_from_levels(self, *, levels: npt.NDArray[np.int64]) -> npt.NDArray[np.float64]
```

**Explanation:** Computes the exact empirical pairwise mutual information matrix (in nats, zero diagonal) across all pairs of discretized columns in `levels`. Accumulates the block joint co-occurrence matrix in chunks of `self.rows_per_chunk` via `one_hot.T @ one_hot`, evaluates `p_ij * log(p_ij / (p_i * p_j))` on non-zero entries, and aggregates per-level contributions into variable pairs via indicator projection `level_of_variable.T @ terms @ level_of_variable`.

**Parameters:**
- `levels`: `npt.NDArray[np.int64]` — The level of every value, counted from zero per column, as `discretize_rows` gives them.

**Returns:** `npt.NDArray[np.float64]` — The symmetric matrix of the mutual information of the empirical distribution of the levels, zero on the diagonal.

**Implementation Details:**
- Key calls: `np.fill_diagonal`, `np.arange`, `np.repeat`, `np.zeros`, `np.errstate`, `np.where`, `np.log`, `np.outer`, `np.diag`, `range` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:685 (LearnSumProductNetwork.independent_groups)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:90 (BinnedMutualInformation.estimate)`

### Class `GaussianMutualInformation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L133-L159`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L133-L159) | **Bases:** `MutualInformationEstimator` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 9 test

The mutual information of the Gaussian with the correlations of the rows,
:math:`-\frac{1}{2} \log(1 - \rho^2)` for a pair of correlation :math:`\rho`.

It measures linear dependence only and is defined for continuous variables only.

#### `GaussianMutualInformation.estimate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L141-L159`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L141-L159) (19 LOC)

```python
def estimate(self, *, variables: SortedSet, data: npt.NDArray[np.float64]) -> npt.NDArray[np.float64]
```

**Explanation:** Estimates pairwise mutual information under a Gaussian assumption for pure-continuous variables (`UnsupportedMutualInformationVariableError` if any non-`Continuous` variable is present). Computes the Pearson correlation matrix via `np.corrcoef`, caps $r^2$ just below `1.0` with `np.nextafter(1.0, 0.0)` to avoid infinities, returns `-0.5 * log1p(-r^2)`, and zeroes the diagonal.

**Parameters:**
- `variables`: `SortedSet` — The variables, one per column.
- `data`: `npt.NDArray[np.float64]` — The rows, encoded as the circuits read them.

**Returns:** `npt.NDArray[np.float64]` — The symmetric matrix of mutual information, zero on the diagonal.

**Implementation Details:**
- Key calls: `np.fill_diagonal`, `np.log1p`, `np.minimum`, `np.atleast_2d`, `np.nextafter`, `np.errstate`, `np.nan_to_num`, `np.corrcoef`, `isinstance`, `UnsupportedMutualInformationVariableError`
- Raises: `UnsupportedMutualInformationVariableError` (If a variable is not continuous.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overrides: `krrood.probabilistic_models.learning.structure.mutual_information.MutualInformationEstimator.estimate`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:127 (FoundationPoseEstimator.estimate_pose)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:136 (test_gaussian_mutual_information_is_that_of_the_correlation)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:151 (test_gaussian_mutual_information_of_a_perfect_correlation_is_finite)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:165 (test_gaussian_mutual_information_refuses_symbolic_variables)`

### Class `NearestNeighbourMutualInformation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L163-L228`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L163-L228) | **Bases:** `MutualInformationEstimator` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 11 test

The nearest neighbour estimate of the mutual information
:cite:`kraskov2004estimating` as `sklearn.feature_selection` computes it, for
symbolic and continuous variables alike, averaged over both directions of every
pair.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `neighbours` | `int` | `3` | The number of neighbours of every row the estimate counts in. |
| `seed` | `int` | `0` | The seed of the rows sampled and of the noise added to continuous values to break ties. |
| `maximum_rows` | `int \| None` | `10000` | The most rows the estimate is computed on, sampled without replacement from more; every row if `None`. |

#### `NearestNeighbourMutualInformation.rows_to_estimate_on`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L188-L202`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L188-L202) (15 LOC)

```python
def rows_to_estimate_on(self, *, data: npt.NDArray[np.float64]) -> npt.NDArray[np.float64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `npt.NDArray[np.float64]` — The rows.

**Returns:** `npt.NDArray[np.float64]` — The rows themselves if there are at most `maximum_rows`, else that many of them drawn without replacement.

**Implementation Details:**
- Key calls: `np.random.default_rng(self.seed).choice`, `np.random.default_rng`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:207 (NearestNeighbourMutualInformation.estimate)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:209 (test_nearest_neighbours_are_estimated_on_at_most_the_maximum_number_of_rows)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:224 (test_nearest_neighbours_are_estimated_on_every_row_up_to_the_maximum)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:243 (test_nearest_neighbour_mutual_information_is_that_of_the_rows_estimated_on)`

#### `NearestNeighbourMutualInformation.estimate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py:L204-L228`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/mutual_information.py#L204-L228) (25 LOC)

```python
def estimate(self, *, variables: SortedSet, data: npt.NDArray[np.float64]) -> npt.NDArray[np.float64]
```

**Explanation:** Estimates pairwise mutual information for mixed continuous and discrete variables using scikit-learn's k-nearest-neighbour estimators (`mutual_info_classif` for discrete targets and `mutual_info_regression` for continuous targets). Subsamples rows via `rows_to_estimate_on`, remaps discrete columns to contiguous integers, computes directed MI rows for every variable, symmetrizes `(directed + directed.T) / 2.0`, and zeroes the diagonal.

**Parameters:**
- `variables`: `SortedSet` — The variables, one per column.
- `data`: `npt.NDArray[np.float64]` — The rows, encoded as the circuits read them.

**Returns:** `npt.NDArray[np.float64]` — The symmetric matrix of mutual information, zero on the diagonal.

**Implementation Details:**
- Key calls: `np.fill_diagonal`, `np.stack`, `mutual_info_classif if symbolic[index] else mutual_info_regression`, `range`, `len`, `np.flatnonzero(symbolic).tolist`, `np.flatnonzero`, `np.unique`, `rows.copy`, `np.array` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Overrides: `krrood.probabilistic_models.learning.structure.mutual_information.MutualInformationEstimator.estimate`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:127 (FoundationPoseEstimator.estimate_pose)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:179 (test_nearest_neighbour_mutual_information_of_gaussians_is_close_to_the_closed_form)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:195 (test_nearest_neighbour_mutual_information_of_a_symbolic_copy_is_its_entropy)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:242 (test_nearest_neighbour_mutual_information_is_that_of_the_rows_estimated_on)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:241 (test_nearest_neighbour_mutual_information_is_that_of_the_rows_estimated_on)`
