[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.learn_sum_product_network.learn_sum_product_network`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py) (733 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 5 classes, 0 top-level functions, 22 total functions/methods (22 active, 0 test-only, 0 unreferenced)

## Overview

Implements LearnSPN (Gens & Domingos 2013) via `HardIncrementalExpectationMaximization`, `LogarithmicProbabilityTables`, `NaiveBayesMixture`, `RowsAndVariablesToLearn`, and `LearnSumProductNetwork`. Alternates G-test pairwise independence splitting into `ProductUnit`s and penalized online Naive-Bayes clustering into `SumUnit`s before fitting univariate leaves and converting to a `LayeredProbabilisticCircuit`.

> **Module docstring:** Structure learning of sum product networks of :cite:`gens2013learning`: split the
variables into the groups the data shows independent below a product, else cluster the
rows below a sum, and recurse until single variables remain.

## Contents

- **Classes:** [`HardIncrementalExpectationMaximization`](#class-hardincrementalexpectationmaximization) (3 methods), [`LogarithmicProbabilityTables`](#class-logarithmicprobabilitytables) (0 methods), [`NaiveBayesMixture`](#class-naivebayesmixture) (15 methods), [`RowsAndVariablesToLearn`](#class-rowsandvariablestolearn) (0 methods), [`LearnSumProductNetwork`](#class-learnsumproductnetwork) (4 methods)

## Classes

### Class `HardIncrementalExpectationMaximization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L62-L181`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L62-L181) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 8 test

Clusters rows of discrete levels by hard incremental expectation maximization
:cite:`neal1998view` over a naive Bayes mixture, with the prior
:math:`P(S) \propto e^{-\lambda C K}` on the number of clusters :math:`C`, where
:math:`K` is the number of free parameters a cluster has, :math:`|V|` for binary
variables.

Every visited row moves to its most probable cluster, possibly a new one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cluster_penalty` | `float` | `0.2` | The penalty :math:`\lambda` per cluster and free parameter of a cluster on the log posterior. |
| `most_rows_clustered` | `int \| None` | `None` | The most rows the restarts visit, drawn without replacement from more; the other rows join their most probable cluster.  Every row is visited if `None`. |
| `pseudocount` | `float` | `0.1` | The count added to every level of every variable in every cluster. |
| `restarts` | `int` | `10` | The number of clusterings started from no cluster, of which the one with the highest posterior is kept. |
| `passes` | `int` | `4` | The number of times every restart visits the rows, each time in a new random order. |

#### `HardIncrementalExpectationMaximization.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L103-L108`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L103-L108) (6 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `NoRestartsError`
- Raises: `NoRestartsError` (If `restarts` is smaller than one.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HardIncrementalExpectationMaximization.cluster`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L110-L153`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L110-L153) (44 LOC)

```python
def cluster(self, *, levels: npt.NDArray[np.int64], random_number_generator: np.random.Generator) -> npt.NDArray[np.int64]
```

**Explanation:** Partitions discretized rows `levels` into clusters using penalized hard incremental EM over a `NaiveBayesMixture`. Optionally subsamples up to `self.most_rows_clustered` rows, runs `self.restarts` passes via `self.restart` selecting the clustering that maximizes log-likelihood minus `cluster_penalty * num_clusters * num_free_parameters`, and assigns any unvisited rows to their maximum-likelihood clusters via `mixture.most_probable_clusters`.

**Parameters:**
- `levels`: `npt.NDArray[np.int64]` — The level of every value, counted from zero per column.
- `random_number_generator`: `np.random.Generator` — The source of the orders the rows are visited in.

**Returns:** `npt.NDArray[np.int64]` — The cluster of every row, numbered from zero without gaps.

**Implementation Details:**
- Key calls: `mixture.most_probable_clusters`, `len`, `range`, `self.restart`, `sample.logarithmic_likelihood`, `labels.max`, `np.arange`, `mixture.restricted_to_rows`, `np.sort`, `random_number_generator.choice` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:641 (LearnSumProductNetwork.expand)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:65 (test_clustering_separates_two_distant_groups_of_rows)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:113 (test_small_cluster_penalty_gives_every_distinct_row_a_cluster)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:131 (test_clustering_of_binned_continuous_rows_finds_few_clusters)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:149 (test_rows_beyond_those_clustered_join_their_most_probable_cluster)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:164 (test_large_cluster_penalty_keeps_every_row_in_one_cluster)`

#### `HardIncrementalExpectationMaximization.restart`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L155-L181`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L155-L181) (27 LOC)

