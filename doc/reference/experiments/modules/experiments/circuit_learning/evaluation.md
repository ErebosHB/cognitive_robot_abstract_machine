[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.circuit_learning.evaluation`

- **Source:** [`experiments/src/experiments/circuit_learning/evaluation.py`](../../../../../../experiments/src/experiments/circuit_learning/evaluation.py) (90 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements bounded-memory chunked log-likelihood evaluation (`ChunkedLogLikelihoodEvaluation`) for `LayeredProbabilisticCircuit` models across NumPy, PyTorch, and JAX backends. For JAX circuits, caches a `CompiledLogLikelihood` instance and edge-pads the final chunk to `chunk_rows` so a single XLA executable is reused without recompilation.

> **Module docstring:** The log-likelihood of many rows, computed in chunks so that its memory stays bounded.

## Contents

- **Classes:** [`ChunkedLogLikelihoodEvaluation`](#class-chunkedloglikelihoodevaluation) (3 methods)

## Classes

### Class `ChunkedLogLikelihoodEvaluation`

**Source:** [`experiments/src/experiments/circuit_learning/evaluation.py:L28-L90`](../../../../../../experiments/src/experiments/circuit_learning/evaluation.py#L28-L90) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Computes the log-likelihood of many rows in chunks, in the setting of the circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit` | `LayeredProbabilisticCircuit` | *(required)* | The circuit, of any backend. |
| `chunk_rows` | `int` | `4096` | The number of rows evaluated at once. |

#### `ChunkedLogLikelihoodEvaluation.compiled_log_likelihood`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/evaluation.py:L44-L51`](../../../../../../experiments/src/experiments/circuit_learning/evaluation.py#L44-L51) (8 LOC)

```python
@cached_property
def compiled_log_likelihood(self) -> CompiledLogLikelihood | None
```

**Explanation:** The compiled log-likelihood of a circuit with jax parameters, `None` for any
other backend.

**Returns:** `CompiledLogLikelihood | None`

**Implementation Details:**
- Key calls: `CompiledLogLikelihood`, `is_jax_array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/evaluation.py:76 (ChunkedLogLikelihoodEvaluation.compute_chunk_log_likelihoods)`, `experiments/src/experiments/circuit_learning/evaluation.py:87 (ChunkedLogLikelihoodEvaluation.compute_chunk_log_likelihoods)`

#### `ChunkedLogLikelihoodEvaluation.compute_log_likelihoods`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/evaluation.py:L53-L65`](../../../../../../experiments/src/experiments/circuit_learning/evaluation.py#L53-L65) (13 LOC)

```python
def compute_log_likelihoods(self, *, rows: np.ndarray) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `np.ndarray` — Rows whose symbolic values are hashes of domain elements.

**Returns:** `np.ndarray` — The log-likelihood of every row, on the host.

**Implementation Details:**
- Key calls: `np.concatenate`, `self.compute_chunk_log_likelihoods`, `range`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:121 (TrainingMeasurement.run)`, `experiments/src/experiments/circuit_learning/measurements.py:124 (TrainingMeasurement.run)`, `experiments/src/experiments/circuit_learning/methods.py:906 (LearnSumProductNetworkByValidation.learn)`
- Test references: `test/experiments_test/circuit_learning_test/test_log_likelihood_evaluation.py:37 (test_chunked_log_likelihoods_of_a_jax_circuit_are_those_of_its_host_circuit)`

#### `ChunkedLogLikelihoodEvaluation.compute_chunk_log_likelihoods`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/evaluation.py:L67-L90`](../../../../../../experiments/src/experiments/circuit_learning/evaluation.py#L67-L90) (24 LOC)

```python
def compute_chunk_log_likelihoods(self, *, chunk: np.ndarray) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `chunk`: `np.ndarray` — At most `chunk_rows` rows.

**Returns:** `np.ndarray` — Their log-likelihoods, on the host. A circuit with jax parameters computes them with `compiled_log_likelihood`, on the chunk padded to `chunk_rows` rows so that every chunk reuses one compiled program.

**Implementation Details:**
- Key calls: `np.asarray`, `len`, `self.compiled_log_likelihood.log_likelihood`, `jax.device_put`, `padded.astype`, `device`, `np.pad`, `array_namespace(parameter).asarray`, `array_namespace`, `HasParameterArrays.host_copy` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/evaluation.py:60 (ChunkedLogLikelihoodEvaluation.compute_log_likelihoods)`, `experiments/src/experiments/circuit_learning/measurements.py:317 (QueryMeasurement.likelihood_speed)`
