[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.expectation_maximization.expectation_maximization`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py) (514 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 6 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Implements in-place expectation maximization for graph-based rustworkx `ProbabilisticCircuit` instances via `LearnableUnits`, `ExpectationStepResult`, `MaximizationRegularization`, `ExpectationMaximization`, `ExpectationMaximizationTraining`, and the `LearningMethod` adapter `ExpectationMaximizationLearning`. Propagates top-down log-responsibilities from the root to sum and leaf units and performs smoothed closed-form M-step updates.

> **Module docstring:** Expectation maximization that learns the parameters of units of an existing circuit, and
the learning method that fits a circuit on a dataframe with it.

## Contents

- **Classes:** [`LearnableUnits`](#class-learnableunits) (2 methods), [`ExpectationStepResult`](#class-expectationstepresult) (0 methods), [`MaximizationRegularization`](#class-maximizationregularization) (0 methods), [`ExpectationMaximization`](#class-expectationmaximization) (10 methods), [`ExpectationMaximizationTraining`](#class-expectationmaximizationtraining) (1 methods), [`ExpectationMaximizationLearning`](#class-expectationmaximizationlearning) (1 methods)

## Classes

### Class `LearnableUnits`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L56-L105`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L56-L105) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 9 prod, 10 test

The units whose parameters expectation maximization updates.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sum_units` | `frozenset[SumUnit]` | *(required)* | Sum units whose weights are updated. |
| `leaf_units` | `frozenset[LeafUnit]` | *(required)* | Leaf units whose distributions are updated. |

#### `LearnableUnits.from_units`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L72-L89`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L72-L89) (18 LOC)

```python
@classmethod
def from_units(cls, units: Collection[Unit]) -> LearnableUnits
```

**Explanation:** Partitions a collection of rustworkx circuit `units` into `sum_units` and `leaf_units` frozensets for EM parameter updates (omitting parameterless `ProductUnit`s). Validates every `LeafUnit` via `cls._can_fit(leaf_unit.distribution)` and raises `UnsupportedLeafDistributionError` if any leaf distribution cannot be updated from weighted rows; called cross-package in `experiments/circuit_learning/methods.py`.

**Contract (Docstring):** Select the sum and leaf units among some units; product units have no
parameters.

**Parameters:**
- `units`: `Collection[Unit]` — The units to learn.

**Returns:** `LearnableUnits` — The sum and leaf units among them.

**Implementation Details:**
- Key calls: `cls`, `frozenset`, `isinstance`, `cls._can_fit`, `UnsupportedLeafDistributionError`
- Raises: `UnsupportedLeafDistributionError` (If a leaf has a distribution that cannot be learned.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 8)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:566 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:511 (ExpectationMaximizationLearning.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:95 (ProgressiveExpectationMaximization.learnable_units)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:132 (_learn_all_units)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:157 (test_learn_updates_only_learnable_units)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:209 (test_learnable_units_reject_truncated_gaussian_leaf)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:315 (_iris_training)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:329 (test_an_epoch_of_training_is_one_iteration_of_learn)` (+3 more)

#### `LearnableUnits._can_fit`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L92-L105`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L92-L105) (14 LOC)

```python
@staticmethod
def _can_fit(distribution: ProbabilisticModel) -> bool
```

**Explanation:** Check whether the maximization step can fit a leaf distribution to weighted
rows.

A truncated Gaussian cannot be fitted: its location and scale describe the
Gaussian before truncation, not the mean and spread of its rows.

**Parameters:**
- `distribution`: `ProbabilisticModel` — The distribution of a leaf.

**Returns:** `bool` — Whether the distribution is a Gaussian or a discrete distribution.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:84 (LearnableUnits.from_units)`

### Class `ExpectationStepResult`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L109-L123`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L109-L123) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

