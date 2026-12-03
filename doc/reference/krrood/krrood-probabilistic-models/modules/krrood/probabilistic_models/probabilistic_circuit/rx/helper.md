[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.rx.helper`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py) (247 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 0 classes, 5 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Provides factory constructors for commonly used rustworkx-backed `ProbabilisticCircuit` distributions: `uniform_measure_of_event`, `uniform_measure_of_simple_event`, `fully_factorized`, `factorized_gaussian_mixture`, and in-place product expansion via `multiply_distributions`. Every callable in this module is actively used across packages—including `semantic_digital_twin` (`SemanticPositionDescription.sample_point_from_event`), `coraplex` (`MoveToReachTrainingEnvironment`), and `experiments` (`confidence_aware_eql` and Gaussian mixture benchmarks).

> **Module docstring:** Constructors of commonly used rustworkx circuits.

## Contents

- **Top-Level Functions:** [`uniform_measure_of_event`](#uniform_measure_of_event), [`uniform_measure_of_simple_event`](#uniform_measure_of_simple_event), [`fully_factorized`](#fully_factorized), [`factorized_gaussian_mixture`](#factorized_gaussian_mixture), [`multiply_distributions`](#multiply_distributions)

## Top-Level Functions

### `uniform_measure_of_event`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:L30-L47`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py#L30-L47) (18 LOC)

```python
def uniform_measure_of_event(event: Event) -> ProbabilisticCircuit
```

**Explanation:** Constructs a `ProbabilisticCircuit` representing the uniform probability distribution over an arbitrary composite `Event`. Computes `event.bounding_box()`, delegates construction of a factorized uniform distribution over that bounding box to `uniform_measure_of_simple_event`, and returns the truncated circuit `uniform_model.truncated(event).distribution` (propagating `UnboundedEventError` or `EventMixesPointsAndIntervalsError`). Actively used cross-package for sampling constrained spatial regions.

**Contract (Docstring):** Create a uniform measure for the given event.

**Parameters:**
- `event`: `Event` — The event

**Returns:** `ProbabilisticCircuit` — The circuit describing the uniform measure

**Implementation Details:**
- Key calls: `uniform_model.truncated`, `uniform_measure_of_simple_event`, `event.bounding_box`
- Raises: `EventMixesPointsAndIntervalsError` (If a continuous variable takes points and intervals in the box bounding the event.); `UnboundedEventError` (If the event does not bound a continuous variable from below and above.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 10)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:967 (HasSupportingSurface._build_surface_sampler)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_helpers.py:60 (test_uniform_measure_of_a_bounded_event)`, `test/krrood_probabilistic_models_test/test_rx/test_helpers.py:70 (test_an_unbounded_event_has_no_uniform_measure)`, `test/krrood_probabilistic_models_test/test_rx/test_uniform_measure.py:31 (test_the_uniform_measure_of_an_event_with_points_samples_inside_it)`, `test/krrood_probabilistic_models_test/test_rx/test_uniform_measure.py:44 (test_the_uniform_measure_of_a_single_point_is_that_point)`, `test/krrood_probabilistic_models_test/test_rx/test_uniform_measure.py:64 (test_the_uniform_measure_of_pieces_sharing_a_point_samples_inside_them)` (+5 more)

### `uniform_measure_of_simple_event`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:L50-L137`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py#L50-L137) (88 LOC)

```python
def uniform_measure_of_simple_event(simple_event: SimpleEvent) -> ProbabilisticCircuit
```

**Explanation:** Builds a factorized `ProbabilisticCircuit` rooted at a `ProductUnit` encoding the uniform measure over a single `SimpleEvent`. Rejects mixed singleton/interval continuous assignments (`EventMixesPointsAndIntervalsError`) and non-finite continuous bounds (`UnboundedEventError`); models continuous variables as a normalized `SumUnit` of `DiracDeltaDistribution` leaves (all singletons) or `UniformDistribution` leaves weighted by `-log_pdf`, and models `Symbolic`/`Integer` variables as `UnivariateDiscreteLeaf` uniform distributions. Actively used cross-package in `semantic_digital_twin/semantic_annotations/position_descriptions.py` (`SemanticPositionDescription.sample_point_from_event`).

**Contract (Docstring):** Create a uniform measure for the given simple event.

**Parameters:**
- `simple_event`: `SimpleEvent` — The simple event

**Returns:** `ProbabilisticCircuit` — The circuit describing the uniform measure over the simple event

**Implementation Details:**
- Key calls: `simple_event.items`, `isinstance`, `math.isfinite`, `UnboundedEventError`, `SumUnit`, `all`, `assignment_.is_singleton`, `DiracDeltaDistribution`, `distribution.add_subcircuit`, `UnivariateContinuousLeaf` (+15 more)
- Raises: `EventMixesPointsAndIntervalsError` (If a continuous variable takes points and intervals.); `NotImplementedError`; `UnboundedEventError` (If the simple event does not bound a continuous variable from below and above.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:173 (SemanticPositionDescription.sample_point_from_event)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:45 (uniform_measure_of_event)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:943 (test_uniform_measure_of_a_simple_event)`

### `fully_factorized`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:L140-L191`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py#L140-L191) (52 LOC)

```python
def fully_factorized(variables: Iterable[Variable], means: Optional[Dict[Continuous, float]]=None, variances: Optional[Dict[Continuous, float]]=None) -> ProbabilisticCircuit
```

**Explanation:** Creates a fully factorized `ProbabilisticCircuit` rooted at a `ProductUnit` with one independent leaf per variable in `variables`. Assigns each `Continuous` or `Integer` variable a `GaussianDistribution` parameterized by `means.get(variable, 0.0)` and `scale=variances.get(variable, 1.0)` (note: the parameter named `variances` is passed directly to `GaussianDistribution.scale`), assigns each `Symbolic` variable a uniform `SymbolicDistribution` over its domain elements, and raises `NotImplementedError` for other variable types. Actively used cross-package in `coraplex/training_environments/training_environment.py` and `experiments/confidence_aware_eql/data_generation.py`.

**Contract (Docstring):** Create a fully factorized distribution over a set of variables.

For symbolic variables, the distribution is uniform. For continuous variables, the
distribution is normal.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables.
- `means`: `Optional[Dict[Continuous, float]]` = `None` — The means of the normal distributions. Defaults to 0 for every not specified variable.
- `variances`: `Optional[Dict[Continuous, float]]` = `None` — The variances of the normal distributions. Defaults to 1 for every not specified variable.

**Returns:** `ProbabilisticCircuit` — The circuit describing the fully factorized normal distribution

**Implementation Details:**
- Key calls: `isinstance`, `GaussianDistribution`, `means.get`, `variances.get`, `leaf`, `list`, `SymbolicDistribution`, `MissingDict`, `hash`, `len` (+4 more)
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 6)
- Cross-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:276 (MoveToReachTrainingEnvironment.setup_backend)`, `coraplex/src/coraplex/training_environments/training_environment.py:304 (MoveToReachTrainingEnvironment.setup_backend_from_path)`, `experiments/src/experiments/confidence_aware_eql/data_generation.py:61 (MassDistribution.generate_objects)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:68 (FullyFactorizedRegistry.get_model)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:149 (test_learn_updates_only_learnable_units)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:252 (test_fit_reads_columns_by_variable_name)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:66 (_make_factorized_template)`, `test/krrood_probabilistic_models_test/test_rx/test_helpers.py:25 (fully_factorized_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:954 (test_fully_factorized)` (+1 more)

### `factorized_gaussian_mixture`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:L194-L222`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py#L194-L222) (29 LOC)

```python
def factorized_gaussian_mixture(variables: Sequence[Continuous], means: npt.NDArray, scales: npt.NDArray) -> ProbabilisticCircuit
```

**Explanation:** Builds an equally weighted mixture (`SumUnit` normalized via `root.normalize()`) of factorized Gaussian `ProductUnit` components over continuous `variables`. Each row of `means` and `scales` produces one `ProductUnit` containing one `GaussianDistribution` leaf per variable with `location=float(mean)` and `scale=float(scale)`. Actively used cross-package in benchmark experiments.

**Contract (Docstring):** Create an equally weighted mixture of fully factorized Gaussian distributions.

**Parameters:**
- `variables`: `Sequence[Continuous]` — The variables, in the order of the columns of `means` and `scales`.
- `means`: `npt.NDArray` — The mean of every variable, one row per mixture component.
- `scales`: `npt.NDArray` — The standard deviation of every variable, one row per mixture component.

**Returns:** `ProbabilisticCircuit` — The circuit describing the mixture.

**Implementation Details:**
- Key calls: `root.normalize`, `zip`, `ProductUnit`, `component.add_subcircuit`, `leaf`, `GaussianDistribution`, `float`, `root.add_subcircuit`, `SumUnit`, `ProbabilisticCircuit`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:185 (ExpectationMaximizationSpeedComparison.measure)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:69 (iris_starting_circuit)`

### `multiply_distributions`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:L225-L247`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py#L225-L247) (23 LOC)

```python
def multiply_distributions(distribution: ProbabilisticCircuit, expansion: ProbabilisticCircuit)
```

**Explanation:** Expands `distribution` in place to represent the independent product of `distribution` and `expansion`. Mounts a subgraph copy of `expansion.root` into `distribution` via `distribution.mount`, creates a new `ProductUnit` root in `distribution`, attaches both the mounted expansion root and the previous `old_distribution_root` as subcircuits, and returns `distribution`. Actively used cross-package.

**Contract (Docstring):** Expand the `distribution` by the `expansion` using factorization.

`distribution` is expanded in-place.

The resulting distribution is the product of the expansion and the distribution.

**Parameters:**
- `distribution`: `ProbabilisticCircuit` — The probabilistic circuit to expand
- `expansion`: `ProbabilisticCircuit` — The probabilistic circuit to use for expansion

**Returns:** The expanded probabilistic circuit

**Implementation Details:**
- Key calls: `new_root.add_subcircuit`, `ProductUnit`, `distribution.mount`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:307 (MoveToReachTrainingEnvironment.setup_backend_from_path)`