```python
def restart(self, *, mixture: NaiveBayesMixture, random_number_generator: np.random.Generator) -> npt.NDArray[np.int64]
```

**Explanation:** Executes one randomized restart of online hard EM clustering on `mixture` over `self.passes` full sweeps of randomly permuted row indices. For each row, it removes the row from its current cluster, compares the best existing cluster's log joint probability against `new_cluster_score` (likelihood in an empty cluster minus `cluster_penalty * number_of_free_parameters`), and either assigns the row to the winning cluster or spawns a new cluster.

**Parameters:**
- `mixture`: `NaiveBayesMixture` — The mixture over the rows to visit.
- `random_number_generator`: `np.random.Generator` — The source of the orders the rows are visited in.

**Returns:** `npt.NDArray[np.int64]` — The cluster of every row after `passes` passes, numbered from zero without gaps.

**Implementation Details:**
- Key calls: `mixture.labels.copy`, `range`, `random_number_generator.permutation`, `mixture.remove`, `int`, `mixture.logarithmic_joint_probabilities`, `len`, `scores.max`, `mixture.add`, `scores.argmax` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:139 (HardIncrementalExpectationMaximization.cluster)`

### Class `LogarithmicProbabilityTables`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L185-L198`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L185-L198) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The logarithmic probabilities of a naive Bayes mixture fitted to clustered rows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `levels` | `npt.NDArray[np.float64]` | *(required)* | The smoothed log-probability of every level in every cluster, one row per cluster. |
| `clusters` | `npt.NDArray[np.float64]` | *(required)* | The log-probability of every cluster. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NaiveBayesMixture`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L202-L494`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L202-L494) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

The counts of a naive Bayes mixture whose clusters hold rows of discrete levels
wholly, and the logarithms that score a row in each cluster.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `flat_levels` | `npt.NDArray[np.int64]` | *(required)* | The level of every value offset by the levels of the columns before it, so that every level of every column has one index. |
| `number_of_levels` | `npt.NDArray[np.int64]` | *(required)* | The number of levels of every column. |
| `pseudocount` | `float` | *(required)* | The count added to every level of every column in every cluster. |
| `number_of_clusters` | `int` | `field(init=False, default=0)` | The number of clusters; the leading rows of the tables below belong to them. |
| `counts` | `npt.NDArray[np.float64]` | `field(init=False)` | The number of rows of every cluster with every level, one row per cluster. |
| `logarithmic_smoothed_counts` | `npt.NDArray[np.float64]` | `field(init=False)` | The logarithm of `counts` plus `pseudocount`. |
| `sizes` | `npt.NDArray[np.float64]` | `field(init=False)` | The number of rows of every cluster. |
| `logarithmic_normalizers` | `npt.NDArray[np.float64]` | `field(init=False)` | The logarithm of the smoothed number of rows of every cluster, summed over the columns. |
| `labels` | `npt.NDArray[np.int64]` | `field(init=False)` | The cluster of every row, `-1` for a row in none; the clusters stay numbered from zero without gaps. |

#### `NaiveBayesMixture.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L256-L260`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L256-L260) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Starts without clusters.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.clear`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `NaiveBayesMixture.from_levels`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L263-L281`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L263-L281) (19 LOC)

