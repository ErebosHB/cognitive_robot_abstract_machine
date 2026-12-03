[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_model`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py) (853 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 39 total functions/methods (37 active, 1 test-only, 1 unreferenced)

## Overview

Defines the foundational `ProbabilisticModel` abstract base class specifying the unified inference contract across all univariate distributions, multivariate distributions, and probabilistic circuits: `support`, `likelihood`/`log_likelihood`, `cumulative_distribution_function`, `probability`/`probability_of_simple_event`, `mode`/`log_mode`, `marginal`, `truncated`/`log_truncated`, `conditional`/`log_conditional`, `sample`, `moment`/`expectation`/`variance`, affine transforms (`apply_translation`, `apply_scaling`), and 1D/2D/3D Plotly visualization.

> **Module docstring:** The interface of probabilistic models and the queries every model answers.

## Contents

- **Classes:** [`ProbabilisticModel`](#class-probabilisticmodel) (39 methods)

## Classes

### Class `ProbabilisticModel`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L68-L853`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L68-L853) | **Bases:** `ABC` | **Class references:** 50 prod, 8 test

Abstract base class for probabilistic models.

The definition of events follows the definition of events in the random_events
package. The definition of functions is motivated by the background knowledge
provided in the probabilistic circuits.

This class can be used as an interface to any kind of probabilistic model, tractable
or not.

> **Note:**
    `variables` is a type-annotated contract, which leaves each subclass free to
    store it as a plain field or compute it as a property. A subclass that provides
    neither raises `AttributeError` on first access.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `tuple[Variable, ...]` | *(required)* | The variables of the model. |

#### `ProbabilisticModel.representation`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L91-L95`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L91-L95) (5 LOC)

```python
@property
def representation(self) -> str
```

**Explanation:** The symbol used to represent this distribution.

**Returns:** `str` — Returns `self.__class__.__name__`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.SymbolicDistribution.representation`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.representation`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.representation`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.representation`, `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.representation`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:393 (ProbabilisticModel.plotly_layout_1d)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:402 (ProbabilisticModel.plotly_layout_2d)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:412 (ProbabilisticModel.plotly_layout_3d)`

#### `ProbabilisticModel.get_variable_by_name`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L97-L99`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L97-L99) (3 LOC)

```python
def get_variable_by_name(self, name: str) -> Variable
```

**Explanation:** Looks up and returns the unique `Variable` in `self.variables` whose `.name` equals `name` using single-element list unpacking (`[variable] = ...`), raising `ValueError` if zero or multiple variables match. Currently unreferenced in production code.

**Parameters:**
- `name`: `str`

**Returns:** `Variable`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticModel.support`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L103-L106`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L103-L106) (4 LOC)

