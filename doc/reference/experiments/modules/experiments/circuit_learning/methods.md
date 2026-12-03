[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.circuit_learning.methods`

- **Source:** [`experiments/src/experiments/circuit_learning/methods.py`](../../../../../../experiments/src/experiments/circuit_learning/methods.py) (943 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 17 classes, 0 top-level functions, 38 total functions/methods (37 active, 0 test-only, 1 unreferenced)

## Overview

Defines all seven circuit learning methods (`LearningMethod` enum and `BenchmarkMethod` subclasses) plus shared training orchestration (`TrainingContext`, `ExpectationMaximizationPhase`, `ValidationScore`, `BenchmarkMethods`). Covers RAT-SPN with Adam gradient descent, full-batch/host EM, and online EM; Joint Probability Trees (`JointProbabilityTreeBaseline`); Hidden Chow-Liu Trees with two-phase EM (`HiddenChowLiuTreeByExpectationMaximization`); Latent Variable Distillation via a masked autoencoder (`LatentVariableDistillationByExpectationMaximization`); and validation-grid LearnSPN (`LearnSumProductNetworkByValidation`, using `EntityQueryLanguageGenerativeBackend` for hyperparameter grid generation).

> **Module docstring:** The learning methods of the circuit learning benchmark, each producing a layered circuit
from the training rows of a dataset in a computation setting, iterative methods training
until their loss converges.

## Contents

- **Classes:** [`LearningMethod`](#class-learningmethod) (0 methods), [`ParameterLearnerBuilder`](#class-parameterlearnerbuilder) (1 methods), [`LearnedCircuit`](#class-learnedcircuit) (0 methods), [`TrainingContext`](#class-trainingcontext) (3 methods), [`ExpectationMaximizationPhase`](#class-expectationmaximizationphase) (2 methods), [`BenchmarkMethod`](#class-benchmarkmethod) (4 methods), [`RandomTensorizedSumProductNetworkLearning`](#class-randomtensorizedsumproductnetworklearning) (1 methods), [`RandomTensorizedSumProductNetworkByMiniBatches`](#class-randomtensorizedsumproductnetworkbyminibatches) (1 methods), [`RandomTensorizedSumProductNetworkByGradientDescent`](#class-randomtensorizedsumproductnetworkbygradientdescent) (3 methods), [`RandomTensorizedSumProductNetworkByExpectationMaximization`](#class-randomtensorizedsumproductnetworkbyexpectationmaximization) (4 methods), [`RandomTensorizedSumProductNetworkByOnlineExpectationMaximization`](#class-randomtensorizedsumproductnetworkbyonlineexpectationmaximization) (2 methods), [`JointProbabilityTreeBaseline`](#class-jointprobabilitytreebaseline) (3 methods), [`HiddenChowLiuTreeByExpectationMaximization`](#class-hiddenchowliutreebyexpectationmaximization) (5 methods), [`LatentVariableDistillationByExpectationMaximization`](#class-latentvariabledistillationbyexpectationmaximization) (3 methods), [`ValidationScore`](#class-validationscore) (1 methods), [`LearnSumProductNetworkByValidation`](#class-learnsumproductnetworkbyvalidation) (4 methods), [`BenchmarkMethods`](#class-benchmarkmethods) (1 methods)

## Classes

### Class `LearningMethod`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L102-L117`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L102-L117) | **Bases:** `StrEnum` | **Class references:** 25 prod, 13 test

A learning method of the benchmark, baselines included.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ParameterLearnerBuilder`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L124-L138`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L124-L138) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

A builder of the learner that trains the parameters of a circuit in a setting.

#### `ParameterLearnerBuilder.learner`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L130-L138`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L130-L138) (9 LOC)

```python
@abstractmethod
def learner(self, *, root: Layer, setting: ComputationSetting) -> CircuitParameterLearning
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `root`: `Layer` — The root of the circuit placed as the setting says.
- `setting`: `ComputationSetting` — The setting that trains.

**Returns:** `CircuitParameterLearning` — The learner that trains the circuit in the setting.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Overridden by: `experiments.circuit_learning.methods.ExpectationMaximizationPhase.learner`, `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByGradientDescent.learner`, `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByExpectationMaximization.learner`
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:208 (TrainingContext.rows_per_step)`, `experiments/src/experiments/circuit_learning/methods.py:427 (RandomTensorizedSumProductNetworkByMiniBatches.learn)`
- Test references: `test/experiments_test/circuit_learning_test/test_training_context.py:77 (context_fitting_rows)`

### Class `LearnedCircuit`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L145-L158`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L145-L158) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 0 test

A circuit a method learned and how its iterative training ended.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit` | `LayeredProbabilisticCircuit` | *(required)* | The learned circuit, its parameters stored as the setting it was learned in says. |
| `history` | `ConvergenceHistory \| None` | *(required)* | The losses of the epochs of the iterative training, `None` for methods without. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TrainingContext`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L162-L243`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L162-L243) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 15 test

The limits a method trains within.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `convergence` | `Convergence` | *(required)* | When iterative training stops. |
| `memory_budget_bytes` | `int` | *(required)* | The most memory of its device a training step may allocate. |

#### `TrainingContext.device_memory`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L177-L187`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L177-L187) (11 LOC)