```python
@classmethod
def from_levels(cls, *, levels: npt.NDArray[np.int64], pseudocount: float) -> NaiveBayesMixture
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `levels`: `npt.NDArray[np.int64]` — The level of every value, counted from zero per column.
- `pseudocount`: `float` — The count added to every level.

**Returns:** `NaiveBayesMixture` — The mixture over the rows, without clusters, counting only the levels the rows hold.

**Implementation Details:**
- Key calls: `cls`, `np.concatenate`, `np.cumsum`, `observed_levels.max`, `np.column_stack`, `np.unique`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:122 (HardIncrementalExpectationMaximization.cluster)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:82 (test_a_new_cluster_gives_a_row_the_likelihood_of_the_row_alone)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:97 (test_levels_missing_from_the_rows_do_not_count)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:98 (test_levels_missing_from_the_rows_do_not_count)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:177 (test_mixture_restricted_to_rows_counts_levels_as_the_whole_mixture)`

#### `NaiveBayesMixture.restricted_to_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L283-L293`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L283-L293) (11 LOC)

```python
def restricted_to_rows(self, *, rows: npt.NDArray[np.int64]) -> NaiveBayesMixture
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `npt.NDArray[np.int64]` — The indices of some rows.

**Returns:** `NaiveBayesMixture` — The mixture over only those rows, without clusters, with the levels of every column counted as in this mixture.

**Implementation Details:**
- Key calls: `NaiveBayesMixture`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:135 (HardIncrementalExpectationMaximization.cluster)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:179 (test_mixture_restricted_to_rows_counts_levels_as_the_whole_mixture)`

#### `NaiveBayesMixture.number_of_rows`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L296-L300`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L296-L300) (5 LOC)

```python
@property
def number_of_rows(self) -> int
```

**Explanation:** The number of rows.

**Returns:** `int` — Returns `len(self.flat_levels)`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 12, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:136 (HardIncrementalExpectationMaximization.cluster)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:174 (HardIncrementalExpectationMaximization.restart)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:332 (NaiveBayesMixture.clear)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:485 (NaiveBayesMixture.most_probable_clusters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:486 (NaiveBayesMixture.most_probable_clusters)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:76 (DependentBits.rows)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:79 (DependentBits.rows)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:83 (DependentBits.rows)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:352 (reduced_by_definition)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:153 (test_reduce_by_row_with_logaddexp_is_the_logsumexp_of_every_row)` (+2 more)

#### `NaiveBayesMixture.number_of_free_parameters`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L303-L308`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L303-L308) (6 LOC)

```python
@property
def number_of_free_parameters(self) -> int
```

**Explanation:** The number of probabilities of levels a cluster has that its normalization does
not fix, one per binary column.

**Returns:** `int` — Returns `int((self.number_of_levels - 1).sum())`.

**Implementation Details:**
- Key calls: `int`, `(self.number_of_levels - 1).sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:147 (HardIncrementalExpectationMaximization.cluster)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:171 (HardIncrementalExpectationMaximization.restart)`

#### `NaiveBayesMixture.logarithmic_likelihood_in_new_cluster`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L311-L321`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L311-L321) (11 LOC)

```python
@property
def logarithmic_likelihood_in_new_cluster(self) -> float
```

**Explanation:** The log-likelihood of any row in a new cluster of that row alone, whose every
level is smoothed by `pseudocount`.

**Returns:** `float` — Returns `float((np.log1p(self.pseudocount) - np.log1p(self.pseudocount * self.number_of_levels)).sum())`.

**Implementation Details:**
- Key calls: `float`, `(np.log1p(self.pseudocount) - np.log1p(self.pseudocount * self.number_of_levels)).sum`, `np.log1p`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:170 (HardIncrementalExpectationMaximization.restart)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:87 (test_a_new_cluster_gives_a_row_the_likelihood_of_the_row_alone)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:103 (test_levels_missing_from_the_rows_do_not_count)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:102 (test_levels_missing_from_the_rows_do_not_count)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:184 (test_mixture_restricted_to_rows_counts_levels_as_the_whole_mixture)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:183 (test_mixture_restricted_to_rows_counts_levels_as_the_whole_mixture)`

#### `NaiveBayesMixture.clear`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L323-L332`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L323-L332) (10 LOC)