```python
@property
@abstractmethod
def support(self) -> Event
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Event` — The support of the model.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 7)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.support`, `krrood.probabilistic_models.distributions.multinomial.MultinomialDistribution.support`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.support`, `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian.TruncatedMultivariateGaussianDistribution.support`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.support`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.support`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:217 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:385 (LeafUnit.support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:486 (ProbabilisticModel.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:611 (ProbabilisticModel.univariate_complement_of_support_trace)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:668 (ProbabilisticModel.plot_2d_surface)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:245 (TestBuildingADistribution.test_the_support_is_every_value_the_variables_can_take)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:288 (TestProbabilityOfABox.test_the_whole_support_is_certain)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:908 (TestTruncation.test_the_truncated_distribution_is_certain_of_its_own_event)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1029 (TestTruncation.test_every_sample_falls_inside_the_event)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1068 (TestTruncation.test_a_box_the_distribution_almost_never_lands_in_is_still_sampled)` (+2 more)

#### `ProbabilisticModel.likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L108-L126`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L108-L126) (19 LOC)

```python
def likelihood(self, events: npt.NDArray) -> npt.NDArray
```

**Explanation:** Calculate the likelihood of an array of events.

The likelihood is a full evidence query, i.e., an assignment to all variables in the model.
The order of elements in the event has to correspond to the order of variables in the model.

The event belongs to the class of full evidence queries.

..
Note:: You can read more about this query class in Definition 1 in :cite:p:`choi2020probabilistic`
    or watch the `video tutorial <https://youtu.be/2RAG5-L9R70?si=TAfIX2LmOWM-Fd2B&t=785>`_.
    :cite:p:`youtube2020probabilistic`

The shape of the array has to be (n, len(self.variables)).

**Parameters:**
- `events`: `npt.NDArray` — The array of full evidence events.

**Returns:** `npt.NDArray` — The likelihood of the events as an array with shape (n,).

**Implementation Details:**
- Key calls: `np.exp`, `self.log_likelihood`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 1, tests: 54)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:262 (MultinomialDistribution.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:244 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/monte_carlo_estimator.py:49 (MonteCarloEstimator.total_variation_distance)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/monte_carlo_estimator.py:50 (MonteCarloEstimator.total_variation_distance)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2334 (ShallowProbabilisticCircuit.event_of_higher_density)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:525 (ProbabilisticModel.plot_1d_numeric)` (+4 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:99 (test_samples_lie_in_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:126 (test_integer_likelihood)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:192 (test_integer_likelihood_of_minus_one)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:309 (test_dirac_delta_likelihood)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:382 (test_dirac_delta_samples_are_its_location)` (+49 more)

#### `ProbabilisticModel.log_likelihood`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L129-L137`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L129-L137) (9 LOC)

```python
@abstractmethod
def log_likelihood(self, *, events: npt.NDArray) -> npt.NDArray
```

**Explanation:** Abstract full-evidence query contract computing the log probability density or log probability mass for every row of `events` (shape `(#events, #variables)` aligned with `self.variables`). Implemented across all concrete distributions and circuits and invoked cross-package in `experiments/confidence_aware_eql/confidence_model.py` (`PerClassConfidenceModel.log_likelihood_of`) as well as internally by `likelihood`, EM, and MLflow prediction.

**Contract (Docstring):** Calculate the log-likelihood of an event.

Check the documentation of `likelihood` for more information.

**Parameters:**
- `events`: `npt.NDArray` — The full evidence event with shape (#events, #variables)

**Returns:** `npt.NDArray` — The log-likelihood of the event with shape (#events).

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 9, dynamic: 2, tests: 17)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.log_likelihood`, `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.log_likelihood`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.log_likelihood`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.log_likelihood`, `krrood.probabilistic_models.distributions.multinomial.MultinomialDistribution.log_likelihood`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.log_likelihood`, `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian.TruncatedMultivariateGaussianDistribution.log_likelihood`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.log_likelihood` (+1 more)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_model.py:173 (PerClassConfidenceModel.log_likelihood_of)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:218 (ProbabilisticBackend.sample_bindings)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:250 (ProbabilisticBackend.compute_log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:172 (ContinuousDistribution.log_conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:198 (ContinuousDistribution.log_conditional_from_simple_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py:45 (ProbabilisticModelWrapper.predict)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:447 (ExchangeablePartGrounder._node_local_latent_log_likelihoods)` (+3 more)
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:189 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_copying.py:196 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:275 (TestLikelihood.test_every_point_is_scored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:278 (TestLikelihood.test_the_mean_is_the_most_likely_point)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:279 (TestLikelihood.test_the_mean_is_the_most_likely_point)` (+12 more)

#### `ProbabilisticModel.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L139-L151`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L139-L151) (13 LOC)

```python
def cumulative_distribution_function(self, events: npt.NDArray) -> npt.NDArray
```

**Explanation:** Calculate the cumulative distribution function of an event-array.

The event belongs to the class of full evidence queries.

> **Note:** The cdf only exists if all variables are continuous or integers.

**Parameters:**
- `events`: `npt.NDArray` — The array of full evidence events. The shape of the array has to be (n, len(self.variables)).

**Returns:** `npt.NDArray` — The cumulative distribution function of the event as an array of shape (n,).

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian.TruncatedMultivariateGaussianDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.cumulative_distribution_function` (+1 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:256 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:376 (LeafUnit.cumulative_distribution)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:511 (ProbabilisticModel.plot_1d_numeric)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:888 (TestTruncation.test_the_cumulative_distribution_of_variables_that_do_not_co_vary_is_the_product_of_truncated_normals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:897 (TestTruncation.test_the_cumulative_distribution_is_zero_below_and_one_above_the_box)`

#### `ProbabilisticModel.probability`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L153-L166`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L153-L166) (14 LOC)

```python
def probability(self, event: Event) -> float
```

**Explanation:** Calculate the probability of an event.

The event is richly described by the random_events package.

**Parameters:**
- `event`: `Event` — The event.

**Returns:** `float` — The probability of the event.

**Implementation Details:**
- Key calls: `sum`, `self.probability_of_simple_event`, `event.fill_missing_variables`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 10, tests: 107)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:647 (ProbabilisticBackend._probability_within)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:149 (Probability._resolve_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:153 (Probability._resolve_)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:82 (ModelController.calculate_probability)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:84 (ModelController.calculate_probability)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:93 (ModelController.calculate_probability)` (+3 more)
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:149 (_predict_mutagenic)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:124 (test_circuit_of_a_network_multiplies_along_the_edges)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:181 (test_circuit_of_a_network_with_a_conditional_circuit)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:187 (test_circuit_of_a_network_with_a_conditional_circuit)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:72 (interval_probability)` (+102 more)

#### `ProbabilisticModel.probability_of_simple_event`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L169-L181`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L169-L181) (13 LOC)

```python
@abstractmethod
def probability_of_simple_event(self, event: SimpleEvent) -> float
```

**Explanation:** Calculate the probability of a simple event.

The event belongs to the class of marginal queries.

> **Note:** You can read more about queries of this class in Definition 11 in :cite:p:`choi2020probabilistic`
    or watch the `video tutorial <https://youtu.be/2RAG5-L9R70?si=8aEGIqmoDTiUR2u6&t=1089>`_.
    :cite:p:`youtube2020probabilistic`

**Parameters:**
- `event`: `SimpleEvent` — The event.

**Returns:** `float` — The probability of the event.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 9)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.probability_of_simple_event`, `krrood.probabilistic_models.distributions.distributions.SymbolicDistribution.probability_of_simple_event`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.probability_of_simple_event`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.probability_of_simple_event`, `krrood.probabilistic_models.distributions.multinomial.MultinomialDistribution.probability_of_simple_event`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.probability_of_simple_event`, `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian.TruncatedMultivariateGaussianDistribution.probability_of_simple_event`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.probability_of_simple_event` (+1 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:166 (ProbabilisticModelPlotWidget.plot_1d_symbolic)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:380 (LeafUnit.probability_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:164 (ProbabilisticModel.probability)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:451 (ProbabilisticModel.plot_1d_symbolic)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:298 (TestProbabilityOfABox.test_a_box_over_independent_variables_is_the_product_of_the_marginals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:296 (TestProbabilityOfABox.test_a_box_over_independent_variables_is_the_product_of_the_marginals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:299 (TestProbabilityOfABox.test_a_box_over_independent_variables_is_the_product_of_the_marginals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:317 (TestProbabilityOfABox.test_a_quadrant_of_correlated_variables_follows_the_orthant_formula)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:334 (TestProbabilityOfABox.test_correlation_changes_the_probability_of_a_quadrant)` (+4 more)

#### `ProbabilisticModel.mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L183-L196`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L183-L196) (14 LOC)

```python
def mode(self) -> Mode
```

**Explanation:** Calculate the mode of the model.

The mode is the **set** of most likely events.
        The calculation belongs to the map query class.

> **Note:** You can read more about queries of this class in Definition 26 in :cite:p:`choi2020probabilistic`
            or watch the `video tutorial <https://youtu.be/2RAG5-L9R70?si=FjREKNtAV0owm27A&t=1962>`_.
            :cite:p:`youtube2020probabilistic`

**Returns:** `Mode` — The mode and its likelihood.

**Implementation Details:**
- Key calls: `self.log_mode().exponentiated`, `self.log_mode`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 3, tests: 13)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:124 (ModelController.calculate_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:269 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:538 (ProbabilisticModel.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:846 (ProbabilisticModel.multivariate_mode_traces)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:136 (test_integer_mode)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:241 (test_symbolic_mode)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:244 (test_truncated_conditioning_on_the_mode)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:151 (test_mode_is_the_most_likely_assignment)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:173 (test_mode_holds_every_most_likely_assignment)` (+8 more)

#### `ProbabilisticModel.log_mode`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L199-L206`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L199-L206) (8 LOC)

```python
@abstractmethod
def log_mode(self) -> LogMode
```

**Explanation:** Calculate the mode of the model.

Check the documentation of `mode` for more information.

**Returns:** `LogMode` — The mode and its log-likelihood.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 3)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.log_mode`, `krrood.probabilistic_models.distributions.multinomial.MultinomialDistribution.log_mode`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.log_mode`, `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian.TruncatedMultivariateGaussianDistribution.log_mode`, `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.log_mode`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.log_mode`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.log_mode`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:462 (LeafUnit.log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:196 (ProbabilisticModel.mode)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:942 (TestTruncation.test_the_mode_is_on_the_boundary_once_the_mean_is_cut_away)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:971 (TestTruncation.test_no_point_of_the_box_is_more_likely_than_the_mode)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:988 (TestTruncation.test_the_mode_of_an_open_box_is_a_point_the_box_still_allows)`

#### `ProbabilisticModel.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L208-L215`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L208-L215) (8 LOC)

```python
def marginal(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation:** Calculate the marginal distribution of a set of variables.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to calculate the marginal distribution on.

**Returns:** `Self | None` — The marginal distribution over the variables.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 2, tests: 8)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.marginal`, `krrood.probabilistic_models.distributions.multinomial.MultinomialDistribution.marginal`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.marginal`, `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian.TruncatedMultivariateGaussianDistribution.marginal`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.marginal`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.marginal`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:214 (Distribution._resolve_)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:70 (ModelController.calculate_priors)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:322 (PosteriorWidget.update_plot)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:369 (ExchangeablePartGrounder.exact_partition_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:453 (LeafUnit.marginal)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:403 (TestConditioningOnAValue.test_the_conditional_density_is_the_joint_divided_by_the_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:420 (TestConditioningOnAValue.test_the_probability_returned_is_the_marginal_density_of_the_value)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:602 (TestMarginal.test_a_marginal_keeps_the_mean_and_covariance_of_what_it_kept)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:608 (TestMarginal.test_a_marginal_over_none_of_its_variables_is_nothing)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:613 (TestMarginal.test_a_marginal_is_laid_out_in_the_distribution_s_own_order)` (+3 more)

#### `ProbabilisticModel.truncated`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L217-L239`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L217-L239) (23 LOC)

```python
def truncated(self, event: Event, singleton_allowed: bool=False) -> Truncation[ProbabilisticModel]
```

**Explanation:** Computes the conditional posterior distribution `P(* | event)` restricted to a composite `Event` together with the event's probability, returning a `Truncation[ProbabilisticModel]` (or `Truncation.impossible()` when probability is 0). Automatically completes omitted dimensions via `event.fill_missing_variables(set(self.variables))`, delegates to `self.log_truncated(event, singleton_allowed)`, and exponentiates the result; this is the single most heavily cross-package called API in the subpackage (used across `gaussian_mixture_speed.py`, `layered_circuit_speed.py`, and GUI posterior/mode queries).

**Contract (Docstring):** Calculate the truncated distribution P(*| event) and the probability of the
event.

If the event is impossible, the truncated distribution is None and the
probability is 0.

**Parameters:**
- `event`: `Event` — The event to condition on.
- `singleton_allowed`: `bool` = `False` — If True, allow singletons in the event. Singletons are handeled differently. This allows for events where entire dimensions contain only unions over singleton intervals to produce non-zero probabilities. Be aware that the returned log-probability might not be the actual probability as densities may have influenced it. It is the responsibility of the caller to check if the event is compatible with the model. It can be checked by using the `event_compatible_for_truncation_with_singletons` function in the utils module.

**Returns:** `Truncation[ProbabilisticModel]` — The truncated distribution and the probability of the event.

**Implementation Details:**
- Key calls: `self.log_truncated(event, singleton_allowed).exponentiated`, `self.log_truncated`, `event.fill_missing_variables`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 4, dynamic: 8, tests: 154)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:339 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:341 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:365 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:368 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:494 (measure_truncation_scaling)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:492 (measure_truncation_scaling)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:462 (UnderspecifiedParameters.apply_krrood_variable_truncation)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:641 (ProbabilisticBackend._probability_within)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:108 (ModelController.calculate_posterior)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:127 (ModelController.calculate_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:429 (test_conditioning_on_a_confounded_cause_is_spurious)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:442 (test_intervention_without_adjustment_matches_conditioning)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:472 (test_adjustment_recovers_the_causal_probability_of_each_cause_value)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:491 (test_adjusted_region_mass_is_the_marginal_cause_probability)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:565 (truncated_to)` (+149 more)

#### `ProbabilisticModel.log_truncated`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L242-L254`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L242-L254) (13 LOC)

```python
@abstractmethod
def log_truncated(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[ProbabilisticModel]
```

**Explanation:** Calculate the truncated distribution P(*| event) and the probability of the
event.

Check the documentation of `truncated` for more information.

**Parameters:**
- `event`: `Event` — The event to condition on.
- `singleton_allowed`: `bool` = `False` — If True, allow singletons in the event.

**Returns:** `LogTruncation[ProbabilisticModel]` — The truncated distribution and the log-probability of the event.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_truncated`, `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.log_truncated`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.log_truncated`, `krrood.probabilistic_models.distributions.multinomial.MultinomialDistribution.log_truncated`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.log_truncated`, `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian.TruncatedMultivariateGaussianDistribution.log_truncated`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.log_truncated`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.log_truncated`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:395 (LeafUnit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2561 (MultivariateLeaf.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2566 (MultivariateLeaf.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:239 (ProbabilisticModel.truncated)`

#### `ProbabilisticModel.conditional`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L256-L264`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L256-L264) (9 LOC)

```python
def conditional(self, point: PartialPointType) -> Conditioning[Self]
```

**Explanation:** Calculate the conditioned distribution P(*| point) and the probability of the
event.

**Parameters:**
- `point`: `PartialPointType` — A partial point to calculate the conditioned distribution on.

**Returns:** `Conditioning[Self]` — The conditioned distribution and the likelihood of the point.

**Implementation Details:**
- Key calls: `self.log_conditional(point).exponentiated`, `self.log_conditional`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 26)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:428 (UnderspecifiedParameters.resolve_conditioned_and_truncated_model)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:399 (TestConditioningOnAValue.test_the_conditional_density_is_the_joint_divided_by_the_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:411 (TestConditioningOnAValue.test_conditioning_leaves_only_the_free_variables)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:418 (TestConditioningOnAValue.test_the_probability_returned_is_the_marginal_density_of_the_value)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:426 (TestConditioningOnAValue.test_conditioning_an_uncorrelated_variable_leaves_it_alone)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:437 (TestConditioningOnAValue.test_conditioning_always_narrows_a_correlated_variable)` (+21 more)

#### `ProbabilisticModel.log_conditional`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L267-L274`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L267-L274) (8 LOC)

```python
@abstractmethod
def log_conditional(self, point: PartialPointType) -> LogConditioning[Self]
```

**Explanation:** Calculate the conditioned distribution P(*| point) and the probability of the
event. Check the documentation of `conditional` for more information.

**Parameters:**
- `point`: `PartialPointType` — A partial point to calculate the conditioned distribution on.

**Returns:** `LogConditioning[Self]` — The conditioned distribution and the log-likelihood of the point.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 5)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional`, `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.log_conditional`, `krrood.probabilistic_models.distributions.multinomial.MultinomialDistribution.log_conditional`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.log_conditional`, `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian.TruncatedMultivariateGaussianDistribution.log_conditional`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.log_conditional`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.log_conditional`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:476 (LeafUnit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2498 (MultivariateLeaf.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:264 (ProbabilisticModel.conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1018 (TestTruncation.test_the_burn_in_period_length_carries_over_to_a_conditional)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1154 (TestConditioningATruncatedDistribution.test_the_density_returned_is_what_splits_the_joint_into_the_two_halves)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1165 (TestConditioningATruncatedDistribution.test_a_value_the_box_rules_out_leaves_nothing)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1175 (TestConditioningATruncatedDistribution.test_fixing_every_variable_needs_a_circuit)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1376 (TestMomentsOfATruncatedDistribution.test_the_way_to_integrate_survives_what_the_distribution_becomes)`

#### `ProbabilisticModel.sample`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L277-L283`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L277-L283) (7 LOC)

```python
@abstractmethod
def sample(self, amount: int) -> npt.NDArray
```

**Explanation:** Sample from the model.

**Parameters:**
- `amount`: `int` — The number of samples to draw.

**Returns:** `npt.NDArray` — The samples.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 1, tests: 10)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.sample`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.sample`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.sample`, `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.sample`, `krrood.probabilistic_models.distributions.multinomial.MultinomialDistribution.sample`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.sample`, `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian.TruncatedMultivariateGaussianDistribution.sample`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.sample` (+1 more)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:217 (ProbabilisticBackend.sample_bindings)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:214 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/monte_carlo_estimator.py:47 (MonteCarloEstimator.total_variation_distance)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:450 (LeafUnit.sample)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:393 (UnivariateInputLayer.sample_of_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:483 (ProbabilisticModel.plot_1d_numeric)` (+3 more)
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:188 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:98 (test_samples_lie_in_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:704 (TestSampling.test_every_sample_carries_one_number_per_variable)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:707 (TestSampling.test_samples_of_one_variable_are_still_a_column)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:711 (TestSampling.test_samples_fall_where_the_distribution_says_they_should)` (+5 more)

#### `ProbabilisticModel.moment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L285-L301`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L285-L301) (17 LOC)

```python
def moment(self, order: OrderType, center: CenterType) -> MomentType
```

**Explanation:** Calculate the (centralized) moment of the distribution.

.. math::

    \int_{-\infty}^{\infty} (x - center)^{order} pdf(x) dx

> **Note:** You can read more about queries of this class in Definition 22 in :cite:p:`choi2020probabilistic`_.
    :cite:p:`youtube2020probabilistic`

**Parameters:**
- `order`: `OrderType` — The orders of the moment as a variable map for every continuous and integer variable.
- `center`: `CenterType` — The center of the moment as a variable map for every continuous and integer variable.

**Returns:** `MomentType` — The moments of the variables in `order`.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 2, tests: 6)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.moment`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.moment`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.moment`, `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.moment`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.moment`, `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian.TruncatedMultivariateGaussianDistribution.moment`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.moment`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.moment`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:424 (LeafUnit.moment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2506 (MultivariateLeaf.moment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:316 (UnivariateInputLayer.moment_of_nodes_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:319 (ProbabilisticModel.expectation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:337 (ProbabilisticModel.variance)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:641 (TestMoments.test_a_higher_moment_matches_the_variable_s_own_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:640 (TestMoments.test_a_higher_moment_matches_the_variable_s_own_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1315 (TestMomentsOfATruncatedDistribution.test_a_second_moment_about_a_center_follows_from_the_mean_and_variance)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1331 (TestMomentsOfATruncatedDistribution.test_a_higher_moment_matches_the_truncated_normal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1334 (TestMomentsOfATruncatedDistribution.test_a_higher_moment_matches_the_truncated_normal)` (+1 more)

#### `ProbabilisticModel.expectation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L303-L319`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L303-L319) (17 LOC)

```python
def expectation(self, variables: Iterable[Variable] | None=None) -> MomentType
```

**Explanation:** Calculate the expectation of the numeric variables in `variables`.

**Parameters:**
- `variables`: `Iterable[Variable] | None` = `None` — The variable to calculate the expectation of.

**Returns:** `MomentType` — The expectation of the variable.

**Implementation Details:**
- Key calls: `self.moment`, `VariableMap`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 23)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:185 (ProbabilisticBackend._resolve_average)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:280 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:336 (ProbabilisticModel.variance)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:562 (ProbabilisticModel.univariate_expectation_trace)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:637 (ProbabilisticModel.plot_2d)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:702 (ProbabilisticModel.expectation_trace_2d_surface)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:386 (test_dirac_delta_moments)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:313 (test_truncated_samples_average_to_the_expectation)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:82 (mean_of)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:624 (TestMoments.test_the_expectation_is_the_mean)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:279 (test_expectation_of_a_subset_of_the_variables)` (+18 more)

#### `ProbabilisticModel.variance`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L321-L337`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L321-L337) (17 LOC)

```python
def variance(self, variables: Iterable[Variable] | None=None) -> MomentType
```

**Explanation:** Calculate the variance of the numeric variables in `variables`.

**Parameters:**
- `variables`: `Iterable[Variable] | None` = `None` — The variable to calculate the variance of.

**Returns:** `MomentType` — The variance of the variable.

**Implementation Details:**
- Key calls: `self.moment`, `self.expectation`, `VariableMap`, `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (8 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:388 (test_dirac_delta_moments)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:141 (test_gaussian_variance)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:89 (variance_of)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:631 (TestMoments.test_the_variance_is_the_diagonal_of_the_covariance)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:608 (test_expectation_and_variance)` (+3 more)

#### `ProbabilisticModel.universal_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L339-L345`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L339-L345) (7 LOC)

```python
def universal_simple_event(self) -> SimpleEvent
```

**Explanation:** Implementation defined in source.

**Returns:** `SimpleEvent` — A simple event that contains every possible value.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:204 (MultivariateGaussianDistribution.support)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:182 (test_circuit_of_a_network_with_a_conditional_circuit)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:246 (TestBuildingADistribution.test_the_support_is_every_value_the_variables_can_take)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:137 (test_the_circuit_puts_all_probability_on_the_reals)`

#### `ProbabilisticModel.apply_translation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L347-L357`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L347-L357) (11 LOC)

```python
def apply_translation(self, *, translation: dict[Variable, float]) -> None
```

**Explanation:** Translate the model in-place.

Translation is done by adding the translation to the variable location
influencing values. The translation can be viewed as what happens when you shift
the numeric variables of the model by a constant vector.

**Parameters:**
- `translation`: `dict[Variable, float]` — The variable value pairs to translate the model by.

**Returns:** `None`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Overridden by: `krrood.probabilistic_models.distributions.binomial.BinomialDistribution.apply_translation`, `krrood.probabilistic_models.distributions.binomial.TruncatedBinomialDistribution.apply_translation`, `krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.apply_translation`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.apply_translation`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.apply_translation`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.apply_translation`, `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.apply_translation`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.apply_translation` (+2 more)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2214 (ProbabilisticCircuit.apply_translation)`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:190 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:656 (TestTranslationAndScaling.test_translating_moves_the_mean_and_leaves_the_covariance)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:678 (TestTranslationAndScaling.test_a_translation_of_a_variable_it_is_not_over_is_ignored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:725 (TestCopying.test_a_copy_moves_without_moving_the_original)`

#### `ProbabilisticModel.apply_scaling`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L359-L369`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L359-L369) (11 LOC)

```python
def apply_scaling(self, *, scaling: dict[Variable, float]) -> None
```

**Explanation:** Scale the model in-place.

Scaling is done by multiplying the variable location influencing values. The
scaling can be viewed as what happens when you multiply the numeric variables of
the model by a constant vector.

**Parameters:**
- `scaling`: `dict[Variable, float]` — The variable value pairs to scale the model by.

**Returns:** `None`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Overridden by: `krrood.probabilistic_models.distributions.binomial.BinomialDistribution.apply_scaling`, `krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.apply_scaling`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.apply_scaling`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.apply_scaling`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.apply_scaling`, `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.apply_scaling`, `krrood.probabilistic_models.distributions.multivariate_gaussian.MultivariateGaussianDistribution.apply_scaling`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.apply_scaling` (+1 more)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2222 (ProbabilisticCircuit.apply_scaling)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:664 (TestTranslationAndScaling.test_scaling_multiplies_the_mean_and_squares_into_the_variance)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:672 (TestTranslationAndScaling.test_scaling_carries_into_a_covariance_once_per_variable)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:686 (TestTranslationAndScaling.test_a_scaling_of_a_variable_it_is_not_over_is_ignored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:694 (TestTranslationAndScaling.test_a_variable_left_out_of_a_scaling_keeps_its_size)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:741 (TestCopying.test_a_deep_copy_moves_without_moving_the_original)`

#### `ProbabilisticModel.plotly_layout`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L371-L386`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L371-L386) (16 LOC)

```python
def plotly_layout(self) -> dict[str, Any]
```

**Explanation:** Create a layout for the plotly plot.

**Returns:** `dict[str, Any]` — The layout.

**Implementation Details:**
- Key calls: `len`, `self.plotly_layout_1d`, `self.plotly_layout_2d`, `self.plotly_layout_3d`, `NotImplementedError`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/scripts/mlflow_example.py:73 (<module>)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:108 (test_plot_builds_a_figure)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:496 (test_surface_plot_of_a_two_dimensional_circuit_has_traces)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:132 (test_plot_of_a_symbolic_leaf_has_traces)`

#### `ProbabilisticModel.plotly_layout_1d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L388-L395`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L388-L395) (8 LOC)

```python
def plotly_layout_1d(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The layout argument for plotly figures as dict

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:378 (ProbabilisticModel.plotly_layout)`

#### `ProbabilisticModel.plotly_layout_2d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L397-L405`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L397-L405) (9 LOC)

```python
def plotly_layout_2d(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The layout argument for plotly figures as dict

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:380 (ProbabilisticModel.plotly_layout)`

#### `ProbabilisticModel.plotly_layout_3d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L407-L418`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L407-L418) (12 LOC)

```python
def plotly_layout_3d(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The layout argument for plotly figures as dict

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:382 (ProbabilisticModel.plotly_layout)`

#### `ProbabilisticModel.plot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L420-L444`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L420-L444) (25 LOC)

```python
def plot(self, number_of_samples: int=1000, surface=False, mode=False) -> list
```

**Explanation:** Top-level Plotly visualization dispatcher generating a list of graph traces tailored to the dimensionality and type of `self.variables`. Routes 1D models to `plot_1d_numeric` or `plot_1d_symbolic`, 2D models to `plot_2d_surface` (when `surface=True`) or `plot_2d`, 3D models to `plot_3d`, and raises `NotImplementedError` for models over more than three variables.

**Contract (Docstring):** Generate traces that can be plotted with plotly.

**Parameters:**
- `number_of_samples`: `int` = `1000` — The number of samples to draw.
- `surface` = `False` — If True, plot the model as a surface plot.
- `mode` = `False` — If True, plot the mode of the model.

**Returns:** `list` — The traces.

**Implementation Details:**
- Key calls: `len`, `self.plot_1d_numeric`, `self.plot_1d_symbolic`, `self.plot_2d_surface`, `self.plot_2d`, `self.plot_3d`, `NotImplementedError`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.plot`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.plot`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.plot`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:651 (IntegerDistribution.plot)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:108 (test_plot_builds_a_figure)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:132 (test_plot_of_a_symbolic_leaf_has_traces)`

#### `ProbabilisticModel.plot_1d_symbolic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L446-L472`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L446-L472) (27 LOC)

```python
def plot_1d_symbolic(self) -> list
```

**Explanation:** Generates a single Plotly `go.Bar` trace for a 1D `Symbolic` model by evaluating `self.probability_of_simple_event` for every element in `variable.domain`, coloring all maximum-probability mode bars with `MODE_TRACE_COLOR` and non-mode bars with `PDF_TRACE_COLOR`.

**Returns:** `list`

**Implementation Details:**
- Key calls: `go.Bar`, `list`, `probabilities.keys`, `probabilities.values`, `dict`, `max`, `str`, `self.probability_of_simple_event`, `SimpleEvent.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:433 (ProbabilisticModel.plot)`

#### `ProbabilisticModel.plot_1d_numeric`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L474-L553`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L474-L553) (80 LOC)

```python
def plot_1d_numeric(self, number_of_samples: int, mode=False) -> list
```

**Explanation:** Generates Plotly traces for a 1D numeric model by drawing `number_of_samples` samples augmented with `neighbouring_points` around finite support borders and 5% outer padding. Evaluates PDF (`self.likelihood`), optional CDF (`self.cumulative_distribution_function`, skipping on `UndefinedOperationError`), expectation marker, optional mode rectangles (catching `IntractableError`), and zero-density complement-of-support intervals.

**Contract (Docstring):** Plot a one-dimensional model using samples.

**Parameters:**
- `number_of_samples`: `int` — The number of samples to draw.
- `mode` = `False` — If True, plot the mode of the model.

**Returns:** `list` — The traces.

**Implementation Details:**
- Key calls: `self.univariate_expectation_trace`, `self.univariate_complement_of_support_trace`, `min`, `max`, `self.univariate_mode_traces`, `self.mode`, `go.Scatter`, `dict`, `self.likelihood`, `samples.reshape` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:431 (ProbabilisticModel.plot)`

#### `ProbabilisticModel.univariate_expectation_trace`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L555-L571`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L555-L571) (17 LOC)

```python
def univariate_expectation_trace(self, height: float) -> go.Scatter
```

**Explanation:** Create a trace for the expectation of the model in 1d.

**Parameters:**
- `height`: `float` — The height of the trace.

**Returns:** `go.Scatter` — The trace.

**Implementation Details:**
- Key calls: `go.Scatter`, `dict`, `self.expectation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:651 (IntegerDistribution.plot)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:549 (ProbabilisticModel.plot_1d_numeric)`

#### `ProbabilisticModel.univariate_mode_traces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L573-L599`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L573-L599) (27 LOC)

```python
def univariate_mode_traces(self, mode: Event | None, height: float)
```

**Explanation:** Builds a filled Plotly `go.Scatter` trace highlighting every `SimpleInterval` of a 1D `mode` event as a rectangle of height `height` separated by `None` breaks, returning an empty list when `mode` is `None`.

**Parameters:**
- `mode`: `Event | None`
- `height`: `float`

**Implementation Details:**
- Key calls: `go.Scatter`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:546 (ProbabilisticModel.plot_1d_numeric)`

#### `ProbabilisticModel.univariate_complement_of_support_trace`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L601-L625`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L601-L625) (25 LOC)

```python
def univariate_complement_of_support_trace(self, min_of_samples: float, max_of_samples: float) -> list
```

**Explanation:** Builds Plotly traces showing the zero-density gaps outside `self.support` within a padded window around `[min_of_samples, max_of_samples]`. Intersects `supporting_interval.complement()` with the padded `closed` limiting interval, delegates rendering to `SimpleEventPlotter`, and styles all traces to match `PDF_TRACE_NAME` and `PDF_TRACE_COLOR`.

**Contract (Docstring):** Create a trace for the complement of the support of the model in 1d.

**Parameters:**
- `min_of_samples`: `float` — The minimum value of the samples.
- `max_of_samples`: `float` — The maximum value of the samples.

**Returns:** `list` — A list of traces for the support of the model.

**Implementation Details:**
- Key calls: `trace.update`, `dict`, `SimpleEventPlotter(event=SimpleEvent.from_data({self.variables[0]: limited_complement_of_support})).plot`, `SimpleEventPlotter`, `SimpleEvent.from_data`, `closed`, `supporting_interval.complement`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:551 (ProbabilisticModel.plot_1d_numeric)`

#### `ProbabilisticModel.plot_2d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L627-L658`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L627-L658) (32 LOC)

```python
def plot_2d(self, number_of_samples: int, mode=False) -> list
```

**Explanation:** Generates a 2D Plotly scatter visualization of a bivariate model: draws `number_of_samples` samples colored by `self.likelihood(samples)`, overlays a marker for `self.expectation(self.variables)`, and optionally appends `self.multivariate_mode_traces()` when `mode=True`.

**Contract (Docstring):** Plot a two-dimensional model.

**Parameters:**
- `number_of_samples`: `int` — The number of samples to draw.
- `mode` = `False` — If True, plot the mode of the model.

**Returns:** `list` — The traces.

**Implementation Details:**
- Key calls: `self.multivariate_mode_traces`, `go.Scatter`, `dict`, `self.expectation`, `self.likelihood`, `self.sample`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:438 (ProbabilisticModel.plot)`

#### `ProbabilisticModel.plot_2d_surface`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L660-L699`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L660-L699) (40 LOC)

```python
def plot_2d_surface(self, number_of_samples: int) -> list
```

**Explanation:** Generates a 3D Plotly surface visualization of a 2D model's density. Draws `ceil(sqrt(number_of_samples))` samples to establish grid density and `max_likelihood`, adds a flat bounding-box base surface and 3D vertical expectation needle, and loops over every Cartesian product of intervals in `self.support.simple_sets` to append per-cell density surfaces via `plot_2d_surface_of_simple_event` sharing consistent `[0, max_likelihood]` color scaling.

**Contract (Docstring):** Plot a two-dimensional model as a surface plot.

**Parameters:**
- `number_of_samples`: `int` — The number of samples to draw.

**Returns:** `list` — The traces.

**Implementation Details:**
- Key calls: `tqdm.tqdm`, `itertools.product`, `simple_set.values`, `SimpleEvent.from_data`, `self.plot_2d_surface_of_simple_event`, `traces.append`, `self.expectation_trace_2d_surface`, `self.bounding_box_trace_of_simple_event`, `support.bounding_box`, `max` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:436 (ProbabilisticModel.plot)`

#### `ProbabilisticModel.expectation_trace_2d_surface`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L701-L711`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L701-L711) (11 LOC)

```python
def expectation_trace_2d_surface(self, height: float) -> go.Scatter3d
```

**Explanation:** Builds a vertical Plotly `go.Scatter3d` stem from `z = 0` to `z = height` located at the 2D expectation `(E[X], E[Y])` computed via `self.expectation(self.variables)` for overlay on 2D surface plots.

**Parameters:**
- `height`: `float`

**Returns:** `go.Scatter3d`

**Implementation Details:**
- Key calls: `go.Scatter3d`, `self.expectation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:679 (ProbabilisticModel.plot_2d_surface)`

#### `ProbabilisticModel.bounding_box_trace_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L713-L746`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L713-L746) (34 LOC)

```python
def bounding_box_trace_of_simple_event(self, simple_event: SimpleEvent, samples: npt.NDArray, fill_value=0.0) -> go.Surface
```

**Explanation:** Constructs a flat rectangular Plotly `go.Surface` at height `fill_value` spanning the finite (or sample-bounded when infinite) x/y extent of `simple_event`, nudged outward by one ULP via `np.nextafter` so border discontinuities render cleanly.

**Contract (Docstring):** Create a bounding box trace for a simple event.

fill_value: The height of the box.

**Parameters:**
- `simple_event`: `SimpleEvent` — The simple event. :param samples: The samples to read from if bounds are infinite. :param
- `samples`: `npt.NDArray`
- `fill_value` = `0.0`

**Returns:** `go.Surface` — The trace.

**Implementation Details:**
- Key calls: `go.Surface`, `np.nextafter`, `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:672 (ProbabilisticModel.plot_2d_surface)`

#### `ProbabilisticModel.plot_2d_surface_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L748-L804`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L748-L804) (57 LOC)

```python
def plot_2d_surface_of_simple_event(self, simple_event: SimpleEvent, samples: npt.NDArray)
```

**Explanation:** Builds a Plotly `go.Surface` evaluating `self.likelihood` over a 2D meshgrid restricted to a single bivariate `simple_event`. Filters `samples` falling inside `simple_event` (returning an empty `go.Surface()` if none), appends finite support borders and their `np.nextafter` exterior neighbors along both axes, sorts them, evaluates `self.likelihood` on the meshgrid, and reshapes into `(len(x), len(y))`.

**Parameters:**
- `simple_event`: `SimpleEvent`
- `samples`: `npt.NDArray`

**Implementation Details:**
- Key calls: `go.Surface`, `self.likelihood(meshgrid).reshape`, `self.likelihood`, `len`, `np.array(np.meshgrid(x, y)).T.reshape`, `np.array`, `np.meshgrid`, `y.sort`, `np.append`, `x.sort` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:691 (ProbabilisticModel.plot_2d_surface)`

#### `ProbabilisticModel.plot_3d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L806-L839`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L806-L839) (34 LOC)

```python
def plot_3d(self, number_of_samples: int, mode=False) -> list
```

**Explanation:** Generates a 3D Plotly scatter visualization (`go.Scatter3d`) for a trivariate model by sampling `number_of_samples` points colored by `self.likelihood(samples)`, adding a 3D expectation marker from `self.expectation(self.variables)`, and optionally appending `self.multivariate_mode_traces()` when `mode=True`.

**Contract (Docstring):** Plot a three-dimensional model using samples.

**Parameters:**
- `number_of_samples`: `int` — The number of samples to draw.
- `mode` = `False` — If True, plot the mode of the model.

**Returns:** `list` — The traces.s

**Implementation Details:**
- Key calls: `self.multivariate_mode_traces`, `go.Scatter3d`, `dict`, `self.expectation`, `self.likelihood`, `self.sample`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:440 (ProbabilisticModel.plot)`

#### `ProbabilisticModel.multivariate_mode_traces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L841-L853`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py#L841-L853) (13 LOC)

```python
def multivariate_mode_traces(self)
```

**Explanation:** Implementation defined in source.

**Returns:** traces for the mode of a multivariate model.

**Implementation Details:**
- Key calls: `EventPlotter(event=self.mode().event).plot`, `EventPlotter`, `self.mode`, `trace.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:654 (ProbabilisticModel.plot_2d)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:835 (ProbabilisticModel.plot_3d)`