```python
def device_memory(self, *, setting: ComputationSetting) -> DeviceMemory
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `setting`: `ComputationSetting` — The setting that trains.

**Returns:** `DeviceMemory` — The memory of its device within `memory_budget_bytes`.

**Implementation Details:**
- Key calls: `BudgetedMemory`, `JaxDeviceMemory`, `jax.devices`, `HostMemory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:212 (TrainingContext.rows_per_step)`

#### `TrainingContext.rows_per_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L189-L214`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L189-L214) (26 LOC)

```python
def rows_per_step(self, *, circuit: LayeredProbabilisticCircuit, setting: ComputationSetting, rows: npt.NDArray[np.float64], learner_builder: ParameterLearnerBuilder) -> int
```

**Explanation:** Estimates the maximum mini-batch size that fits within `self.memory_budget_bytes` for a given `circuit`, `setting`, and `learner_builder`. Clones `setting` onto `ArrayLibrary.JAX`, places the circuit, queries the JAX learner's XLA-backed `step_memory` estimator on the encoded `rows`, delegates to `MiniBatches.fitting_in_memory` using `self.device_memory(setting=setting)`, and clamps the resulting batch size to `len(rows)`.

**Parameters:**
- `circuit`: `LayeredProbabilisticCircuit` — The circuit, with host parameters.
- `setting`: `ComputationSetting` — The setting that trains.
- `rows`: `npt.NDArray[np.float64]` — The encoded training rows.
- `learner_builder`: `ParameterLearnerBuilder` — The builder of the learner that trains.

**Returns:** `int` — The most rows a training step of the builder's learner fits in the memory budget, as XLA measures the step in jax on the setting's device with the setting's edges, at most all rows.

**Implementation Details:**
- Key calls: `min`, `len`, `MiniBatches.fitting_in_memory`, `self.device_memory`, `learner_builder.learner(root=placed.root, setting=jax_setting).step_memory`, `learner_builder.learner`, `jax_setting.asarray`, `placed.encoded`, `jax_setting.placed`, `dataclasses.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:433 (RandomTensorizedSumProductNetworkByMiniBatches.learn)`, `experiments/src/experiments/circuit_learning/methods.py:714 (HiddenChowLiuTreeByExpectationMaximization.learn)`
- Test references: `test/experiments_test/circuit_learning_test/test_training_context.py:111 (test_the_rows_of_a_step_are_measured_with_the_edges_of_the_setting)`, `test/experiments_test/circuit_learning_test/test_training_context.py:136 (test_the_rows_of_a_step_are_measured_with_the_learner_that_trains)`

#### `TrainingContext.train_until_converged`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L216-L243`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L216-L243) (28 LOC)

```python
def train_until_converged(self, *, learner: CircuitParameterLearning, circuit: LayeredProbabilisticCircuit, setting: ComputationSetting, rows: npt.NDArray[np.float64], most_rows_per_step: int, seed: int) -> TrainingRun
```

**Explanation:** Runs shuffled mini-batch iterative parameter training on a placed `circuit` until `self.convergence` terminates it. Aligns `most_rows_per_step` to a valid even batch size via `learner.largest_even_batch_size`, constructs a seeded `MiniBatches` schedule, transfers `circuit.encoded(rows)` to the setting's array backend via `setting.asarray`, and invokes `learner.minimize_until_converged`, returning the `TrainingRun`.

**Parameters:**
- `learner`: `CircuitParameterLearning` — The learner of the circuit's root.
- `circuit`: `LayeredProbabilisticCircuit` — The circuit placed as the setting says.
- `setting`: `ComputationSetting` — The setting that trains.
- `rows`: `npt.NDArray[np.float64]` — The training rows, as the datasets encode them.
- `most_rows_per_step`: `int` — The most rows a step may train on.
- `seed`: `int` — The seed of the order of the rows.

**Returns:** `TrainingRun` — The run of shuffled mini-batches until `convergence` stops it.

**Implementation Details:**
- Key calls: `learner.minimize_until_converged`, `setting.asarray`, `circuit.encoded`, `MiniBatches`, `learner.largest_even_batch_size`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:426 (RandomTensorizedSumProductNetworkByMiniBatches.learn)`, `experiments/src/experiments/circuit_learning/methods.py:707 (HiddenChowLiuTreeByExpectationMaximization.learn)`

### Class `ExpectationMaximizationPhase`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L250-L303`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L250-L303) | **Bases:** `ParameterLearnerBuilder` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Tensorized expectation maximization with one schedule of updates, trained until the
training context's convergence stops it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `batch_size` | `int \| None` | `None` | The most rows per step, fewer if they do not fit in memory; as many as fit if `None`. |
| `batches_per_update` | `int \| None` | `None` | The batches after which the parameters are updated, once per epoch if `None`. |
| `step_size` | `float` | `1.0` | The share of the way to the maximizing parameters that an update moves. |
| `regularization` | `MaximizationRegularization` | `field(default_factory=MaximizationRegularization)` | The regularization of the maximizing parameters. |

#### `ExpectationMaximizationPhase.mini_batch`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L280-L285`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L280-L285) (6 LOC)

```python
@classmethod
def mini_batch(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — Mini-batch expectation maximization that moves a tenth of the way to the maximizing parameters after every batch of 512 rows.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:678 (HiddenChowLiuTreeByExpectationMaximization)`

#### `ExpectationMaximizationPhase.learner`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L287-L303`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L287-L303) (17 LOC)