```python
def clear(self) -> None
```

**Explanation:** Removes every cluster.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.counts`, `self.labels`, `self.logarithmic_normalizers`, `self.logarithmic_smoothed_counts`, `self.number_of_clusters`, `self.sizes`
- Key calls: `np.full`, `np.zeros`, `np.zeros_like`, `int`, `self.number_of_levels.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:168 (HardIncrementalExpectationMaximization.restart)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:260 (NaiveBayesMixture.__post_init__)`

#### `NaiveBayesMixture.add`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L334-L343`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L334-L343) (10 LOC)

```python
def add(self, *, row: int, cluster: int) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `row`: `int` — The index of a row in no cluster.
- `cluster`: `int` — The cluster the row joins, a new one if it is the number of clusters.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.change_counts`, `self.open_cluster`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:180 (HardIncrementalExpectationMaximization.restart)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:178 (HardIncrementalExpectationMaximization.restart)`

#### `NaiveBayesMixture.open_cluster`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L345-L371`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L345-L371) (27 LOC)

```python
def open_cluster(self) -> None
```

**Explanation:** Allocates a new empty cluster slot in `NaiveBayesMixture`, geometrically doubling the backing arrays (`counts`, `logarithmic_smoothed_counts`, `sizes`, `logarithmic_normalizers`) whenever capacity is reached. Initializes the new slot's counts and size to zero, smoothed log-counts to `log(pseudocount)`, and log-normalizer to `sum(log(pseudocount * number_of_levels))`, then increments `number_of_clusters`.

**Contract (Docstring):** Adds a cluster without rows.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.counts`, `self.logarithmic_normalizers`, `self.logarithmic_smoothed_counts`, `self.number_of_clusters`, `self.sizes`
- Key calls: `np.log(self.pseudocount * self.number_of_levels).sum`, `np.log`, `len`, `np.vstack`, `np.zeros_like`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:341 (NaiveBayesMixture.add)`

#### `NaiveBayesMixture.remove`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L373-L395`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L373-L395) (23 LOC)

```python
def remove(self, *, row: int) -> None
```

**Explanation:** Takes a row out of its cluster; a cluster left empty is replaced by the last.

**Parameters:**
- `row`: `int` — The index of a row.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.number_of_clusters`
- Key calls: `self.change_counts`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:175 (HardIncrementalExpectationMaximization.restart)`

#### `NaiveBayesMixture.change_counts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L397-L411`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L397-L411) (15 LOC)

