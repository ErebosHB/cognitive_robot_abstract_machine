[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.circuit_learning.settings`

- **Source:** [`experiments/src/experiments/circuit_learning/settings.py`](../../../../../../experiments/src/experiments/circuit_learning/settings.py) (242 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 4 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Encapsulates the computational axes (`ArrayLibrary`, `FloatingPointType`, `EdgeRepresentation`) into immutable `ComputationSetting` configurations. Provides `reference()` (JAX GPU float32 block edges), `host()` (NumPy CPU float64 sparse edges), EQL-generated Cartesian `grid()` enumeration, and `placed()`/`asarray()` helpers that fold circuits, convert edge matrix representations (`SparseEdgeMatrix`, `DenseEdgeMatrix`, `BlockEdgeMatrix`), and transfer parameters to the target Array API namespace and device.

> **Module docstring:** The settings a circuit is trained and queried in: the array library, the device, the
floating point type and the storage of the edges.

## Contents

- **Classes:** [`ArrayLibrary`](#class-arraylibrary) (0 methods), [`FloatingPointType`](#class-floatingpointtype) (0 methods), [`EdgeRepresentation`](#class-edgerepresentation) (0 methods), [`ComputationSetting`](#class-computationsetting) (11 methods)

## Classes

### Class `ArrayLibrary`

**Source:** [`experiments/src/experiments/circuit_learning/settings.py:L41-L48`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L41-L48) | **Bases:** `StrEnum` | **Class references:** 24 prod, 16 test

The array library a circuit computes with.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FloatingPointType`

**Source:** [`experiments/src/experiments/circuit_learning/settings.py:L51-L57`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L51-L57) | **Bases:** `StrEnum` | **Class references:** 7 prod, 8 test

The floating point type of a circuit's parameters and computations.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EdgeRepresentation`

**Source:** [`experiments/src/experiments/circuit_learning/settings.py:L60-L78`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L60-L78) | **Bases:** `StrEnum` | **Class references:** 8 prod, 12 test

How the edges of a layered circuit's sum and product layers are stored.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ComputationSetting`

**Source:** [`experiments/src/experiments/circuit_learning/settings.py:L85-L242`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L85-L242) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 42 prod, 29 test

One combination of array library, device, floating point type and edge storage.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `array_library` | `ArrayLibrary` | *(required)* | The array library. |
| `device` | `Device` | *(required)* | The device. |
| `floating_point_type` | `FloatingPointType` | *(required)* | The floating point type. |
| `edge_representation` | `EdgeRepresentation` | *(required)* | The storage of the edges. |

#### `ComputationSetting.reference`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L111-L122`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L111-L122) (12 LOC)

```python
@classmethod
def reference(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The setting every method that trains on the GPU is measured in first, with block edges, which jax compiles fast and which grow with the edges of a folded circuit rather than with the square of its nodes.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/settings.py:156 (ComputationSetting.grid)`
- Test references: `test/experiments_test/circuit_learning_test/test_runner.py:83 (test_run_without_a_share_fails)`

#### `ComputationSetting.host`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L125-L134`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L125-L134) (10 LOC)

```python
@classmethod
def host(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The setting of methods that learn on the host with numpy alone.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 9)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:282 (QueryMeasurement.run)`, `experiments/src/experiments/circuit_learning/methods.py:528 (RandomTensorizedSumProductNetworkByExpectationMaximization.settings)`, `experiments/src/experiments/circuit_learning/methods.py:631 (JointProbabilityTreeBaseline.settings)`, `experiments/src/experiments/circuit_learning/methods.py:872 (LearnSumProductNetworkByValidation.settings)`, `experiments/src/experiments/circuit_learning/runner.py:335 (BenchmarkRunner.runs)`
- Test references: `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:76 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`, `test/experiments_test/circuit_learning_test/test_methods.py:41 (test_expectation_maximization_learns_on_the_host_and_in_every_setting_of_the_grid)`, `test/experiments_test/circuit_learning_test/test_methods.py:78 (test_tensorized_expectation_maximization_learns_what_the_host_one_learns)`, `test/experiments_test/circuit_learning_test/test_settings.py:52 (tree_circuit)`, `test/experiments_test/circuit_learning_test/test_settings.py:80 (test_placing_keeps_the_likelihood)` (+4 more)

#### `ComputationSetting.grid`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L137-L157`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L137-L157) (21 LOC)

```python
@classmethod
def grid(cls, *, array_libraries: tuple[ArrayLibrary, ...], devices: tuple[Device, ...]=tuple(Device)) -> list[Self]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `array_libraries`: `tuple[ArrayLibrary, ...]` — The array libraries of the grid.
- `devices`: `tuple[Device, ...]` = `tuple(Device)` — The devices of the grid.

**Returns:** `list[Self]` — Every setting of these libraries and devices, the reference first.

**Implementation Details:**
- Key calls: `sorted`, `settings.evaluate`, `EntityQueryLanguageGenerativeBackend`, `cls.reference`, `a(cls)`, `a`, `variable_from`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:470 (RandomTensorizedSumProductNetworkByGradientDescent.settings)`, `experiments/src/experiments/circuit_learning/methods.py:528 (RandomTensorizedSumProductNetworkByExpectationMaximization.settings)`, `experiments/src/experiments/circuit_learning/methods.py:610 (RandomTensorizedSumProductNetworkByOnlineExpectationMaximization.settings)`, `experiments/src/experiments/circuit_learning/methods.py:691 (HiddenChowLiuTreeByExpectationMaximization.settings)`, `experiments/src/experiments/circuit_learning/runner.py:326 (BenchmarkRunner.runs)`, `experiments/src/experiments/circuit_learning/runner.py:322 (BenchmarkRunner.runs)`
- Test references: `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:81 (test_hidden_chow_liu_tree_learns_in_every_jax_and_torch_setting)`, `test/experiments_test/circuit_learning_test/test_methods.py:36 (test_expectation_maximization_learns_on_the_host_and_in_every_setting_of_the_grid)`

#### `ComputationSetting.key`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L160-L172`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L160-L172) (13 LOC)

```python
@property
def key(self) -> str
```

**Explanation:** Read-only property returning `'-'.join((value.value for value in (self.array_library, self.device, self.floating_point_type, self.edge_representation)))`.

**Returns:** `str` — A name of the setting usable in file names.

**Implementation Details:**
- Key calls: `'-'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/records.py:76 (BenchmarkRun.key)`
- Test references: `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:84 (test_every_training_run_has_a_file_named_after_it)`

#### `ComputationSetting.uses_graphics_processor`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L175-L179`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L175-L179) (5 LOC)

```python
@property
def uses_graphics_processor(self) -> bool
```

**Explanation:** Read-only property returning `self.device is Device.GRAPHICS_PROCESSOR`.

**Returns:** `bool` — Whether the setting computes on the GPU.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:116 (TrainingMeasurement.run)`, `experiments/src/experiments/circuit_learning/methods.py:184 (TrainingContext.device_memory)`
- Test references: `test/experiments_test/circuit_learning_test/test_runner.py:72 (test_runs_without_graphics_processor_stay_on_processor_cores)`

#### `ComputationSetting.namespace`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L182-L190`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L182-L190) (9 LOC)