The posterior statistics of one expectation step.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `average_log_likelihood` | `float` | *(required)* | Average log-likelihood of the rows under the whole circuit. |
| `log_responsibilities` | `SampleNodeValues` | *(required)* | Log-responsibility of every unit for every row, one column per unit index; `-inf` for units the rows do not reach. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MaximizationRegularization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L128-L147`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L128-L147) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 2 test

How the maximization step of expectation maximization keeps the learned weights and
variances away from zero.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `smoothing` | `float` | `1e-08` | Added to the expected count of every edge below a sum unit. |
| `minimum_mixture_proportion` | `float` | `1e-12` | Lower bound for a learned sum unit weight before taking its logarithm. |
| `minimum_gaussian_variance` | `float` | `1e-06` | Lower bound for the variance of a learned Gaussian leaf. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExpectationMaximization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L152-L421`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L152-L421) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 10 test

Expectation maximization for the parameters of some units of an existing circuit.

The expectation step evaluates the whole circuit; the maximization step updates the
weights of the learned sum units and the distributions of the learned leaves, while
every other unit keeps its parameters.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `regularization` | `MaximizationRegularization` | `field(default_factory=MaximizationRegularization)` | How the maximization step keeps the learned weights and variances away from zero. |

#### `ExpectationMaximization.learn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L168-L193`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L168-L193) (26 LOC)

```python
def learn(self, circuit: ProbabilisticCircuit, data: SampleArray, learnable_units: LearnableUnits, iterations: int=1) -> list[float]
```

**Explanation:** Executes `iterations` rounds of in-place expectation maximization over `learnable_units` of a rustworkx `ProbabilisticCircuit` using row array `data`. Returns immediately with `[]` on empty data; otherwise alternates `_expectation_step` (recording pre-update `average_log_likelihood`) and `_maximization_step`, returning the list of epoch average log-likelihoods.

**Contract (Docstring):** Alternate expectation and maximization steps on a circuit, in place.

**Parameters:**
- `circuit`: `ProbabilisticCircuit` — The circuit whose parameters are learned.
- `data`: `SampleArray` — One row per sample, columns ordered like the circuit's variables.
- `learnable_units`: `LearnableUnits` — The units of the circuit to update.
- `iterations`: `int` = `1` — Number of expectation maximization iterations.

**Returns:** `list[float]` — The average log-likelihood of the rows under the circuit before every iteration; empty if there are no rows.