```python
def change_counts(self, *, row: int, cluster: int, change: float) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `row`: `int` — The index of a row.
- `cluster`: `int` — The cluster whose counts change.
- `change`: `float` — The count the row's levels and the cluster's size change by.

**Returns:** `None`

**Implementation Details:**
- Key calls: `np.log(self.sizes[cluster] + self.pseudocount * self.number_of_levels).sum`, `np.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:342 (NaiveBayesMixture.add)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:382 (NaiveBayesMixture.remove)`

#### `NaiveBayesMixture.logarithmic_joint_probabilities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L413-L426`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L413-L426) (14 LOC)

```python
def logarithmic_joint_probabilities(self, *, row: int) -> npt.NDArray[np.float64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `row`: `int` — The index of a row in no cluster.

**Returns:** `npt.NDArray[np.float64]` — The log-probability of every cluster and the row in it, up to a constant shared by every cluster.

**Implementation Details:**
- Key calls: `np.log`, `self.logarithmic_smoothed_counts[:clusters, self.flat_levels[row]].sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:176 (HardIncrementalExpectationMaximization.restart)`

#### `NaiveBayesMixture.logarithmic_probability_tables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L428-L447`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L428-L447) (20 LOC)

```python
def logarithmic_probability_tables(self, *, rows: npt.NDArray[np.int64], labels: npt.NDArray[np.int64]) -> LogarithmicProbabilityTables
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `npt.NDArray[np.int64]` — The indices of some rows.
- `labels`: `npt.NDArray[np.int64]` — The cluster of each of those rows, numbered from zero without gaps.

**Returns:** `LogarithmicProbabilityTables` — The tables of the mixture fitted to the rows.

**Implementation Details:**
- Key calls: `LogarithmicProbabilityTables`, `np.log`, `len`, `np.repeat`, `np.bincount(labels, minlength=number_of_clusters).astype`, `np.bincount`, `np.add.at`, `np.zeros`, `int`, `self.number_of_levels.sum` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:458 (NaiveBayesMixture.logarithmic_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:480 (NaiveBayesMixture.most_probable_clusters)`

#### `NaiveBayesMixture.logarithmic_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L449-L462`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L449-L462) (14 LOC)

```python
def logarithmic_likelihood(self, *, rows: npt.NDArray[np.int64], labels: npt.NDArray[np.int64]) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `npt.NDArray[np.int64]` — The indices of some rows.
- `labels`: `npt.NDArray[np.int64]` — The cluster of each of those rows, numbered from zero without gaps.

**Returns:** `float` — The log-likelihood of the rows in the mixture fitted to them.

**Implementation Details:**
- Key calls: `float`, `tables.clusters[labels].sum`, `tables.levels[labels[:, None], self.flat_levels[rows]].sum`, `self.logarithmic_probability_tables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:142 (HardIncrementalExpectationMaximization.cluster)`

#### `NaiveBayesMixture.most_probable_clusters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L464-L494`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L464-L494) (31 LOC)

```python
def most_probable_clusters(self, *, rows: npt.NDArray[np.int64], labels: npt.NDArray[np.int64], most_scores_at_once: int=2 ** 24) -> npt.NDArray[np.int64]
```

**Explanation:** Assigns every row of the full dataset to its highest-probability cluster under the Naive Bayes mixture fitted on `(rows, labels)` without exceeding `most_scores_at_once` floats per matrix multiply. Builds `logarithmic_probability_tables`, slices `self.flat_levels` into memory-bounded chunks, forms one-hot level indicators to evaluate `indicators @ tables.levels.T + tables.clusters`, takes `argmax`, and compacts cluster IDs to contiguous `0..K-1` via `np.unique(..., return_inverse=True)`.

**Parameters:**
- `rows`: `npt.NDArray[np.int64]` — The indices of some rows.
- `labels`: `npt.NDArray[np.int64]` — The cluster of each of those rows, numbered from zero without gaps.
- `most_scores_at_once`: `int` = `2 ** 24` — The most numbers a chunk of rows is scored with at once, which bounds the memory of the scoring.

**Returns:** `npt.NDArray[np.int64]` — The most probable cluster of every row in the mixture fitted to those rows, numbered from zero without gaps.

**Implementation Details:**
- Key calls: `np.unique`, `range`, `np.zeros`, `len`, `np.arange`, `(indicators @ tables.levels.T + tables.clusters).argmax`, `np.empty`, `max`, `self.logarithmic_probability_tables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:153 (HardIncrementalExpectationMaximization.cluster)`

### Class `RowsAndVariablesToLearn`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L501-L514`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L501-L514) | **Bases:** `SubcircuitToLearn` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 0 test

Rows and variables that a subcircuit still has to be learned for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rows` | `npt.NDArray[np.int64]` | *(required)* | The indices of the rows. |
| `columns` | `npt.NDArray[np.int64]` | *(required)* | The indices of the variables. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LearnSumProductNetwork`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L518-L733`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L518-L733) | **Bases:** `TopDownStructureLearning[RowsAndVariablesToLearn]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 13 test

Learns the structure and parameters of a tree-shaped circuit top down.

