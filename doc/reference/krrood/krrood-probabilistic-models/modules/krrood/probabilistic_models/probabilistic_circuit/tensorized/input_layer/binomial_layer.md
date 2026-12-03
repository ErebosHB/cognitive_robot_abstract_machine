[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py) (632 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 40 total functions/methods (40 active, 0 test-only, 0 unreferenced)

## Overview

Implements `BinomialLayer` and its constrained-support subclass `TruncatedBinomialLayer` for integer-valued binomial leaves parameterized by `number_of_trials`, `offset`, and trainable `success_probability` (projected onto `[0, 1]`). Evaluates PMF/CDF/simple-event probabilities and central moments via `gammaln` log binomial coefficients and Array-API log-success terms, draws vectorized samples via inverse-CDF search, and handles truncation/conditioning by restricting `allowed_successes` and renormalizing in log space.

> **Module docstring:** The tensorized input layers whose leaves are binomial and truncated binomial
distributions.

## Contents

- **Classes:** [`BinomialLayer`](#class-binomiallayer) (31 methods), [`TruncatedBinomialLayer`](#class-truncatedbinomiallayer) (9 methods)

## Classes

### Class `BinomialLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L59-L471`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L59-L471) | **Bases:** `UnivariateInputLayer` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 10 test

A layer of binomial distributions, every node over its own integer variable, see
`krrood.probabilistic_models.distributions.binomial.BinomialDistribution`.

The success probabilities are its parameters; everything else is structure.
Truncated or conditioned, it becomes a `TruncatedBinomialLayer`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_trials` | `NodeIntegers` | *(required)* | How many trials every node counts. |
| `success_probability` | `NodeValues` | *(required)* | The probability of each trial of every node to succeed. |
| `offset` | `NodeIntegers` | *(required)* | The value of no success of every node. |

#### `BinomialLayer.number_of_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L84-L85`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L84-L85) (2 LOC)

```python
@property
def number_of_nodes(self) -> int
```

**Explanation:** Read-only property returning `len(self.number_of_trials)`.

**Returns:** `int` — The number of nodes in this layer.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:89 (BinomialLayer.number_of_own_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:253 (BinomialLayer.entries_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:517 (TruncatedBinomialLayer.validate_own)`

#### `BinomialLayer.number_of_own_parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L88-L89`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L88-L89) (2 LOC)

```python
@property
def number_of_own_parameters(self) -> int
```

**Explanation:** Read-only property returning `self.number_of_nodes`.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:345 (test_the_success_probabilities_are_the_parameters)`

#### `BinomialLayer.parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L92-L93`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L92-L93) (2 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.success_probability]`.

**Returns:** `list[BackendArray]` — The parameter arrays, the only arrays an array backend may replace. All of them belong to one backend.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:229 (test_a_truncated_layer_keeps_the_success_probabilities_as_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:341 (test_the_success_probabilities_are_the_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:551 (test_a_jax_step_on_rows_learns_what_a_step_on_the_batch_of_those_rows_learns.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:670 (torch_parameters_after_training)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:898 (test_batches_split_across_devices_train_as_on_one_device)`

#### `BinomialLayer.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L95-L97`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L95-L97) (3 LOC)

```python
def copy_with_parameters(self, *, parameters: list[BackendArray]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays of one backend in the order and with the shapes of `parameters`.

**Returns:** `Self` — A copy of this part with these parameter arrays, sharing its structure.

**Implementation Details:**
- Key calls: `dataclasses.replace`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:354 (test_the_gradient_of_the_log_likelihood_is_that_of_the_binomial)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:368 (test_the_gradient_of_the_log_likelihood_is_that_of_the_binomial.log_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:391 (test_a_success_probability_outside_of_zero_and_one_is_refused)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:273 (binomial_layer_case)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:941 (test_training_a_jax_circuit_on_mini_batches_raises_the_log_likelihood)` (+1 more)

#### `BinomialLayer.projected_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L99-L107`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L99-L107) (9 LOC)

```python
def projected_parameters(self, *, parameters: list[BackendArray]) -> list[BackendArray]
```

**Explanation:** Like `Layer.projected_parameters`, bringing every success probability back
into [0, 1].

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order and with the shapes of `parameters`, for instance after a step of gradient descent.

**Returns:** `list[BackendArray]` — The closest arrays that are valid parameters of this layer, the arrays themselves for a layer whose parameters are not constrained.

**Implementation Details:**
- Key calls: `self.namespace.clip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.projected_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:263 (Layer.projected_circuit_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:120 (DiscreteLayer.projected_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:383 (test_projected_success_probabilities_are_probabilities)`

#### `BinomialLayer.validate_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L109-L125`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L109-L125) (17 LOC)

```python
def validate_own(self) -> None
```

**Explanation:** Implementation defined in source.

**Returns:** `None`

**Implementation Details:**
- Key calls: `outside.any`, `SuccessProbabilityOutsideUnitIntervalError`, `success_probability[outside].tolist`, `self.host_copy`, `ShapeMismatchError`
- Raises: `ShapeMismatchError` (If the nodes do not each have a number of trials, a success probability and an offset.); `SuccessProbabilityOutsideUnitIntervalError` (If a success probability is not within [0, 1].); `UnsortedNodeVariablesError` (If the nodes are not sorted by variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.validate_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:516 (TruncatedBinomialLayer.validate_own)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:393 (test_a_success_probability_outside_of_zero_and_one_is_refused)`

#### `BinomialLayer.successes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L130-L135`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L130-L135) (6 LOC)

```python
@property
def successes(self) -> NodeIntegers
```

**Explanation:** Read-only property returning `np.arange(int(self.number_of_trials.max(initial=0)) + 1)`.

**Returns:** `NodeIntegers` — Every number of successes up to the largest number of trials of any node, shape (#numbers,).

**Implementation Details:**
- Key calls: `np.arange`, `int`, `self.number_of_trials.max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:143 (BinomialLayer.values_of_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:150 (BinomialLayer.possible_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:158 (BinomialLayer.log_coefficients_of_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:175 (BinomialLayer.log_probabilities_of_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:273 (BinomialLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:295 (BinomialLayer.cumulative_distribution_of_nodes)` (+2 more)

#### `BinomialLayer.values_of_successes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L138-L143`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L138-L143) (6 LOC)

```python
@property
def values_of_successes(self) -> NodeStateValues
```

**Explanation:** Read-only property returning `self.offset[:, None] + self.successes[None, :]`.

**Returns:** `NodeStateValues` — The value every node takes at every number of `successes`, shape (#nodes, #numbers).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:223 (BinomialLayer.selected_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:335 (BinomialLayer.moment_of_nodes_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:555 (TruncatedBinomialLayer.node_distribution)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:577 (TruncatedBinomialLayer.from_distributions)`

#### `BinomialLayer.possible_successes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L145-L150`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L145-L150) (6 LOC)

```python
def possible_successes(self) -> NodeStateMask
```

**Explanation:** Implementation defined in source.

**Returns:** `NodeStateMask` — The numbers of `successes` every node can have, shape (#nodes, #numbers).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.possible_successes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:391 (BinomialLayer.log_truncated_to_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:526 (TruncatedBinomialLayer.possible_successes)`

#### `BinomialLayer.log_coefficients_of_successes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L152-L168`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L152-L168) (17 LOC)

```python
def log_coefficients_of_successes(self) -> NodeStateValues
```

**Explanation:** Implementation defined in source.

**Returns:** `NodeStateValues` — The logarithm of the binomial coefficient of every number of `successes` for every node, `-inf` above its number of trials.

**Implementation Details:**
- Key calls: `self.backend_array`, `np.where`, `gammaln`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:176 (BinomialLayer.log_probabilities_of_successes)`

#### `BinomialLayer.log_probabilities_of_successes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L170-L181`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L170-L181) (12 LOC)

```python
def log_probabilities_of_successes(self) -> NodeStateValues
```

**Explanation:** Implementation defined in source.

**Returns:** `NodeStateValues` — The log-probability of every number of `successes` under every node, `-inf` where it is not possible, shape (#nodes, #numbers).

**Implementation Details:**
- Key calls: `self.log_coefficients_of_successes`, `self.log_success_terms`, `self.backend_array`, `np.maximum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.log_probabilities_of_successes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:277 (BinomialLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:291 (BinomialLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:322 (BinomialLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:337 (BinomialLayer.moment_of_nodes_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:350 (BinomialLayer.sample_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:384 (BinomialLayer.log_truncated_to_successes)` (+1 more)

#### `BinomialLayer.log_success_terms`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L183-L206`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L183-L206) (24 LOC)

```python
def log_success_terms(self, *, successes: BackendArray, failures: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `successes`: `BackendArray` — Numbers of successes, one row per node or broadcast to it.
- `failures`: `BackendArray` — The numbers of failures that go with them.

**Returns:** `BackendArray` — The log-probability of these successes and failures in one order under every node, zero for none of either even where its probability is.

**Implementation Details:**
- Key calls: `namespace.where`, `namespace.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:176 (BinomialLayer.log_probabilities_of_successes)`

#### `BinomialLayer.backend_array`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L208-L215`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L208-L215) (8 LOC)

```python
def backend_array(self, *, values: np.ndarray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `np.ndarray` — Numbers on the host.

**Returns:** `BackendArray` — The numbers as floats in an array of the backend of the parameters.

**Implementation Details:**
- Key calls: `self.namespace.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:160 (BinomialLayer.log_coefficients_of_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:178 (BinomialLayer.log_probabilities_of_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:177 (BinomialLayer.log_probabilities_of_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:235 (BinomialLayer.successes_of_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:335 (BinomialLayer.moment_of_nodes_own)`

#### `BinomialLayer.selected_successes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L217-L227`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L217-L227) (11 LOC)

```python
def selected_successes(self, *, assignment: AbstractCompositeSet) -> NodeStateMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `assignment`: `AbstractCompositeSet` — The assignment of the variable of this layer.

**Returns:** `NodeStateMask` — The numbers of `successes` at which every node takes a value of the assignment.

**Implementation Details:**
- Key calls: `np.isin`, `np.unique(values).tolist`, `np.unique`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:318 (BinomialLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:373 (BinomialLayer.log_truncated_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:398 (BinomialLayer.log_conditional_of_value)`

#### `BinomialLayer.successes_of_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L229-L235`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L229-L235) (7 LOC)

```python
def successes_of_column(self, *, values: SampleColumn) -> SampleNodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `SampleColumn` — Values of the variable of this layer, shape (#events,).

**Returns:** `SampleNodeValues` — The number of successes every node needs for every value, shape (#events, #nodes).

**Implementation Details:**
- Key calls: `self.float_column`, `self.backend_array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:270 (BinomialLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:288 (BinomialLayer.cumulative_distribution_of_nodes)`

#### `BinomialLayer.entries_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L237-L261`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L237-L261) (25 LOC)

```python
def entries_of_nodes(self, *, table: NodeStateValues, successes: SampleNodeValues) -> SampleNodeValues
```

**Explanation:** Performs backend-portable 2D element gathering from a `(number_of_nodes, max_successes + 1)` `table` at per-event, per-node `successes` indices. Resolves the backend's default indexing dtype via `__array_namespace_info__`, computes flat offsets `successes + node_index * table.shape[1]`, gathers via `namespace.take`, and reshapes back to `successes.shape`.

**Parameters:**
- `table`: `NodeStateValues` — One value per node and number of `successes`.
- `successes`: `SampleNodeValues` — Whole numbers of successes per event and node, within the `successes`.

**Returns:** `SampleNodeValues` — The value of the table at the node and the number of successes of every entry, shape (#events, #nodes).

**Implementation Details:**
- Key calls: `namespace.reshape`, `namespace.take`, `namespace.astype`, `namespace.arange`, `namespace.__array_namespace_info__().default_dtypes`, `namespace.__array_namespace_info__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:276 (BinomialLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:293 (BinomialLayer.cumulative_distribution_of_nodes)`

#### `BinomialLayer.log_likelihood_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L266-L280`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L266-L280) (15 LOC)

```python
@memoized
def log_likelihood_of_nodes(self, *, events: SampleArray, cache: QueryCache | None=None) -> SampleNodeValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes`):** Calculate the log-likelihood of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `SampleNodeValues` — The log-likelihoods with shape (#events, #nodes).

**Implementation Details:**
- Key calls: `namespace.where`, `self.entries_of_nodes`, `self.log_probabilities_of_successes`, `len`, `namespace.floor`, `self.successes_of_column`, `self.column_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 12)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:120 (test_log_likelihoods_are_those_of_the_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:273 (test_conditioning_on_a_value_keeps_only_that_value)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:303 (test_a_layer_of_truncated_distributions_holds_them)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:369 (test_the_gradient_of_the_log_likelihood_is_that_of_the_binomial.log_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:400 (test_log_likelihood_of_nodes_on_every_backend)` (+7 more)

#### `BinomialLayer.cumulative_distribution_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L283-L297`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L283-L297) (15 LOC)

```python
@memoized
def cumulative_distribution_of_nodes(self, *, events: SampleArray, cache: QueryCache | None=None) -> SampleNodeValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`):** Calculate the cumulative distribution function of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `SampleNodeValues` — The values with shape (#events, #nodes).

**Implementation Details:**
- Key calls: `namespace.where`, `self.entries_of_nodes`, `namespace.clip`, `float`, `len`, `namespace.cumulative_sum`, `namespace.exp`, `self.log_probabilities_of_successes`, `namespace.floor`, `self.successes_of_column` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:136 (test_cumulative_distribution_is_that_of_the_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:417 (test_cumulative_distribution_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:414 (test_cumulative_distribution_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:486 (test_cumulative_distribution_of_nodes_compiles_with_jax)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:490 (test_cumulative_distribution_of_nodes_compiles_with_jax)`

#### `BinomialLayer.probability_of_simple_event_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L300-L326`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L300-L326) (27 LOC)

```python
@memoized
def probability_of_simple_event_of_nodes(self, *, event: SimpleEvent, variables: SortedSet, cache: QueryCache | None=None) -> NodeValues
```

**Explanation:** Evaluates the probability of a `SimpleEvent` for every node of a `BinomialLayer` (or `TruncatedBinomialLayer`, memoized). Splits folded multi-variable layers by variable group; for single-variable layers masks `exp(log_probabilities_of_successes())` with `selected_successes(assignment=event[var])` on `self.device` and sums across the success axis.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`):** Calculate the probability of a simple event for every node of this layer.

**Parameters:**
- `event`: `SimpleEvent` — The simple event.
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `NodeValues` — The probabilities with shape (#nodes,).

**Implementation Details:**
- Key calls: `namespace.sum`, `namespace.where`, `namespace.asarray`, `namespace.exp`, `self.log_probabilities_of_successes`, `self.selected_successes`, `namespace.concat`, `group.probability_of_simple_event_of_nodes`, `self.groups_of_one_variable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:147 (test_probability_of_an_event_is_that_of_the_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:436 (test_probability_of_simple_event_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:433 (test_probability_of_simple_event_of_nodes_on_every_backend)`

#### `BinomialLayer.moment_of_nodes_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L328-L340`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L328-L340) (13 LOC)

```python
def moment_of_nodes_own(self, *, order: int, center: float, variable: Variable) -> NodeValues
```

**Explanation:** Like `UnivariateInputLayer.moment_of_nodes_own`, as the expectation of the
centered values under the probabilities of the successes of every node.

**Parameters:**
- `order`: `int` — The order of the moment.
- `center`: `float` — The center of the moment.
- `variable`: `Variable` — The variable of this layer.

**Returns:** `NodeValues` — The moments with shape (#nodes,).

**Implementation Details:**
- Key calls: `self.namespace.sum`, `self.namespace.exp`, `self.log_probabilities_of_successes`, `self.backend_array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.moment_of_nodes_own`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:191 (MultivariateGaussianLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1047 (test_uniform_moment_is_the_difference_of_the_antiderivative)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1124 (test_samples_of_every_node_have_the_mean_of_the_node)`

#### `BinomialLayer.sample_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L342-L356`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L342-L356) (15 LOC)

```python
def sample_of_nodes(self, *, nodes: NodeIndices, variables: SortedSet) -> SampleColumn
```

**Explanation:** Like `UnivariateInputLayer.sample_of_nodes`, drawing the number of
successes of every entry from the probabilities of its node, all nodes at once.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each sample from.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `SampleColumn` — The samples with shape (#entries of `nodes`,).

**Implementation Details:**
- Key calls: `(self.offset[nodes] + successes).astype`, `np.minimum`, `(cumulative < drawn).sum`, `len`, `np.random.random`, `np.cumsum`, `np.exp`, `self.host_copy`, `self.log_probabilities_of_successes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:179 (test_samples_of_a_node_lie_in_its_support)`

#### `BinomialLayer.type_of_truncated_layer`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L360-L363`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L360-L363) (4 LOC)

```python
def type_of_truncated_layer(self, *, assignment: AbstractCompositeSet, singleton_allowed: bool) -> type[Layer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `assignment`: `AbstractCompositeSet` — The assignment of the variable of this layer.
- `singleton_allowed`: `bool` — Whether singletons are allowed.

**Returns:** `type[Layer]` — The type of the layer `log_truncated_of_assignment` returns for that assignment.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.type_of_truncated_layer) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.type_of_truncated_layer`

#### `BinomialLayer.log_truncated_of_assignment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L365-L374`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L365-L374) (10 LOC)

```python
def log_truncated_of_assignment(self, *, assignment: AbstractCompositeSet, variable: Variable, singleton_allowed: bool) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_truncated_of_assignment`):** Truncate every node of a layer over one variable to the assignment of its
variable at once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `assignment`: `AbstractCompositeSet` — The assignment of the variable of this layer.
- `variable`: `Variable` — The variable of this layer.
- `singleton_allowed`: `bool` — Whether singletons are allowed.

**Returns:** `LayerWithLogProbabilities` — The truncated layer, with as many nodes as this one, and the log- probabilities of its nodes.

**Implementation Details:**
- Key calls: `self.log_truncated_to_successes`, `self.selected_successes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 9)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_truncated_of_assignment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:439 (UnivariateInputLayer.log_truncated_of_simple_event)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:201 (test_a_truncated_layer_holds_the_truncated_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:226 (test_a_truncated_layer_keeps_the_success_probabilities_as_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:240 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:243 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:319 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)` (+4 more)

#### `BinomialLayer.log_truncated_to_successes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L376-L394`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L376-L394) (19 LOC)

```python
def log_truncated_to_successes(self, *, selected: NodeStateMask) -> LayerWithLogProbabilities
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `selected`: `NodeStateMask` — The numbers of `successes` to keep for every node.

**Returns:** `LayerWithLogProbabilities` — The nodes restricted to these numbers of successes and renormalized, and the log-probability of these numbers under every node.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `TruncatedBinomialLayer.from_binomial_layer`, `self.possible_successes`, `np.errstate`, `np.log`, `np.where(selected, probabilities, 0.0).sum`, `np.where`, `np.exp`, `self.host_copy`, `self.log_probabilities_of_successes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:372 (BinomialLayer.log_truncated_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:397 (BinomialLayer.log_conditional_of_value)`

#### `BinomialLayer.log_conditional_of_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L396-L399`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L396-L399) (4 LOC)

```python
def log_conditional_of_value(self, *, value: Any) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_conditional_of_value`):** Condition every node of a layer over one variable on a value of its variable at
once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `value`: `Any` — The value.

**Returns:** `LayerWithLogProbabilities` — The conditioned layer, with as many nodes as this one, and the log- likelihoods of the value under its nodes.

**Implementation Details:**
- Key calls: `self.log_truncated_to_successes`, `self.selected_successes`, `singleton`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_conditional_of_value`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:518 (UnivariateInputLayer.log_conditional_of_point)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:261 (test_conditioning_on_a_value_keeps_only_that_value)`

#### `BinomialLayer.apply_translation_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L401-L407`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L401-L407) (7 LOC)

```python
def apply_translation_own(self, *, translation: VariableValues) -> None
```

**Explanation:** Moves the `offset` of every node by the translation of its variable.

**Parameters:**
- `translation`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.offset`
- Key calls: `self.node_variable_values(values=translation).astype`, `self.node_variable_values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_translation_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_translation_own`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:405 (test_a_translation_moves_the_offsets)`

#### `BinomialLayer.node_distribution`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L411-L419`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L411-L419) (9 LOC)

```python
def node_distribution(self, *, index: int, variable: Variable) -> BinomialDistribution
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`):** Materialize one node of this layer as a univariate distribution.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `index`: `int` — The index of the node.
- `variable`: `Variable` — The variable of the node.

**Returns:** `BinomialDistribution` — The distribution of that node.

**Implementation Details:**
- Key calls: `BinomialDistribution`, `int`, `float`, `self.host_copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.node_distribution`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:553 (TruncatedBinomialLayer.node_distribution)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:268 (test_conditioning_on_a_value_keeps_only_that_value)`

#### `BinomialLayer.from_distributions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L422-L438`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L422-L438) (17 LOC)

```python
@classmethod
def from_distributions(cls, *, variable_index: int, distributions: list[BinomialDistribution]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`):** Create a layer from a list of distributions of the type of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variable_index`: `int` — The index of the variable of the distributions.
- `distributions`: `list[BinomialDistribution]` — The distributions.

**Returns:** `Self` — The layer, every node over that variable.

**Implementation Details:**
- Key calls: `cls`, `np.full`, `len`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.from_distributions`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:574 (TruncatedBinomialLayer.from_distributions)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:76 (layer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:354 (test_the_gradient_of_the_log_likelihood_is_that_of_the_binomial)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:288 (binomial_case)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:814 (test_a_circuit_with_a_layer_that_copies_from_the_host_takes_its_steps_one_by_one)`

#### `BinomialLayer.select_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L440-L447`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L440-L447) (8 LOC)

```python
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes`):** Create a layer that only holds the nodes selected by a mask.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `mask`: `NodeMask` — A boolean mask over the nodes of this layer.

**Returns:** `Self` — The reduced layer.

**Implementation Details:**
- Key calls: `dataclasses.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.select_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:594 (TruncatedBinomialLayer.select_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:325 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:324 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)`

#### `BinomialLayer.concatenate`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L450-L461`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L450-L461) (12 LOC)

```python
@classmethod
def concatenate(cls, *, layers: list[Self]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`):** Join layers of this type over the same variables into one layer, the nodes of
`layers[k]` as one contiguous block.

Only layers that were truncated from the same layer are concatenated, which is
why the parameters that all nodes share may be taken from the first one.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `layers`: `list[Self]` — The layers to join.

**Returns:** `Self` — The joined layer.

**Implementation Details:**
- Key calls: `dataclasses.replace`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.concatenate`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:608 (TruncatedBinomialLayer.concatenate)`

#### `BinomialLayer.has_equal_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L463-L471`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L463-L471) (9 LOC)

```python
def has_equal_parameters(self, *, other: Self) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — A layer that `concatenate` may join with this one.

**Returns:** `bool` — Whether every node of both layers has the same parameters.

**Implementation Details:**
- Key calls: `np.array_equal`, `self.host_copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.has_equal_parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:630 (TruncatedBinomialLayer.has_equal_parameters)`

### Class `TruncatedBinomialLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L478-L632`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L478-L632) | **Bases:** `BinomialLayer` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 7 test

A layer of binomial distributions, every node over its own integer variable and
restricted to its
`allowed_successes` and renormalized, see
`krrood.probabilistic_models.distributions.binomial.TruncatedBinomialDistribution`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `allowed_successes` | `NodeStateMask` | *(required)* | The numbers of `successes` every node is restricted to. |

#### `TruncatedBinomialLayer.from_binomial_layer`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L492-L507`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L492-L507) (16 LOC)

```python
@classmethod
def from_binomial_layer(cls, *, layer: BinomialLayer, allowed_successes: NodeStateMask) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `BinomialLayer` — The layer whose nodes to truncate.
- `allowed_successes`: `NodeStateMask` — The numbers of successes every node is restricted to.

**Returns:** `Self` — The nodes of the layer restricted to these numbers of successes, with copies of its arrays on the host.

**Implementation Details:**
- Key calls: `cls`, `layer.node_variables.copy`, `layer.number_of_trials.copy`, `layer.host_copy(layer.success_probability).copy`, `layer.host_copy`, `layer.offset.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:390 (BinomialLayer.log_truncated_to_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:578 (TruncatedBinomialLayer.from_distributions)`

#### `TruncatedBinomialLayer.validate_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L509-L519`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L509-L519) (11 LOC)

```python
def validate_own(self) -> None
```

**Explanation:** Like `BinomialLayer.validate_own`, and also:

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `ShapeMismatchError`, `len`, `super().validate_own`, `super`
- Raises: `ShapeMismatchError` (If the nodes do not each have a flag per number of successes.); `SuccessProbabilityOutsideUnitIntervalError` (If a success probability is not within [0, 1].)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.validate_own, krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.validate_own, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:393 (test_a_success_probability_outside_of_zero_and_one_is_refused)`

#### `TruncatedBinomialLayer.possible_successes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L521-L526`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L521-L526) (6 LOC)

```python
def possible_successes(self) -> NodeStateMask
```

**Explanation:** Like `BinomialLayer.possible_successes`, only the
`allowed_successes`.

**Returns:** `NodeStateMask` — The numbers of `successes` every node can have, shape (#nodes, #numbers).

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().possible_successes`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.possible_successes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:555 (TruncatedBinomialLayer.node_distribution)`

#### `TruncatedBinomialLayer.log_probabilities_of_successes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L528-L544`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L528-L544) (17 LOC)

```python
def log_probabilities_of_successes(self) -> NodeStateValues
```

**Explanation:** Like `BinomialLayer.log_probabilities_of_successes`, restricted to the
`allowed_successes` and renormalized.

**Returns:** `NodeStateValues` — The log-probability of every number of `successes` under every node, `-inf` where it is not possible, shape (#nodes, #numbers).

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `namespace.where`, `namespace.log`, `namespace.sum`, `namespace.exp`, `namespace.max`, `namespace.asarray`, `super().log_probabilities_of_successes`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.log_probabilities_of_successes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.log_probabilities_of_successes`

#### `TruncatedBinomialLayer.node_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L546-L564`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L546-L564) (19 LOC)

```python
def node_distribution(self, *, index: int, variable: Variable) -> TruncatedBinomialDistribution
```

**Explanation:** Like `BinomialLayer.node_distribution`, restricted to the values the node
allows.

**Parameters:**
- `index`: `int` — The index of the node.
- `variable`: `Variable` — The variable of the node.

**Returns:** `TruncatedBinomialDistribution` — The distribution of that node.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `TruncatedBinomialDistribution`, `values.tolist`, `singleton`, `self.possible_successes`, `Interval`, `super().node_distribution`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.node_distribution, krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.node_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:268 (test_conditioning_on_a_value_keeps_only_that_value)`

#### `TruncatedBinomialLayer.from_distributions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L567-L587`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L567-L587) (21 LOC)

```python
@classmethod
def from_distributions(cls, *, variable_index: int, distributions: list[TruncatedBinomialDistribution]) -> Self
```

**Explanation:** Like `BinomialLayer.from_distributions`, restricting every node to the
allowed values of its distribution.

**Parameters:**
- `variable_index`: `int` — The index of the variable of the distributions.
- `distributions`: `list[TruncatedBinomialDistribution]` — The distributions.

**Returns:** `Self` — The layer, every node over that variable.

**Implementation Details:**
- Key calls: `cls.from_binomial_layer`, `np.array([[value in distribution.allowed_values for value in row] for distribution, row in zip(distributions, values.tol`, `np.array`, `zip`, `values.tolist`, `BinomialLayer.from_distributions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.from_distributions`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:238 (LeavesToInputLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:308 (MultivariateLeavesToLayerConverter.convert)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:292 (test_a_layer_of_truncated_distributions_holds_them)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:311 (truncated_binomial_case)`

#### `TruncatedBinomialLayer.select_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L589-L600`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L589-L600) (12 LOC)

```python
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation:** Like `BinomialLayer.select_nodes`, keeping the allowed successes of the
selected nodes.

**Parameters:**
- `mask`: `NodeMask` — A boolean mask over the nodes of this layer.

**Returns:** `Self` — The reduced layer.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `dataclasses.replace`, `len`, `super().select_nodes`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.select_nodes, krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.select_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:325 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:324 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)`

#### `TruncatedBinomialLayer.concatenate`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L603-L623`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L603-L623) (21 LOC)

```python
@classmethod
def concatenate(cls, *, layers: list[Self]) -> Self
```

**Explanation:** Like `BinomialLayer.concatenate`, joining the allowed successes of the
layers too.

**Parameters:**
- `layers`: `list[Self]` — The layers to join.

**Returns:** `Self` — The joined layer.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `dataclasses.replace`, `np.concatenate`, `np.pad`, `len`, `super().concatenate`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.concatenate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.concatenate`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:327 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)`

#### `TruncatedBinomialLayer.has_equal_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:L625-L632`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py#L625-L632) (8 LOC)

```python
def has_equal_parameters(self, *, other: Self) -> bool
```

**Explanation:** Like `BinomialLayer.has_equal_parameters`, comparing the allowed successes
too.

**Parameters:**
- `other`: `Self` — A layer that `concatenate` may join with this one.

**Returns:** `bool` — Whether every node of both layers has the same parameters.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().has_equal_parameters`, `super`, `np.array_equal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.has_equal_parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters`