```python
def learner(self, *, root: Layer, setting: ComputationSetting) -> CircuitParameterLearning
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `root`: `Layer` — The root of the circuit placed as the setting says.
- `setting`: `ComputationSetting` — The setting that trains.

**Returns:** `CircuitParameterLearning` — The learner that trains the circuit in the setting.

**Implementation Details:**
- Key calls: `JaxExpectationMaximization`, `TorchExpectationMaximization`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `experiments.circuit_learning.methods.ParameterLearnerBuilder.learner`
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:535 (RandomTensorizedSumProductNetworkByExpectationMaximization.learner)`

### Class `BenchmarkMethod`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L310-L355`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L310-L355) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

A way of learning a circuit from the training rows of a dataset.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `seed` | `int` | `69` | The seed of the structure, the initial parameters and the order of the rows. |

#### `BenchmarkMethod.name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L322-L325`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L322-L325) (4 LOC)

```python
@property
@abstractmethod
def name(self) -> LearningMethod
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `LearningMethod` — The name of the method.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 0)
- Overridden by: `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByGradientDescent.name`, `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByExpectationMaximization.name`, `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByOnlineExpectationMaximization.name`, `experiments.circuit_learning.methods.JointProbabilityTreeBaseline.name`, `experiments.circuit_learning.methods.HiddenChowLiuTreeByExpectationMaximization.name`, `experiments.circuit_learning.methods.LatentVariableDistillationByExpectationMaximization.name`, `experiments.circuit_learning.methods.LearnSumProductNetworkByValidation.name`
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:129 (TrainingMeasurement.run)`

#### `BenchmarkMethod.settings`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L328-L332`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L328-L332) (5 LOC)

```python
@abstractmethod
def settings(self) -> list[ComputationSetting]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[ComputationSetting]` — The settings the method can learn in, the one it is measured in first leading.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByGradientDescent.settings`, `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByExpectationMaximization.settings`, `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByOnlineExpectationMaximization.settings`, `experiments.circuit_learning.methods.JointProbabilityTreeBaseline.settings`, `experiments.circuit_learning.methods.HiddenChowLiuTreeByExpectationMaximization.settings`, `experiments.circuit_learning.methods.LearnSumProductNetworkByValidation.settings`
- Intra-package callers: `experiments/src/experiments/circuit_learning/records.py:88 (BenchmarkRun.training_run)`
- Test references: `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:36 (training_run)`

#### `BenchmarkMethod.supports`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L334-L339`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L334-L339) (6 LOC)

```python
def supports(self, *, dataset: BenchmarkDataset) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `BenchmarkDataset` — A dataset.

**Returns:** `bool` — Whether the method learns from the kinds of variables of the dataset.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BenchmarkMethod.learn`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L342-L355`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L342-L355) (14 LOC)

```python
@abstractmethod
def learn(self, *, dataset: BenchmarkDataset, setting: ComputationSetting, context: TrainingContext) -> LearnedCircuit
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset, of which only the training and validation rows are read.
- `setting`: `ComputationSetting` — The setting to learn in, one of `settings`.
- `context`: `TrainingContext` — The limits of training.

**Returns:** `LearnedCircuit` — The learned circuit.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByMiniBatches.learn`, `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByExpectationMaximization.learn`, `experiments.circuit_learning.methods.JointProbabilityTreeBaseline.learn`, `experiments.circuit_learning.methods.HiddenChowLiuTreeByExpectationMaximization.learn`, `experiments.circuit_learning.methods.LearnSumProductNetworkByValidation.learn`
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:110 (TrainingMeasurement.run)`

### Class `RandomTensorizedSumProductNetworkLearning`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L359-L399`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L359-L399) | **Bases:** `BenchmarkMethod`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A way of learning the parameters of a RAT-SPN :cite:`peharz2020random`, built from a
random region graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `depth` | `int` | `3` | The number of splits of a region graph repetition, at most the base two logarithm of the number of variables. |
| `repetitions` | `int` | `10` | The number of random repetitions of the region graph. |
| `units` | `int` | `10` | The number of input distributions of a leaf region and sum units of a region. |

#### `RandomTensorizedSumProductNetworkLearning.random_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L381-L399`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L381-L399) (19 LOC)

```python
def random_circuit(self, *, dataset: BenchmarkDataset) -> LayeredProbabilisticCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset.

**Returns:** `LayeredProbabilisticCircuit` — The randomly initialized RAT-SPN over the variables of the dataset.

**Implementation Details:**
- Key calls: `RegionGraph(variables=dataset.variables, partitions=2, depth=depth, repetitions=self.repetitions, seed=self.seed).create`, `RegionGraph(variables=dataset.variables, partitions=2, depth=depth, repetitions=self.repetitions, seed=self.seed).create`, `RegionGraph`, `min`, `max`, `int`, `np.log2`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:423 (RandomTensorizedSumProductNetworkByMiniBatches.learn)`, `experiments/src/experiments/circuit_learning/methods.py:556 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`
- Test references: `test/experiments_test/circuit_learning_test/test_training_context.py:40 (circuit)`

### Class `RandomTensorizedSumProductNetworkByMiniBatches`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L403-L440`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L403-L440) | **Bases:** `RandomTensorizedSumProductNetworkLearning`, `ParameterLearnerBuilder`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A RAT-SPN whose parameters a learner of the setting's array library trains on
shuffled mini-batches until the training loss converges.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `batch_size` | `int` | `1024` | The most rows per step, fewer if they do not fit in memory. |