**Implementation Details:**
- Key calls: `range`, `self._expectation_step`, `history.append`, `self._maximization_step`, `len`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:452 (ExpectationMaximizationTraining.step_on_batch)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:508 (ExpectationMaximizationLearning.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:79 (ProgressiveExpectationMaximization.learn)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:131 (_learn_all_units)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:156 (test_learn_updates_only_learnable_units)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:326 (test_an_epoch_of_training_is_one_iteration_of_learn)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:129 (RandomSumProductNetworkCase.host_after)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:296 (test_the_loss_of_an_epoch_is_the_negative_average_log_likelihood_before_it)` (+1 more)

#### `ExpectationMaximization._expectation_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L195-L215`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L195-L215) (21 LOC)

```python
def _expectation_step(self, circuit: ProbabilisticCircuit, data: SampleArray) -> ExpectationStepResult
```

**Explanation:** Evaluate the whole circuit and pass the responsibilities from the root down to
every reached unit.

**Parameters:**
- `circuit`: `ProbabilisticCircuit` — The circuit to evaluate.
- `data`: `SampleArray` — One row per sample, columns ordered like the circuit's variables.

**Returns:** `ExpectationStepResult` — The average log-likelihood and the responsibilities of every unit.

**Implementation Details:**
- Key calls: `ExpectationStepResult`, `itertools.chain.from_iterable`, `self._add_responsibility_to_children`, `np.full`, `len`, `max`, `circuit.graph.node_indices`, `float`, `np.mean`, `circuit.log_likelihood`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:190 (ExpectationMaximization.learn)`

#### `ExpectationMaximization._add_responsibility_to_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L217-L247`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L217-L247) (31 LOC)

```python
def _add_responsibility_to_children(self, unit: Unit, log_responsibilities: SampleNodeValues) -> None
```

**Explanation:** Propagates log-responsibilities top-down from `unit` to its children inside the E-step, mutating `log_responsibilities` in place. Skips leaves and units whose responsibilities are all `-inf`; for `SumUnit`s it computes per-edge log-responsibilities via `_edge_log_responsibility` and log-sum-exp accumulates them into each child, while for `ProductUnit`s it forwards the parent's full log-responsibility to every factor child.

**Contract (Docstring):** Add the share of a unit's responsibility for every row to each of its children.

A sum unit divides its responsibility among its children by how well each
explains the row; a product unit gives every child its whole responsibility.

**Parameters:**
- `unit`: `Unit` — The unit whose responsibility is complete.
- `log_responsibilities`: `SampleNodeValues` — Log-responsibility of every unit for every row; updated in place.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._accumulate`, `isinstance`, `self._edge_log_responsibility`, `np.all`, `np.isneginf`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:213 (ExpectationMaximization._expectation_step)`

#### `ExpectationMaximization._edge_log_responsibility`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L250-L275`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L250-L275) (26 LOC)

```python
@staticmethod
def _edge_log_responsibility(log_responsibilities: SampleNodeValues, sum_unit: SumUnit, log_weight: float, child: Unit) -> SampleValues
```

**Explanation:** Computes the vector of posterior log-responsibilities flowing across edge `(sum_unit -> child)` with `log_weight` for every training row. Evaluates `log_resp[sum_unit] + log_weight + child.result_of_current_query - sum_unit.result_of_current_query` using cached forward log-likelihoods and replaces `NaN` entries (from `-inf - (-inf)` on zero-likelihood rows) with `-np.inf`.

**Contract (Docstring):** Compute how much of a sum unit's responsibility for every row passes through one
of its edges.

Reads the likelihoods the last evaluation of the circuit left on the units.

**Parameters:**
- `log_responsibilities`: `SampleNodeValues` — Log-responsibility of every unit for every row.
- `sum_unit`: `SumUnit` — The parent of the edge.
- `log_weight`: `float` — Log-weight of the edge.
- `child`: `Unit` — The child of the edge.

**Returns:** `SampleValues` — Log-responsibility of the child through the edge for every row; `-inf` for rows that are impossible under the sum unit.

**Implementation Details:**
- Key calls: `np.where`, `np.isnan`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:239 (ExpectationMaximization._add_responsibility_to_children)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:316 (ExpectationMaximization._maximization_step)`

#### `ExpectationMaximization._accumulate`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L278-L293`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L278-L293) (16 LOC)

```python
@staticmethod
def _accumulate(log_responsibilities: SampleNodeValues, unit: Unit, log_responsibility: SampleValues) -> None
```

**Explanation:** Add a per-row log-responsibility to those already collected for a unit.

**Parameters:**
- `log_responsibilities`: `SampleNodeValues` — Log-responsibility of every unit for every row; updated in place.
- `unit`: `Unit` — The unit that receives the responsibility.
- `log_responsibility`: `SampleValues` — Log-responsibility to add for every row.

**Returns:** `None`

**Implementation Details:**
- Key calls: `np.logaddexp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:236 (ExpectationMaximization._add_responsibility_to_children)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:245 (ExpectationMaximization._add_responsibility_to_children)`

#### `ExpectationMaximization._maximization_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L295-L343`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L295-L343) (49 LOC)

```python
def _maximization_step(self, circuit: ProbabilisticCircuit, learnable_units: LearnableUnits, expectation: ExpectationStepResult, data: SampleArray) -> None
```

**Explanation:** Applies closed-form regularized M-step updates to all `learnable_units` in `circuit` given E-step `expectation`. For every `SumUnit`, it aggregates expected edge counts via `exp(logsumexp(_edge_log_responsibility(...))) + regularization.smoothing`, skips zero-mass sums, rewrites edge log-weights via `_normalized_log_weights`, and normalizes the unit; for every `LeafUnit` with positive total responsibility weight, it delegates to `_update_leaf_distribution`.