A single variable becomes a leaf, groups of variables the G-test finds independent
become the factors of a product, and otherwise the clusters of the rows become the
children of a sum weighted by their share of the rows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `SortedSet` | *(required)* | The variables, one per column of the data. |
| `significance_level` | `float` | `0.0015` | The p-value of the G-test below which two variables count as dependent. |
| `clustering` | `HardIncrementalExpectationMaximization` | `field(default_factory=HardIncrementalExpectationMaximization)` | The clustering of the rows below a sum. |
| `discrete_leaf_fitting` | `DiscreteLeafFitting` | `field(default_factory=lambda: DiscreteLeafFitting(pseudocount=0.1))` | The fitting of symbolic and integer leaves; the candidate values of an integer leaf are the values the training rows hold. |
| `mutual_information` | `BinnedMutualInformation` | `field(default_factory=BinnedMutualInformation)` | The discretization of the rows that the G-test and the clustering count in, and the mutual information the G-test is computed from. |
| `seed` | `int` | `0` | The seed of the orders the clustering visits the rows in. |
| `circuit` | `ProbabilisticCircuit` | `field(init=False, repr=False, compare=False)` | The circuit being learned. |
| `data` | `npt.NDArray[np.float64]` | `field(init=False, repr=False, compare=False)` | The training rows, encoded as the circuits read them. |
| `levels` | `npt.NDArray[np.int64]` | `field(init=False, repr=False, compare=False)` | The training rows, discretized. |
| `integer_candidates` | `dict[int, npt.NDArray[np.float64]]` | `field(init=False, repr=False, compare=False)` | The sorted values the training rows hold, per integer column. |
| `random_number_generator` | `np.random.Generator` | `field(init=False, repr=False, compare=False)` | The source of the orders the clustering visits the rows in. |

#### `LearnSumProductNetwork.build_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L594-L619`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L594-L619) (26 LOC)

```python
def build_circuit(self, *, data: npt.NDArray[np.float64]) -> LayeredProbabilisticCircuit
```

**Explanation:** Runs top-down LearnSPN structure discovery on encoded numeric array `data` and returns the resulting circuit converted to a `LayeredProbabilisticCircuit`. Initializes an empty rustworkx `ProbabilisticCircuit`, discretizes columns with `self.mutual_information.discretize_rows`, caches unique candidates for `Integer` variables, executes `self.learn_structure` from the root slice of all rows and columns, and converts via `CircuitRepresentations().convert`.

**Parameters:**
- `data`: `npt.NDArray[np.float64]` — The rows, encoded as the circuits read them.

**Returns:** `LayeredProbabilisticCircuit` — The learned circuit with numpy parameters.