#### `RandomTensorizedSumProductNetworkByMiniBatches.learn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L416-L440`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L416-L440) (25 LOC)

```python
def learn(self, *, dataset: BenchmarkDataset, setting: ComputationSetting, context: TrainingContext) -> LearnedCircuit
```

**Explanation:** Template training routine for mini-batch RAT-SPN learners (gradient descent and tensorized EM). Builds a random region-graph circuit on host via `self.random_circuit(dataset=dataset)`, encodes training rows, places the circuit into `setting`, bounds `most_rows_per_step` by `min(self.batch_size, context.rows_per_step(...))`, trains via `context.train_until_converged`, updates `circuit.root` to the trained root, and returns `LearnedCircuit`.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset, of which only the training and validation rows are read.
- `setting`: `ComputationSetting` — The setting to learn in, one of `settings`.
- `context`: `TrainingContext` — The limits of training.

**Returns:** `LearnedCircuit` — The learned circuit.

**Implementation Details:**
- Key calls: `LearnedCircuit`, `context.train_until_converged`, `self.learner`, `min`, `context.rows_per_step`, `setting.placed`, `dataset.encoded`, `self.random_circuit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.learn`
- Overridden by: `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByExpectationMaximization.learn`
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:553 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`

### Class `RandomTensorizedSumProductNetworkByGradientDescent`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L444-L492`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L444-L492) | **Bases:** `RandomTensorizedSumProductNetworkByMiniBatches` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

A RAT-SPN trained generatively by mini-batch gradient descent with Adam, whose
learning rate is reduced on plateaus of the training loss, on batches of at most the
largest size :cite:`liu2025rethinking` tune Adam over.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning_rate` | `float` | `0.01` | The initial learning rate of Adam. |
| `learning_rate_plateau` | `LearningRatePlateau` | `field(default_factory=LearningRatePlateau)` | The schedule of the learning rate. |

#### `RandomTensorizedSumProductNetworkByGradientDescent.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L466-L467`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L466-L467) (2 LOC)

```python
@property
def name(self) -> LearningMethod
```

**Explanation:** Read-only property returning `LearningMethod.RANDOM_TENSORIZED_SUM_PRODUCT_NETWORK_GRADIENT_DESCENT`.

**Returns:** `LearningMethod` — The name of the method.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:559 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:943 (BenchmarkMethods.find)`

#### `RandomTensorizedSumProductNetworkByGradientDescent.settings`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L469-L472`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L469-L472) (4 LOC)

```python
def settings(self) -> list[ComputationSetting]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ComputationSetting]` — The settings the method can learn in, the one it is measured in first leading.

**Implementation Details:**
- Key calls: `ComputationSetting.grid`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.BenchmarkMethod.settings) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.settings`

#### `RandomTensorizedSumProductNetworkByGradientDescent.learner`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L474-L492`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L474-L492) (19 LOC)

```python
def learner(self, *, root: Layer, setting: ComputationSetting) -> CircuitParameterLearning
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `root`: `Layer` — The root of the circuit placed as the setting says.
- `setting`: `ComputationSetting` — The setting that trains.

**Returns:** `CircuitParameterLearning` — The learner that trains the circuit in the setting.

**Implementation Details:**
- Key calls: `JaxGradientDescent`, `AverageNegativeLogLikelihood`, `optax.inject_hyperparams(optax.adam)`, `optax.inject_hyperparams`, `TorchGradientDescent`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `experiments.circuit_learning.methods.ParameterLearnerBuilder.learner`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:708 (HiddenChowLiuTreeByExpectationMaximization.learn)`

### Class `RandomTensorizedSumProductNetworkByExpectationMaximization`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L496-L575`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L496-L575) | **Bases:** `RandomTensorizedSumProductNetworkByMiniBatches` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

A RAT-SPN trained by full-batch expectation maximization until the training
log-likelihood converges: on its rustworkx form in the host setting, tensorized on
mini-batches whose statistics accumulate over every epoch in the other settings.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expectation_maximization` | `ExpectationMaximization` | `field(default_factory=ExpectationMaximization)` | The host expectation maximization, whose regularization the tensorized one shares. |
| `batches_per_update` | `int \| None` | `None` | The batches after which the tensorized parameters are updated, once per epoch if `None`. |
| `step_size` | `float` | `1.0` | The share of the way to the maximizing parameters that a tensorized update moves. |

#### `RandomTensorizedSumProductNetworkByExpectationMaximization.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L524-L525`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L524-L525) (2 LOC)

```python
@property
def name(self) -> LearningMethod
```

**Explanation:** Read-only property returning `LearningMethod.RANDOM_TENSORIZED_SUM_PRODUCT_NETWORK_EXPECTATION_MAXIMIZATION`.

**Returns:** `LearningMethod` — The name of the method.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.name`
- Overridden by: `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByOnlineExpectationMaximization.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:559 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:943 (BenchmarkMethods.find)`

#### `RandomTensorizedSumProductNetworkByExpectationMaximization.settings`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L527-L530`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L527-L530) (4 LOC)

```python
def settings(self) -> list[ComputationSetting]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ComputationSetting]` — The settings the method can learn in, the one it is measured in first leading.