**Contract (Docstring):** Update the weights and leaf distributions of the learnable units.

**Parameters:**
- `circuit`: `ProbabilisticCircuit` — The circuit the learnable units belong to.
- `learnable_units`: `LearnableUnits` — The units to update.
- `expectation`: `ExpectationStepResult` — The result of the preceding expectation step.
- `data`: `SampleArray` — The rows the expectation step evaluated.

**Returns:** `None`

**Implementation Details:**
- Key calls: `np.exp`, `float`, `np.sum`, `self._update_leaf_distribution`, `np.array`, `logsumexp`, `self._edge_log_responsibility`, `zip`, `self._normalized_log_weights`, `circuit.add_edge` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:192 (ExpectationMaximization.learn)`

#### `ExpectationMaximization._normalized_log_weights`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L345-L356`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L345-L356) (12 LOC)

```python
def _normalized_log_weights(self, counts: np.ndarray) -> np.ndarray
```

**Explanation:** Turn the expected counts of a sum unit's children into log-weights.

**Parameters:**
- `counts`: `np.ndarray` — Smoothed expected count of every child.

**Returns:** `np.ndarray` — The log of every count's share, floored at `MaximizationRegularization.minimum_mixture_proportion`.

**Implementation Details:**
- Key calls: `np.log`, `np.maximum`, `np.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:331 (ExpectationMaximization._maximization_step)`

#### `ExpectationMaximization._update_leaf_distribution`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L358-L379`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L358-L379) (22 LOC)

```python
def _update_leaf_distribution(self, leaf_unit: LeafUnit, data: SampleArray, weights: SampleValues, variable_to_index_map: dict[Variable, int]) -> None
```

**Explanation:** Fit the distribution of a leaf to the weighted rows, in place.

**Parameters:**
- `leaf_unit`: `LeafUnit` — The leaf whose distribution is updated.
- `data`: `SampleArray` — One row per sample, columns ordered like the circuit's variables.
- `weights`: `SampleValues` — Non-negative responsibility of every row, with a positive total.
- `variable_to_index_map`: `dict[Variable, int]` — Column of every variable in `data`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._fit_discrete`, `isinstance`, `self._fit_gaussian`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:341 (ExpectationMaximization._maximization_step)`

#### `ExpectationMaximization._fit_gaussian`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L381-L401`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L381-L401) (21 LOC)

```python
def _fit_gaussian(self, distribution: GaussianDistribution, values: SampleColumn, weights: SampleValues) -> None
```

**Explanation:** Set a Gaussian to the weighted mean and standard deviation of the values, its
variance floored at `MaximizationRegularization.minimum_gaussian_variance`.

**Parameters:**
- `distribution`: `GaussianDistribution` — The Gaussian to update in place.
- `values`: `SampleColumn` — The value of its variable in every row.
- `weights`: `SampleValues` — Non-negative weight of every row, with a positive total.

**Returns:** `None`

**Implementation Details:**
- Key calls: `float`, `np.sqrt`, `max`, `np.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:377 (ExpectationMaximization._update_leaf_distribution)`

#### `ExpectationMaximization._fit_discrete`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L404-L421`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L404-L421) (18 LOC)

```python
@staticmethod
def _fit_discrete(distribution: DiscreteDistribution, values: SampleColumn, weights: SampleValues) -> None
```

**Explanation:** Set every probability of a discrete distribution to the weighted share of the
rows with that value.

**Parameters:**
- `distribution`: `DiscreteDistribution` — The distribution to update in place.
- `values`: `SampleColumn` — The value of its variable in every row.
- `weights`: `SampleValues` — Non-negative weight of every row, with a positive total.

**Returns:** `None`