```python
@property
def namespace(self) -> ModuleType
```

**Explanation:** Implementation defined in source.

**Returns:** `ModuleType` — The Array API namespace of the array library.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/settings.py:209 (ComputationSetting.dtype)`, `experiments/src/experiments/circuit_learning/settings.py:210 (ComputationSetting.dtype)`, `experiments/src/experiments/circuit_learning/settings.py:234 (ComputationSetting.placed)`, `experiments/src/experiments/circuit_learning/settings.py:242 (ComputationSetting.asarray)`

#### `ComputationSetting.device_object`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L193-L201`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L193-L201) (9 LOC)

```python
@property
def device_object(self) -> Any
```

**Explanation:** Computes and returns the `device_object` value via `torch.device, TorchDeviceType.from_device, jax.devices`.

**Returns:** `Any` — The device as the array library names it.

**Implementation Details:**
- Key calls: `torch.device`, `TorchDeviceType.from_device`, `jax.devices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/settings.py:234 (ComputationSetting.placed)`, `experiments/src/experiments/circuit_learning/settings.py:242 (ComputationSetting.asarray)`

#### `ComputationSetting.dtype`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L204-L210`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L204-L210) (7 LOC)

```python
@property
def dtype(self) -> Any
```

**Explanation:** Implementation defined in source.

**Returns:** `Any` — The floating point type as the array library names it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/settings.py:234 (ComputationSetting.placed)`, `experiments/src/experiments/circuit_learning/settings.py:242 (ComputationSetting.asarray)`

#### `ComputationSetting.edge_matrix_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L213-L221`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L213-L221) (9 LOC)

```python
@property
def edge_matrix_type(self) -> type[EdgeMatrix]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[EdgeMatrix]` — The type of edge matrix of the edge storage.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/settings.py:232 (ComputationSetting.placed)`

#### `ComputationSetting.placed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L223-L235`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L223-L235) (13 LOC)

```python
def placed(self, *, circuit: LayeredProbabilisticCircuit) -> LayeredProbabilisticCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `circuit`: `LayeredProbabilisticCircuit` — A circuit with host parameters.

**Returns:** `LayeredProbabilisticCircuit` — A folded copy of the circuit with its edges and parameters stored as this setting says.

**Implementation Details:**
- Key calls: `host.to_namespace`, `host.store_edges_as`, `circuit.to_namespace(np).folded`, `circuit.to_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 1, tests: 3)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:278 (QueryMeasurement.run)`, `experiments/src/experiments/circuit_learning/measurements.py:310 (QueryMeasurement.likelihood_speed)`, `experiments/src/experiments/circuit_learning/methods.py:425 (RandomTensorizedSumProductNetworkByMiniBatches.learn)`, `experiments/src/experiments/circuit_learning/methods.py:571 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:647 (JointProbabilityTreeBaseline.learn)`, `experiments/src/experiments/circuit_learning/methods.py:704 (HiddenChowLiuTreeByExpectationMaximization.learn)` (+1 more)
- Test references: `test/experiments_test/circuit_learning_test/test_settings.py:80 (test_placing_keeps_the_likelihood)`, `test/experiments_test/circuit_learning_test/test_settings.py:98 (test_block_edges_are_stored_as_block_edge_matrices)`, `test/experiments_test/circuit_learning_test/test_training_context.py:76 (context_fitting_rows)`

#### `ComputationSetting.asarray`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/settings.py:L237-L242`](../../../../../../experiments/src/experiments/circuit_learning/settings.py#L237-L242) (6 LOC)

```python
def asarray(self, *, rows: np.ndarray) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `np.ndarray` — Rows on the host.

**Returns:** `Any` — The rows as an array of this setting.

**Implementation Details:**
- Key calls: `self.namespace.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/circuit_learning/methods.py:240 (TrainingContext.train_until_converged)`
- Test references: `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:94 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`, `test/experiments_test/circuit_learning_test/test_methods.py:75 (test_tensorized_expectation_maximization_learns_what_the_host_one_learns)`, `test/experiments_test/circuit_learning_test/test_training_context.py:78 (context_fitting_rows)`