**Implementation Details:**
- Key calls: `ComputationSetting.host`, `ComputationSetting.grid`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.BenchmarkMethod.settings) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.settings`
- Overridden by: `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByOnlineExpectationMaximization.settings`
- Test references: `test/experiments_test/circuit_learning_test/test_methods.py:40 (test_expectation_maximization_learns_on_the_host_and_in_every_setting_of_the_grid)`

#### `RandomTensorizedSumProductNetworkByExpectationMaximization.learner`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L532-L539`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L532-L539) (8 LOC)

```python
def learner(self, *, root: Layer, setting: ComputationSetting) -> CircuitParameterLearning
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `root`: `Layer` — The root of the circuit placed as the setting says.
- `setting`: `ComputationSetting` — The setting that trains.

**Returns:** `CircuitParameterLearning` — The learner that trains the circuit in the setting.

**Implementation Details:**
- Key calls: `ExpectationMaximizationPhase(batches_per_update=self.batches_per_update, step_size=self.step_size, regularization=self.e`, `ExpectationMaximizationPhase`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `experiments.circuit_learning.methods.ParameterLearnerBuilder.learner`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:708 (HiddenChowLiuTreeByExpectationMaximization.learn)`

#### `RandomTensorizedSumProductNetworkByExpectationMaximization.learn`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L541-L575`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L541-L575) (35 LOC)

```python
def learn(self, *, dataset: BenchmarkDataset, setting: ComputationSetting, context: TrainingContext) -> LearnedCircuit
```

**Explanation:** Trains a RAT-SPN by expectation maximization, dispatching tensorized backends (JAX/PyTorch) to `super().learn` while handling the host NumPy setting specially. On host NumPy, converts the random layered circuit into a rustworkx `ProbabilisticCircuit` via `CircuitRepresentations`, runs full-batch `ExpectationMaximizationTraining` until `context.convergence`, converts the trained circuit back to `LayeredProbabilisticCircuit`, and places it in `setting`.

**Contract (Docstring):** Like `RandomTensorizedSumProductNetworkByMiniBatches.learn`, but in the
host setting on the rustworkx form of the circuit, all rows in one batch.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset, of which only the training and validation rows are read.
- `setting`: `ComputationSetting` — The setting to learn in, one of `settings`.
- `context`: `TrainingContext` — The limits of training.

**Returns:** `LearnedCircuit` — The learned circuit.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `LearnedCircuit`, `setting.placed`, `representations.convert`, `context.convergence.history_until_converged`, `ExpectationMaximizationTraining`, `MiniBatches`, `LearnableUnits.from_units`, `circuit.nodes`, `dataset.train[[variable.name for variable in circuit.variables]].to_numpy`, `self.random_circuit` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByMiniBatches.learn, experiments.circuit_learning.methods.BenchmarkMethod.learn) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByMiniBatches.learn`, `experiments.circuit_learning.methods.BenchmarkMethod.learn`
- Test references: `test/experiments_test/circuit_learning_test/test_methods.py:71 (test_tensorized_expectation_maximization_learns_what_the_host_one_learns)`, `test/experiments_test/circuit_learning_test/test_methods.py:77 (test_tensorized_expectation_maximization_learns_what_the_host_one_learns)`

### Class `RandomTensorizedSumProductNetworkByOnlineExpectationMaximization`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L579-L612`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L579-L612) | **Bases:** `RandomTensorizedSumProductNetworkByExpectationMaximization` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

A RAT-SPN trained by online expectation maximization, an update after every batch
with the step size of the experiments of Einsum Networks :cite:`peharz2020einsum`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `batches_per_update` | `int \| None` | `1` | An update after every batch. |
| `step_size` | `float` | `0.05` | The step size of the online expectation maximization of Einsum Networks. |

#### `RandomTensorizedSumProductNetworkByOnlineExpectationMaximization.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L598-L603`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L598-L603) (6 LOC)

```python
@property
def name(self) -> LearningMethod
```

**Explanation:** The online variant, see
`RandomTensorizedSumProductNetworkByExpectationMaximization.name`.

**Returns:** `LearningMethod` — The name of the method.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByExpectationMaximization.name`, `experiments.circuit_learning.methods.BenchmarkMethod.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:559 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:943 (BenchmarkMethods.find)`

#### `RandomTensorizedSumProductNetworkByOnlineExpectationMaximization.settings`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L605-L612`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L605-L612) (8 LOC)

```python
def settings(self) -> list[ComputationSetting]
```

**Explanation:** The tensorized settings alone, since the host learns all rows in one batch, see
`RandomTensorizedSumProductNetworkByExpectationMaximization.settings`.

**Returns:** `list[ComputationSetting]` — The settings the method can learn in, the one it is measured in first leading.

**Implementation Details:**
- Key calls: `ComputationSetting.grid`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.BenchmarkMethod.settings) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.circuit_learning.methods.RandomTensorizedSumProductNetworkByExpectationMaximization.settings`, `experiments.circuit_learning.methods.BenchmarkMethod.settings`
- Test references: `test/experiments_test/circuit_learning_test/test_methods.py:45 (test_expectation_maximization_learns_on_the_host_and_in_every_setting_of_the_grid)`

### Class `JointProbabilityTreeBaseline`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L616-L653`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L616-L653) | **Bases:** `BenchmarkMethod` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

A joint probability tree :cite:`nyga2023joint`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_samples_per_leaf` | `float` | `0.1` | The fraction of the training rows a leaf holds at least. |

#### `JointProbabilityTreeBaseline.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L627-L628`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L627-L628) (2 LOC)

```python
@property
def name(self) -> LearningMethod
```

**Explanation:** Read-only property returning `LearningMethod.JOINT_PROBABILITY_TREE`.

**Returns:** `LearningMethod` — The name of the method.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:559 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:943 (BenchmarkMethods.find)`

