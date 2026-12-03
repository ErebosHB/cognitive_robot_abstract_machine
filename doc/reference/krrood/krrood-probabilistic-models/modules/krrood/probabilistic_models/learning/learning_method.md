[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.learning.learning_method`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py) (122 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `LearningMethod` abstract strategy (`fit(data, variables) -> GroundableCircuit`) and two composable wrappers: `StratifiedLearning` (which partitions a DataFrame by discrete values of chosen variables, fits one subcircuit per stratum, and combines them under a frequency-weighted `SumUnit` to guarantee support determinism for causal queries) and `LayeredLearning` (which converts the fitted rustworkx circuit into a `LayeredProbabilisticCircuit`).

> **Module docstring:** The ways a probabilistic circuit is fitted on a dataframe, so that a model owning a
circuit can be told how to fit it instead of fitting it itself.

## Contents

- **Classes:** [`LearningMethod`](#class-learningmethod) (1 methods), [`StratifiedLearning`](#class-stratifiedlearning) (1 methods), [`LayeredLearning`](#class-layeredlearning) (1 methods)

## Classes

### Class `LearningMethod`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:L35-L54`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py#L35-L54) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 29 prod, 0 test

A way of fitting a probabilistic circuit on a dataframe.

#### `LearningMethod.fit`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:L41-L54`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py#L41-L54) (14 LOC)

```python
@abstractmethod
def fit(self, data: pd.DataFrame, variables: Iterable[AnnotatedVariable] | None=None) -> GroundableCircuit
```

**Explanation:** Abstract strategy contract defining how any circuit structure or parameter learner fits a `GroundableCircuit` to a tabular pandas `DataFrame` (`data`) and optional `AnnotatedVariable` metadata (`variables`, inferred automatically when `None`). Serves as the polymorphic entry point for JPTs, Gaussian mixtures, StepMix, LearnSPN, HCLT, EM, and wrappers (`StratifiedLearning`, `LayeredLearning`), and is invoked cross-package in `gaussian_mixture_benchmark.py`.

**Contract (Docstring):** Fit a circuit on the rows of a dataframe.

**Parameters:**
- `data`: `pd.DataFrame` — The training rows, one column per variable.
- `variables`: `Iterable[AnnotatedVariable] | None` = `None` — The variables inferred over the rows, one per column, carrying the annotation (mean, standard deviation, split thresholds) the fit is guided by. `None` infers them from the data.

**Returns:** `GroundableCircuit` — The fitted circuit.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.learning_method.StratifiedLearning.fit`, `krrood.probabilistic_models.learning.learning_method.LayeredLearning.fit`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.expectation_maximization.ExpectationMaximizationLearning.fit`, `krrood.probabilistic_models.learning.structure.gaussian_mixture.gaussian_mixture_model.GaussianMixtureModel.fit`, `krrood.probabilistic_models.learning.structure.gaussian_mixture.step_mix_model.StepMixModel.fit`, `krrood.probabilistic_models.learning.structure.jpt.jpt.JointProbabilityTree.fit`, `krrood.probabilistic_models.learning.structure.row_kernel_mixture.RowKernelMixture.fit`
- Cross-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:278 (measure)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:93 (StratifiedLearning.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:121 (LayeredLearning.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:490 (RelationalProbabilisticCircuit.fit)`

### Class `StratifiedLearning`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:L58-L101`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py#L58-L101) | **Bases:** `LearningMethod` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 24 test

Fits one circuit per distinct joint value of some variables with another learning
method, and combines them under a sum weighted by each value's relative frequency.

Every row of one partition shares the same value of those variables, so within its
circuit their distribution is a single point by construction, however the wrapped
method splits on the remaining variables: the fitted circuit is
support-deterministic over them, the precondition a causal query on them needs. A
single unconstrained fit could instead spread rows sharing a value across sibling
leaves.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `Sequence[str]` | *(required)* | The names of the variables whose joint value the rows are partitioned by; a single variable is a one-element sequence. |
| `method` | `LearningMethod` | *(required)* | What every partition is fitted with. |

#### `StratifiedLearning.fit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:L82-L101`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py#L82-L101) (20 LOC)

```python
def fit(self, data: pd.DataFrame, variables: Iterable[AnnotatedVariable] | None=None) -> ProbabilisticCircuit
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`):** Fit a circuit on the rows of a dataframe.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `pd.DataFrame` — The training rows, one column per variable.
- `variables`: `Iterable[AnnotatedVariable] | None` = `None` — The variables inferred over the rows, one per column, carrying the annotation (mean, standard deviation, split thresholds) the fit is guided by. `None` infers them from the data.

**Returns:** `ProbabilisticCircuit` — The fitted circuit.

**Implementation Details:**
- Key calls: `data.groupby`, `list`, `self.method.fit`, `partition.reset_index`, `result.mount`, `root.add_subcircuit`, `math.log`, `len`, `SumUnit`, `ProbabilisticCircuit` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.learning_method.LearningMethod.fit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 13)
- Overrides: `krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:175 (test_a_mixture_fitted_outside_is_converted)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:209 (test_refitting_leaves_an_earlier_circuit_unchanged)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:212 (test_refitting_leaves_an_earlier_circuit_unchanged)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:238 (_two_component_fit)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:272 (test_stepmix_fits_continuous_data_with_the_density_of_its_mixture)` (+8 more)

### Class `LayeredLearning`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:L105-L122`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py#L105-L122) | **Bases:** `LearningMethod` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 19 test

Fits a circuit with another learning method and converts it into a layered circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `method` | `LearningMethod` | *(required)* | What the circuit is fitted with. |

#### `LayeredLearning.fit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:L115-L122`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py#L115-L122) (8 LOC)

```python
def fit(self, data: pd.DataFrame, variables: Iterable[AnnotatedVariable] | None=None) -> LayeredProbabilisticCircuit
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`):** Fit a circuit on the rows of a dataframe.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `pd.DataFrame` — The training rows, one column per variable.
- `variables`: `Iterable[AnnotatedVariable] | None` = `None` — The variables inferred over the rows, one per column, carrying the annotation (mean, standard deviation, split thresholds) the fit is guided by. `None` infers them from the data.

**Returns:** `LayeredProbabilisticCircuit` — The fitted circuit.

**Implementation Details:**
- Key calls: `RustworkxCircuitToLayeredCircuitConverter.convert`, `self.method.fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.learning_method.LearningMethod.fit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`