**Implementation Details:**
- Key calls: `distribution.normalize`, `list`, `probabilities.keys`, `float`, `np.sum`, `np.array`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:379 (ExpectationMaximization._update_leaf_distribution)`

### Class `ExpectationMaximizationTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L426-L455`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L426-L455) | **Bases:** `MiniBatchTraining` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Expectation maximization of the parameters of a circuit, in place, one iteration on
every batch; the loss of a batch is its negative average log-likelihood before the
iteration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit` | `ProbabilisticCircuit` | *(required)* | The circuit whose parameters are learned. |
| `learnable_units` | `LearnableUnits` | *(required)* | The units of the circuit to update. |
| `expectation_maximization` | `ExpectationMaximization` | `field(default_factory=ExpectationMaximization)` | The expectation maximization the parameters are learned with. |

#### `ExpectationMaximizationTraining.step_on_batch`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L450-L455`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L450-L455) (6 LOC)

```python
def step_on_batch(self, *, batch: tuple[SampleArray, ...]) -> float
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch`):** Update the parameters by one step on a batch.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `batch`: `tuple[SampleArray, ...]` — The same rows of every training array.

**Returns:** `float` — The loss of the batch before the step, a float or a scalar array of the backend that may still be computed on its device.

**Implementation Details:**
- Key calls: `self.expectation_maximization.learn`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:512 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:617 (test_a_torch_step_reports_its_loss_as_a_tensor)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:669 (torch_parameters_after_training)`

### Class `ExpectationMaximizationLearning`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L460-L514`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L460-L514) | **Bases:** `LearningMethod` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 6 test

Fits a copy of a starting circuit on a dataframe by learning all of its parameters
with expectation maximization; the structure stays that of the starting circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `starting_circuit` | `ProbabilisticCircuit` | *(required)* | The circuit whose structure and initial parameters every fit starts from; it stays unchanged. |
| `iterations` | `int` | *(required)* | Number of expectation maximization iterations of every fit. |
| `expectation_maximization` | `ExpectationMaximization` | `field(default_factory=ExpectationMaximization)` | The expectation maximization the parameters are learned with. |

#### `ExpectationMaximizationLearning.fit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:L484-L514`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py#L484-L514) (31 LOC)

```python
def fit(self, data: pd.DataFrame, variables: Iterable[AnnotatedVariable] | None=None) -> ProbabilisticCircuit
```

**Explanation:** Implements `LearningMethod.fit` by deep-copying `self.starting_circuit`, optionally verifying that `variables` exactly match `set(circuit.variables)` (raising `StartingCircuitVariablesMismatchError` otherwise), running `self.expectation_maximization.learn` for `self.iterations` over all learnable units with columns ordered to `circuit.variables`, and returning the fitted circuit. Invoked cross-package in `expectation_maximization_speed.py`.

**Contract (Docstring):** Like `LearningMethod.fit`, but given variables must be those of the
starting circuit.

**Parameters:**
- `data`: `pd.DataFrame` — The training rows, one column per variable.
- `variables`: `Iterable[AnnotatedVariable] | None` = `None` — The variables inferred over the rows, one per column, carrying the annotation (mean, standard deviation, split thresholds) the fit is guided by. `None` infers them from the data.

**Returns:** `ProbabilisticCircuit` — The fitted circuit.

**Implementation Details:**
- Key calls: `self.expectation_maximization.learn`, `data[[variable.name for variable in circuit.variables]].to_numpy`, `LearnableUnits.from_units`, `circuit.nodes`, `set`, `StartingCircuitVariablesMismatchError`, `frozenset`, `copy.deepcopy`
- Raises: `StartingCircuitVariablesMismatchError` (If the variables differ from those of the starting circuit.); `UnsupportedLeafDistributionError` (If the starting circuit has a leaf that cannot be learned.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 6)
- Overrides: `krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:208 (ExpectationMaximizationSpeedComparison.measure)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:220 (test_fit_returns_starting_circuit_with_learned_parameters)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:236 (test_fit_leaves_starting_circuit_unchanged)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:251 (test_fit_reads_columns_by_variable_name)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:267 (test_fit_rejects_variables_other_than_those_of_starting_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:283 (test_fit_matches_diagonal_gaussian_mixture_of_scikit_learn)` (+1 more)