#### `JointProbabilityTreeBaseline.settings`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L630-L631`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L630-L631) (2 LOC)

```python
def settings(self) -> list[ComputationSetting]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ComputationSetting]` — The settings the method can learn in, the one it is measured in first leading.

**Implementation Details:**
- Key calls: `ComputationSetting.host`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.BenchmarkMethod.settings) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.settings`

#### `JointProbabilityTreeBaseline.learn`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L633-L653`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L633-L653) (21 LOC)

```python
def learn(self, *, dataset: BenchmarkDataset, setting: ComputationSetting, context: TrainingContext) -> LearnedCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset, of which only the training and validation rows are read.
- `setting`: `ComputationSetting` — The setting to learn in, one of `settings`.
- `context`: `TrainingContext` — The limits of training.

**Returns:** `LearnedCircuit` — The learned circuit.

**Implementation Details:**
- Key calls: `LearnedCircuit`, `setting.placed`, `CircuitRepresentations().convert`, `CircuitRepresentations`, `JointProbabilityTree(minimum_samples_per_leaf=self.minimum_samples_per_leaf).fit`, `JointProbabilityTree`, `infer_variables_from_dataframe`, `pd.concat`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.BenchmarkMethod.learn) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.learn`
- Test references: `test/experiments_test/circuit_learning_test/test_settings.py:49 (tree_circuit)`

### Class `HiddenChowLiuTreeByExpectationMaximization`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L657-L753`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L657-L753) | **Bases:** `BenchmarkMethod` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 7 test

One hidden Chow-Liu tree circuit :cite:`liu2021tractable` trained by mini-batch and
then full-batch expectation maximization, each phase until the training loss
converges.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `hidden_states` | `int` | `12` | The number of states of every latent variable. |
| `mutual_information` | `MutualInformationEstimator` | `field(default_factory=BinnedMutualInformation)` | The estimator of the mutual information the tree is spanned over. |
| `phases` | `list[ExpectationMaximizationPhase]` | `field(default_factory=lambda: [ExpectationMaximizationPhase.mini_batch(), ExpectationMaximizationPhase()])` | The phases of training, in order. |

#### `HiddenChowLiuTreeByExpectationMaximization.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L687-L688`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L687-L688) (2 LOC)

```python
@property
def name(self) -> LearningMethod
```

**Explanation:** Read-only property returning `LearningMethod.HIDDEN_CHOW_LIU_TREE`.

**Returns:** `LearningMethod` — The name of the method.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.name`
- Overridden by: `experiments.circuit_learning.methods.LatentVariableDistillationByExpectationMaximization.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:559 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:943 (BenchmarkMethods.find)`

#### `HiddenChowLiuTreeByExpectationMaximization.settings`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L690-L693`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L690-L693) (4 LOC)

```python
def settings(self) -> list[ComputationSetting]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ComputationSetting]` — The settings the method can learn in, the one it is measured in first leading.

**Implementation Details:**
- Key calls: `ComputationSetting.grid`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.BenchmarkMethod.settings) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.settings`
- Test references: `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:80 (test_hidden_chow_liu_tree_learns_in_every_jax_and_torch_setting)`, `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:95 (test_distilled_circuits_fine_tune_in_the_settings_of_hidden_chow_liu_trees)`, `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:94 (test_distilled_circuits_fine_tune_in_the_settings_of_hidden_chow_liu_trees)`

#### `HiddenChowLiuTreeByExpectationMaximization.learn`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L695-L728`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L695-L728) (34 LOC)

```python
def learn(self, *, dataset: BenchmarkDataset, setting: ComputationSetting, context: TrainingContext) -> LearnedCircuit
```

**Explanation:** Trains a Hidden Chow-Liu Tree (or Latent Variable Distillation subclass) circuit across sequential `self.phases` (by default mini-batch EM followed by full-batch EM). Builds the initial host circuit via `self.initial_circuit`, places it in `setting`, runs `context.train_until_converged` for each phase with memory-bounded step size, carries forward `circuit.root` between phases, and concatenates per-phase logs with `ConvergenceHistory.from_consecutive`.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset, of which only the training and validation rows are read.
- `setting`: `ComputationSetting` — The setting to learn in, one of `settings`.
- `context`: `TrainingContext` — The limits of training.

**Returns:** `LearnedCircuit` — The learned circuit.

**Implementation Details:**
- Key calls: `LearnedCircuit`, `ConvergenceHistory.from_consecutive`, `context.train_until_converged`, `phase.learner`, `min`, `len`, `context.rows_per_step`, `histories.append`, `setting.placed`, `self.initial_circuit` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.BenchmarkMethod.learn) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.learn`
- Test references: `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:108 (test_every_phase_trains_and_raises_the_training_log_likelihood)`, `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:131 (test_the_tree_is_spanned_over_the_mutual_information_of_the_method)`, `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:118 (test_fine_tuning_raises_the_training_log_likelihood_of_the_distilled_circuit)`

#### `HiddenChowLiuTreeByExpectationMaximization.structure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L730-L740`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L730-L740) (11 LOC)

```python
def structure(self, *, dataset: BenchmarkDataset) -> HiddenChowLiuTree
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset.

