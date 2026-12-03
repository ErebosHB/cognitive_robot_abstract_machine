[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../README.md)

# Module `krrood.probabilistic_models.jax_log_likelihood`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py) (65 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Provides `CompiledLogLikelihood`, a lightweight wrapper around a JAX-backed `LayeredProbabilisticCircuit` that caches a `jax.jit`-compiled forward evaluation (`log_likelihood_under_parameters`) per input event shape. Actively used by `experiments/circuit_learning/evaluation.py` for fast chunked log-likelihood scoring.

> **Module docstring:** The log-likelihood of a layered circuit with jax parameters, compiled by `jax.jit`
into one program for every shape of events.

## Contents

- **Classes:** [`CompiledLogLikelihood`](#class-compiledloglikelihood) (3 methods)

## Classes

### Class `CompiledLogLikelihood`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py:L26-L65`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py#L26-L65) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

`LayeredProbabilisticCircuit.log_likelihood` of a circuit with jax parameters,
compiled once for every shape of events and reused for every later call.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit` | `LayeredProbabilisticCircuit` | *(required)* | The circuit, with jax parameters. |

#### `CompiledLogLikelihood.compiled`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py:L38-L42`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py#L38-L42) (5 LOC)

```python
@cached_property
def compiled(self) -> Callable[..., jax.Array]
```

**Explanation:** `log_likelihood_under_parameters`, compiled.

**Returns:** `Callable[..., jax.Array]` — Returns `jax.jit(self.log_likelihood_under_parameters)`.

**Implementation Details:**
- Key calls: `jax.jit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 21, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py:62 (CompiledLogLikelihood.log_likelihood)`
- Test references: `test/coraplex_test/test_plan/test_plan_statechart.py:277 (GiskardRecordingTheGoal.compile)`, `test/coraplex_test/test_plan/test_plan_statechart.py:280 (GiskardRecordingTheGoal.execute)`, `test/coraplex_test/test_plan/test_plan_statechart.py:282 (GiskardRecordingTheGoal.execute)`, `test/coraplex_test/test_plan/test_plan_statechart.py:458 (GiskardTickingTheGoalUntilItEnded.compile)`, `test/coraplex_test/test_plan/test_plan_statechart.py:462 (GiskardTickingTheGoalUntilItEnded.execute)` (+1 more)

#### `CompiledLogLikelihood.log_likelihood_under_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py:L44-L55`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py#L44-L55) (12 LOC)

```python
def log_likelihood_under_parameters(self, *, parameters: list[jax.Array], encoded_events: jax.Array) -> jax.Array
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[jax.Array]` — Arrays in the order and with the shapes of the circuit's `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.circuit_parameters`.
- `encoded_events`: `jax.Array` — Events encoded as the circuit encodes them.

**Returns:** `jax.Array` — The log-likelihood of every event under the circuit with these parameters.

**Implementation Details:**
- Key calls: `root.log_likelihood_of_nodes`, `self.circuit.root.copy_with_circuit_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py:42 (CompiledLogLikelihood.compiled)`

#### `CompiledLogLikelihood.log_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py:L57-L65`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py#L57-L65) (9 LOC)

```python
def log_likelihood(self, *, encoded_events: SampleArray) -> jax.Array
```

**Explanation:** Evaluates the log-likelihood of pre-encoded `encoded_events` under a JAX-backed `LayeredProbabilisticCircuit` by passing `self.circuit.root.circuit_parameters` and `encoded_events` into the cached `jax.jit`-compiled `self.compiled` function. Actively used by `experiments/circuit_learning/evaluation.py` for chunked circuit evaluation.

**Parameters:**
- `encoded_events`: `SampleArray` — Events encoded as the circuit encodes them.

**Returns:** `jax.Array` — The log-likelihood of every event under the circuit.

**Implementation Details:**
- Key calls: `self.compiled`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `experiments/src/experiments/circuit_learning/evaluation.py:87 (ChunkedLogLikelihoodEvaluation.compute_chunk_log_likelihoods)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_jax_log_likelihood.py:35 (test_compiled_log_likelihood_is_the_log_likelihood_of_the_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_jax_log_likelihood.py:29 (test_compiled_log_likelihood_is_the_log_likelihood_of_the_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_jax_log_likelihood.py:59 (test_compiled_log_likelihood_of_a_second_shape_of_events)`, `test/krrood_probabilistic_models_test/test_tensorized/test_jax_log_likelihood.py:55 (test_compiled_log_likelihood_of_a_second_shape_of_events)`, `test/krrood_probabilistic_models_test/test_tensorized/test_jax_log_likelihood.py:52 (test_compiled_log_likelihood_of_a_second_shape_of_events)`