**Implementation Details:**
- Mutates state: `self.circuit`, `self.data`, `self.integer_candidates`, `self.levels`, `self.random_number_generator`
- Key calls: `CircuitRepresentations().convert`, `CircuitRepresentations`, `self.learn_structure`, `RowsAndVariablesToLearn`, `np.arange`, `len`, `np.random.default_rng`, `np.unique`, `enumerate`, `isinstance` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 11)
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:900 (LearnSumProductNetworkByValidation.learn)`
- Test references: `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:80 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:210 (test_distilled_circuit_is_a_normalized_decomposable_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:226 (test_learned_sum_product_network_is_a_normalized_decomposable_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:239 (test_learned_sum_product_network_mixes_rows_of_a_mixture)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:255 (test_learned_sum_product_network_factorizes_independent_variables_without_sums)` (+6 more)

#### `LearnSumProductNetwork.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L621-L666`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L621-L666) (46 LOC)

```python
def expand(self, *, subcircuit_to_learn: RowsAndVariablesToLearn) -> list[RowsAndVariablesToLearn]
```

**Explanation:** Implements one recursive step of LearnSPN (`TopDownStructureLearning.expand`) on a `(rows, columns)` slice. Emits a univariate `leaf_unit` when `len(columns) == 1`; otherwise checks `independent_groups` to factor into a `ProductUnit` if multiple components exist; if variables remain coupled, clusters rows with `self.clustering.cluster` into a frequency-weighted `SumUnit` (or falls back to a fully factorized `ProductUnit` when clustering collapses to a single cluster).

**Inherited Contract (`krrood.probabilistic_models.learning.structure.top_down.TopDownStructureLearning.expand`):** Adds the unit learned for a part of the data to the circuit.

**Parameters:**
- `subcircuit_to_learn`: `RowsAndVariablesToLearn` — The part of the data.

**Returns:** `list[RowsAndVariablesToLearn]` — The parts of the data below the unit that still need a subcircuit.

**Implementation Details:**
- Key calls: `RowsAndVariablesToLearn`, `float`, `np.log`, `np.mean`, `range`, `int`, `labels.max`, `subcircuit_to_learn.attach`, `SumUnit`, `ProductUnit` (+5 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.structure.top_down.TopDownStructureLearning.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.top_down.TopDownStructureLearning.expand`

#### `LearnSumProductNetwork.independent_groups`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L668-L696`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L668-L696) (29 LOC)

```python
def independent_groups(self, *, levels: npt.NDArray[np.int64], rows: npt.NDArray[np.int64], columns: npt.NDArray[np.int64]) -> list[npt.NDArray[np.int64]]
```

**Explanation:** Partitions variable `columns` on `rows` into approximately independent variable subsets using pairwise G-tests of independence. Computes the pairwise G-statistic matrix `2 * N * MI` via `mutual_information.estimate_from_levels`, determines degrees of freedom `(levels_i - 1) * (levels_j - 1)`, flags pairs with `chi2.sf(G, df) < significance_level` as dependent, and returns connected components computed by `scipy.sparse.csgraph.connected_components`.

**Parameters:**
- `levels`: `npt.NDArray[np.int64]` — All rows, discretized.
- `rows`: `npt.NDArray[np.int64]` — The indices of the rows.
- `columns`: `npt.NDArray[np.int64]` — The indices of the variables.

**Returns:** `list[npt.NDArray[np.int64]]` — The connected components of the graph that joins every pair of variables the G-test of pairwise independence finds dependent.

**Implementation Details:**
- Key calls: `range`, `connected_components`, `csr_array`, `np.fill_diagonal`, `chi2.sf`, `np.maximum`, `np.outer`, `np.array`, `len`, `np.unique` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:632 (LearnSumProductNetwork.expand)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:208 (test_independent_groups_are_the_pairs_that_copy_each_other)`

#### `LearnSumProductNetwork.leaf_unit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:L698-L733`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py#L698-L733) (36 LOC)

```python
def leaf_unit(self, *, values: npt.NDArray[np.float64], column: int) -> Unit
```

**Explanation:** Creates a univariate leaf unit inside `self.circuit` for variable `column` over `values`: delegates `Symbolic` variables (after hash-to-index lookup via `SymbolicEncoding`) and `Integer` variables to `self.discrete_leaf_fitting`, fits a maximum-likelihood `GaussianDistribution` (with scale floored at `GaussianLayer.minimum_scale`) for `Continuous` variables, and raises `UnsupportedStructureVariableError` otherwise.

**Parameters:**
- `values`: `npt.NDArray[np.float64]` — The values of the variable.
- `column`: `int` — The index of the variable.

**Returns:** `Unit` — The leaf of the smoothed frequencies of a symbolic or integer variable's values, or the maximum likelihood Gaussian leaf of a continuous variable's values.

**Implementation Details:**
- Key calls: `UnsupportedStructureVariableError`, `isinstance`, `leaf`, `GaussianDistribution`, `float`, `values.mean`, `max`, `values.std`, `self.discrete_leaf_fitting.integer_leaf`, `self.discrete_leaf_fitting.symbolic_leaf` (+3 more)
- Raises: `UnsupportedStructureVariableError` (If the variable is neither symbolic, integer nor continuous.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:627 (LearnSumProductNetwork.expand)`