**Returns:** `HiddenChowLiuTree` — The hidden Chow-Liu tree over the variables of the dataset.

**Implementation Details:**
- Key calls: `HiddenChowLiuTree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:751 (HiddenChowLiuTreeByExpectationMaximization.initial_circuit)`, `experiments/src/experiments/circuit_learning/methods.py:791 (LatentVariableDistillationByExpectationMaximization.distillation)`

#### `HiddenChowLiuTreeByExpectationMaximization.initial_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L742-L753`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L742-L753) (12 LOC)

```python
def initial_circuit(self, *, dataset: BenchmarkDataset, setting: ComputationSetting) -> LayeredProbabilisticCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset, of which only the training rows are read.
- `setting`: `ComputationSetting` — The setting the circuit is trained in.

**Returns:** `LayeredProbabilisticCircuit` — The circuit the expectation maximization phases start from, with random initial numpy parameters.

**Implementation Details:**
- Key calls: `self.structure(dataset=dataset).build_circuit`, `self.structure`, `dataset.encoded`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `experiments.circuit_learning.methods.LatentVariableDistillationByExpectationMaximization.initial_circuit`
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:703 (HiddenChowLiuTreeByExpectationMaximization.learn)`
- Test references: `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:115 (test_fine_tuning_raises_the_training_log_likelihood_of_the_distilled_circuit)`

### Class `LatentVariableDistillationByExpectationMaximization`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L757-L805`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L757-L805) | **Bases:** `HiddenChowLiuTreeByExpectationMaximization` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 5 test

One hidden Chow-Liu tree circuit whose initial parameters are distilled from a
masked autoencoder :cite:`liu2023scaling`, then fine-tuned like
`HiddenChowLiuTreeByExpectationMaximization`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `autoencoder` | `MaskedAutoencoderTraining` | `field(default_factory=MaskedAutoencoderTraining)` | The autoencoder the latent states are distilled from, and its training. |

#### `LatentVariableDistillationByExpectationMaximization.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L774-L779`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L774-L779) (6 LOC)

```python
@property
def name(self) -> LearningMethod
```

**Explanation:** Read-only property returning `LearningMethod.LATENT_VARIABLE_DISTILLATION`.

**Returns:** `LearningMethod` — The name of latent variable distillation, see `HiddenChowLiuTreeByExpectationMaximization.name`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `experiments.circuit_learning.methods.HiddenChowLiuTreeByExpectationMaximization.name`, `experiments.circuit_learning.methods.BenchmarkMethod.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:559 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:943 (BenchmarkMethods.find)`

#### `LatentVariableDistillationByExpectationMaximization.distillation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L781-L794`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L781-L794) (14 LOC)

```python
def distillation(self, *, dataset: BenchmarkDataset, setting: ComputationSetting) -> LatentVariableDistillation
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset.
- `setting`: `ComputationSetting` — The setting the circuit is fine-tuned in.

**Returns:** `LatentVariableDistillation` — The distillation into the hidden Chow-Liu tree of the dataset, on the device of the setting.

**Implementation Details:**
- Key calls: `LatentVariableDistillation`, `self.structure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:803 (LatentVariableDistillationByExpectationMaximization.initial_circuit)`
- Test references: `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:137 (test_the_autoencoder_trains_on_the_device_of_the_setting)`

#### `LatentVariableDistillationByExpectationMaximization.initial_circuit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L796-L805`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L796-L805) (10 LOC)

```python
def initial_circuit(self, *, dataset: BenchmarkDataset, setting: ComputationSetting) -> LayeredProbabilisticCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset, of which only the training rows are read.
- `setting`: `ComputationSetting` — The setting the circuit is trained in.

**Returns:** `LayeredProbabilisticCircuit` — The circuit with initial numpy parameters counted from the distilled latent states, see `HiddenChowLiuTreeByExpectationMaximization.initial_circuit`.

**Implementation Details:**
- Key calls: `self.distillation(dataset=dataset, setting=setting).build_circuit`, `self.distillation`, `dataset.encoded`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.HiddenChowLiuTreeByExpectationMaximization.initial_circuit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.circuit_learning.methods.HiddenChowLiuTreeByExpectationMaximization.initial_circuit`
- Test references: `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:115 (test_fine_tuning_raises_the_training_log_likelihood_of_the_distilled_circuit)`

### Class `ValidationScore`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L809-L840`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L809-L840) | **Decorators:** `@dataclass(kw_only=True, order=True, frozen=True)` | **Class references:** 1 prod, 6 test

How well a candidate circuit fits the validation rows; a larger score fits better.

A circuit that gives more rows a positive likelihood scores higher, whatever their
log-likelihoods; among circuits with as many such rows, the higher mean scores
higher.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `possible_rows` | `int` | *(required)* | The number of rows with a positive likelihood. |
| `mean_log_likelihood_of_possible_rows` | `float` | *(required)* | The mean log-likelihood of the rows with a positive likelihood, `-inf` if none. |

#### `ValidationScore.from_log_likelihoods`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L829-L840`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L829-L840) (12 LOC)

```python
@classmethod
def from_log_likelihoods(cls, *, log_likelihoods: npt.NDArray[np.float64]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `log_likelihoods`: `npt.NDArray[np.float64]` — The log-likelihood of every validation row.

**Returns:** `Self` — The score of those log-likelihoods.

**Implementation Details:**
- Key calls: `cls`, `len`, `float`, `possible.mean`, `np.isfinite`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:905 (LearnSumProductNetworkByValidation.learn)`
- Test references: `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:105 (test_more_possible_validation_rows_beat_a_higher_mean)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:108 (test_more_possible_validation_rows_beat_a_higher_mean)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:119 (test_circuits_ruling_out_as_many_rows_are_compared_by_their_mean)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:122 (test_circuits_ruling_out_as_many_rows_are_compared_by_their_mean)`

### Class `LearnSumProductNetworkByValidation`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L844-L911`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L844-L911) | **Bases:** `BenchmarkMethod` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 4 test

The sum product network learning of :cite:`gens2013learning` with the cluster
penalty and the significance level of the G-test chosen from a grid by their
`ValidationScore`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cluster_penalties` | `tuple[float, ...]` | `(0.2, 0.4)` | The penalties per cluster and free parameter the grid search tries. |
| `significance_levels` | `tuple[float, ...]` | `(0.0015,)` | The p-values of the G-test the grid search tries. |
| `most_rows_clustered` | `int \| None` | `10000` | The most rows a clustering visits, see `HardIncrementalExpectationMaximization.most_rows_clustered`. |

#### `LearnSumProductNetworkByValidation.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L868-L869`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L868-L869) (2 LOC)

```python
@property
def name(self) -> LearningMethod
```

**Explanation:** Read-only property returning `LearningMethod.LEARN_SUM_PRODUCT_NETWORK`.

**Returns:** `LearningMethod` — The name of the method.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:559 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:943 (BenchmarkMethods.find)`

#### `LearnSumProductNetworkByValidation.settings`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L871-L872`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L871-L872) (2 LOC)

```python
def settings(self) -> list[ComputationSetting]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ComputationSetting]` — The settings the method can learn in, the one it is measured in first leading.

**Implementation Details:**
- Key calls: `ComputationSetting.host`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.BenchmarkMethod.settings) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.settings`

#### `LearnSumProductNetworkByValidation.candidates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L874-L888`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L874-L888) (15 LOC)

```python
def candidates(self, *, dataset: BenchmarkDataset) -> list[LearnSumProductNetwork]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset.

**Returns:** `list[LearnSumProductNetwork]` — One learner per point of the grid.

**Implementation Details:**
- Key calls: `list`, `learners.evaluate`, `EntityQueryLanguageGenerativeBackend`, `a(LearnSumProductNetwork)`, `a`, `variable_from`, `a(HardIncrementalExpectationMaximization)`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:901 (LearnSumProductNetworkByValidation.learn)`
- Test references: `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:45 (test_the_grid_has_one_learner_per_penalty_and_significance_level)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:81 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`

#### `LearnSumProductNetworkByValidation.learn`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L890-L911`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L890-L911) (22 LOC)

```python
def learn(self, *, dataset: BenchmarkDataset, setting: ComputationSetting, context: TrainingContext) -> LearnedCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `BenchmarkDataset` — The dataset, of which only the training and validation rows are read.
- `setting`: `ComputationSetting` — The setting to learn in, one of `settings`.
- `context`: `TrainingContext` — The limits of training.

**Returns:** `LearnedCircuit` — The learned circuit.

**Implementation Details:**
- Key calls: `LearnedCircuit`, `setting.placed`, `max`, `ValidationScore.from_log_likelihoods`, `ChunkedLogLikelihoodEvaluation(circuit=circuit).compute_log_likelihoods`, `ChunkedLogLikelihoodEvaluation`, `learner.build_circuit`, `self.candidates`, `dataset.encoded`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.methods.BenchmarkMethod.learn) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.circuit_learning.methods.BenchmarkMethod.learn`
- Test references: `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:84 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`

### Class `BenchmarkMethods`

**Source:** [`experiments/src/experiments/circuit_learning/methods.py:L918-L943`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L918-L943) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 8 test

Every method of the benchmark in its default configuration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `methods` | `list[BenchmarkMethod]` | `field(default_factory=lambda: [RandomTensorizedSumProductNetworkByGradientDescent(), RandomTensorizedSumProductNetworkByExpectationMaximization(), RandomTensorizedSumProductNetworkByOnlineExpectationMaximization(), JointProbabilityTreeBaseline(), HiddenChowLiuTreeByExpectationMaximization(), LatentVariableDistillationByExpectationMaximization(), LearnSumProductNetworkByValidation()])` | The methods. |

#### `BenchmarkMethods.find`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/methods.py:L938-L943`](../../../../../../experiments/src/experiments/circuit_learning/methods.py#L938-L943) (6 LOC)

```python
def find(self, *, name: LearningMethod) -> BenchmarkMethod
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `LearningMethod` — The name of a method.

**Returns:** `BenchmarkMethod` — The method of that name.

**Implementation Details:**
- Key calls: `next`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 4)
- Intra-package callers: `experiments/src/experiments/circuit_learning/records.py:88 (BenchmarkRun.training_run)`, `experiments/src/experiments/circuit_learning/runner.py:176 (RunExecution.execute)`, `experiments/src/experiments/circuit_learning/runner.py:339 (BenchmarkRunner.runs)`
- Test references: `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:71 (test_the_benchmark_lists_the_hidden_chow_liu_tree)`, `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:84 (test_the_benchmark_lists_latent_variable_distillation)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:61 (test_the_benchmark_lists_learn_sum_product_network)`, `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:36 (training_run)`
