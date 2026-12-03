[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py) (359 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 23 total functions/methods (22 active, 0 test-only, 1 unreferenced)

## Overview

Defines `ContinuousLayerWithDensity` and `ContinuousLayerWithConstrainedSupport`, providing shared structural query logic for univariate continuous density layers (Gaussian, truncated Gaussian, uniform). Handles composite-interval truncation via `SumLayer.mixture_of_pieces`, singleton/point conditioning into `DiracDeltaLayer`, support-boundary inclusion testing (`included_condition`, fast-pathed for homogeneous open/closed bounds), and closed/open interval intersection under `log_truncated_of_non_singleton_interval`.

> **Module docstring:** Input layers over continuous variables whose distributions have a density, possibly on a
constrained support.

## Contents

- **Classes:** [`ContinuousLayerWithDensity`](#class-continuouslayerwithdensity) (6 methods), [`ContinuousLayerWithConstrainedSupport`](#class-continuouslayerwithconstrainedsupport) (17 methods)

## Classes

### Class `ContinuousLayerWithDensity`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L47-L136`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L47-L136) | **Bases:** `AbstractContinuousLayer`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 3 prod, 0 test

Abstract base class for the input layers of continuous distributions that have a
density.

A node of such a layer truncated to a composite interval becomes a mixture of its
truncations to the simple intervals, and a node conditioned on a value or truncated
to a singleton becomes a Dirac delta.

#### `ContinuousLayerWithDensity.log_truncated_of_non_singleton_interval`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L58-L67`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L58-L67) (10 LOC)

```python
@abstractmethod
def log_truncated_of_non_singleton_interval(self, interval: SimpleInterval) -> LayerWithLogProbabilities
```

**Explanation:** Truncate every node of this layer to a simple interval that is not a singleton.

**Parameters:**
- `interval`: `SimpleInterval` — The simple interval.

**Returns:** `LayerWithLogProbabilities` — The truncated layer and the log-probabilities of its nodes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.log_truncated_of_non_singleton_interval`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:118 (ContinuousLayerWithDensity.log_truncated_of_simple_interval)`

#### `ContinuousLayerWithDensity.type_of_layer_truncated_to_interval`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L69-L77`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L69-L77) (9 LOC)

```python
def type_of_layer_truncated_to_interval(self, interval: SimpleInterval) -> type[Layer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `interval`: `SimpleInterval` — A simple interval that is not a singleton.

**Returns:** `type[Layer]` — The type of the layer `log_truncated_of_non_singleton_interval` returns for that interval.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.type_of_layer_truncated_to_interval`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:89 (ContinuousLayerWithDensity.type_of_truncated_layer)`

#### `ContinuousLayerWithDensity.type_of_truncated_layer`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L79-L89`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L79-L89) (11 LOC)

```python
def type_of_truncated_layer(self, *, assignment: Interval, singleton_allowed: bool) -> type[Layer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `assignment`: `Interval` — The assignment of the variable of this layer.
- `singleton_allowed`: `bool` — Whether singletons are allowed.

**Returns:** `type[Layer]` — The type of the layer `log_truncated_of_assignment` returns for that assignment.

**Implementation Details:**
- Key calls: `self.type_of_layer_truncated_to_interval`, `interval.is_singleton`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.type_of_truncated_layer) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.type_of_truncated_layer`

#### `ContinuousLayerWithDensity.log_truncated_of_assignment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L91-L104`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L91-L104) (14 LOC)

```python
def log_truncated_of_assignment(self, *, assignment: Interval, variable: Variable, singleton_allowed: bool) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_truncated_of_assignment`):** Truncate every node of a layer over one variable to the assignment of its
variable at once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `assignment`: `Interval` — The assignment of the variable of this layer.
- `variable`: `Variable` — The variable of this layer.
- `singleton_allowed`: `bool` — Whether singletons are allowed.

**Returns:** `LayerWithLogProbabilities` — The truncated layer, with as many nodes as this one, and the log- probabilities of its nodes.

**Implementation Details:**
- Key calls: `SumLayer.mixture_of_pieces`, `len`, `LayerWithLogProbabilities`, `copy.deepcopy`, `np.full`, `self.log_truncated_of_simple_interval`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 17)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_truncated_of_assignment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:439 (UnivariateInputLayer.log_truncated_of_simple_event)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:201 (test_a_truncated_layer_holds_the_truncated_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:226 (test_a_truncated_layer_keeps_the_success_probabilities_as_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:240 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:243 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:319 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)` (+12 more)

#### `ContinuousLayerWithDensity.log_truncated_of_simple_interval`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L106-L127`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L106-L127) (22 LOC)

```python
def log_truncated_of_simple_interval(self, interval: SimpleInterval, singleton_allowed: bool) -> LayerWithLogProbabilities
```

**Explanation:** Truncate every node of this layer to a simple interval.

**Parameters:**
- `interval`: `SimpleInterval` — The simple interval.
- `singleton_allowed`: `bool` — Whether a singleton interval truncates to a Dirac delta rather than to an impossible node.

**Returns:** `LayerWithLogProbabilities` — The truncated layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `DiracDeltaLayer`, `self.node_variables.copy`, `np.full`, `float`, `np.ones`, `self.log_likelihood_of_nodes_from_column`, `np.array`, `interval.is_singleton`, `self.log_truncated_of_non_singleton_interval`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:95 (ContinuousLayerWithDensity.log_truncated_of_assignment)`

#### `ContinuousLayerWithDensity.log_conditional_of_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L129-L136`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L129-L136) (8 LOC)

```python
def log_conditional_of_value(self, *, value: float) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_conditional_of_value`):** Condition every node of a layer over one variable on a value of its variable at
once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `value`: `float` — The value.

**Returns:** `LayerWithLogProbabilities` — The conditioned layer, with as many nodes as this one, and the log- likelihoods of the value under its nodes.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `DiracDeltaLayer`, `self.node_variables.copy`, `np.full`, `float`, `np.exp`, `self.log_likelihood_of_nodes_from_column`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_conditional_of_value`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:518 (UnivariateInputLayer.log_conditional_of_point)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:261 (test_conditioning_on_a_value_keeps_only_that_value)`

### Class `ContinuousLayerWithConstrainedSupport`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L140-L359`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L140-L359) | **Bases:** `ContinuousLayerWithDensity`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 6 prod, 0 test

Abstract base class for continuous input layers whose nodes have a constrained
support.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interval` | `NodeIntervals` | *(required)* | The lower and upper bound of the support of every node, shape (#nodes, 2). |
| `bounds` | `NodeIntervalBounds` | *(required)* | Whether the lower and upper bound of every node are open or closed, as `krrood.random_events.interval.Bound` values of shape (#nodes, 2). |

#### `ContinuousLayerWithConstrainedSupport.parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L158-L159`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L158-L159) (2 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.interval]`.

**Returns:** `list[BackendArray]` — The parameter arrays, the only arrays an array backend may replace. All of them belong to one backend.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.parameters`

#### `ContinuousLayerWithConstrainedSupport.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L161-L163`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L161-L163) (3 LOC)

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
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_parameters`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.copy_with_parameters`

#### `ContinuousLayerWithConstrainedSupport.lower`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L166-L170`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L166-L170) (5 LOC)

```python
@property
def lower(self) -> NodeValues
```

**Explanation:** Read-only property returning `self.interval[:, 0]`.

**Returns:** `NodeValues` — The lower bounds of the supports of the nodes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (16 sites) (cross-pkg: 0, intra-pkg: 16, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:239 (ContinuousLayerWithConstrainedSupport.included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:238 (ContinuousLayerWithConstrainedSupport.included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:234 (ContinuousLayerWithConstrainedSupport.included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:232 (ContinuousLayerWithConstrainedSupport.included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:295 (ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:293 (ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval)` (+10 more)

#### `ContinuousLayerWithConstrainedSupport.upper`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L173-L177`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L173-L177) (5 LOC)

```python
@property
def upper(self) -> NodeValues
```

**Explanation:** Read-only property returning `self.interval[:, 1]`.

**Returns:** `NodeValues` — The upper bounds of the supports of the nodes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:251 (ContinuousLayerWithConstrainedSupport.included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:250 (ContinuousLayerWithConstrainedSupport.included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:246 (ContinuousLayerWithConstrainedSupport.included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:244 (ContinuousLayerWithConstrainedSupport.included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:301 (ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:298 (ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval)` (+7 more)

#### `ContinuousLayerWithConstrainedSupport.left_closed`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L180-L184`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L180-L184) (5 LOC)

```python
@property
def left_closed(self) -> NodeMask
```

**Explanation:** Read-only property returning `self.bounds[:, 0] == int(Bound.CLOSED)`.

**Returns:** `NodeMask` — Whether the lower bound of every node is included.

**Implementation Details:**
- Key calls: `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:230 (ContinuousLayerWithConstrainedSupport.included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:419 (TruncatedGaussianLayer.cumulative_distribution_of_nodes_from_column)`

#### `ContinuousLayerWithConstrainedSupport.right_closed`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L187-L191`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L187-L191) (5 LOC)

```python
@property
def right_closed(self) -> NodeMask
```

**Explanation:** Read-only property returning `self.bounds[:, 1] == int(Bound.CLOSED)`.

**Returns:** `NodeMask` — Whether the upper bound of every node is included.

**Implementation Details:**
- Key calls: `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:242 (ContinuousLayerWithConstrainedSupport.included_condition)`

#### `ContinuousLayerWithConstrainedSupport.number_of_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L194-L195`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L194-L195) (2 LOC)

```python
@property
def number_of_nodes(self) -> int
```

**Explanation:** Read-only property returning `len(self.interval)`.

**Returns:** `int` — The number of nodes in this layer.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:384 (TruncatedGaussianLayer.number_of_own_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:35 (UniformLayer.number_of_own_parameters)`

#### `ContinuousLayerWithConstrainedSupport.simple_interval_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L197-L207`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L197-L207) (11 LOC)

```python
def simple_interval_of(self, index: int) -> SimpleInterval
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `index`: `int` — The index of a node.

**Returns:** `SimpleInterval` — The support of that node as simple interval.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`, `float`, `Bound`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:453 (TruncatedGaussianLayer.node_distribution)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:90 (UniformLayer.node_distribution)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:471 (test_uniform_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:694 (test_gaussian_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:815 (test_truncated_gaussian_layer_agrees_with_the_scalar_truncation)`

#### `ContinuousLayerWithConstrainedSupport.validate_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L209-L216`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L209-L216) (8 LOC)

```python
def validate_own(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `ShapeMismatchError`, `super().validate_own`, `super`
- Raises: `ShapeMismatchError` (If there are not bounds for every interval, in addition to what `Layer.validate_own` raises.); `UnsortedNodeVariablesError` (If the nodes are not sorted by variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.validate_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:369 (TruncatedGaussianLayer.validate_own)`

#### `ContinuousLayerWithConstrainedSupport.included_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L218-L254`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L218-L254) (37 LOC)

```python
def included_condition(self, values: SampleColumn) -> SampleNodeMask
```

**Explanation:** Evaluates a boolean `(#events, #nodes)` mask indicating whether each event value lies within each node's open/closed support interval. Optimizes homogeneous layers on the host by branching directly to `<=` or `<` when all bounds share open/closed status, falling back to element-wise `namespace.where` only when open and closed bounds are mixed across nodes.

**Contract (Docstring):** Check whether values lie inside the support of every node.

**Parameters:**
- `values`: `SampleColumn` — The values with shape (#events,).

**Returns:** `SampleNodeMask` — A boolean array of shape (#events, #nodes).

**Implementation Details:**
- Key calls: `right_closed.all`, `right_closed.any`, `self.namespace.where`, `self.namespace.asarray`, `left_closed.all`, `left_closed.any`, `self.float_column`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:412 (TruncatedGaussianLayer.log_likelihood_of_nodes_from_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:48 (UniformLayer.log_likelihood_of_nodes_from_column)`

#### `ContinuousLayerWithConstrainedSupport.with_supports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L256-L265`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L256-L265) (10 LOC)

```python
def with_supports(self, interval: NodeIntervals, bounds: NodeIntervalBounds) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `interval`: `NodeIntervals` — The new lower and upper bound of every node.
- `bounds`: `NodeIntervalBounds` — The new kind of every bound.

**Returns:** `Self` — A layer whose nodes have these supports and the other parameters of the nodes of this layer.

**Implementation Details:**
- Key calls: `dataclasses.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:319 (ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval)`

#### `ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L267-L321`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L267-L321) (55 LOC)

```python
def log_truncated_of_non_singleton_interval(self, interval: SimpleInterval) -> LayerWithLogProbabilities
```

**Explanation:** Truncates every node of a constrained-support continuous layer to a non-singleton `SimpleInterval`. Computes per-node interval mass `CDF(upper) - CDF(lower)`, resolves tighter intersection bounds (taking `np.maximum` of open/closed `Bound` flags when endpoints coincide, since `Bound.OPEN > Bound.CLOSED`), preserves original parameters on impossible nodes so later pruning can drop them, and returns `LayerWithLogProbabilities(self.with_supports(...), log_probabilities)`.

**Contract (Docstring):** Truncate every node to a simple interval.

A node keeps its shape on the intersection of its support and the interval.

**Parameters:**
- `interval`: `SimpleInterval` — The simple interval, which is not a singleton.

**Returns:** `LayerWithLogProbabilities` — The layer over the intersections and the log-probability of the interval under every node.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `self.with_supports`, `np.where`, `np.log`, `np.stack`, `np.maximum`, `np.minimum`, `self.cumulative_distribution_of_nodes_from_column`, `np.array`, `int` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithDensity.log_truncated_of_non_singleton_interval) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithDensity.log_truncated_of_non_singleton_interval`

#### `ContinuousLayerWithConstrainedSupport.select_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L323-L330`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L323-L330) (8 LOC)

```python
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation:** Keep the supports of the selected nodes, see
`UnivariateInputLayer.select_nodes`.

**Parameters:**
- `mask`: `NodeMask` — A boolean mask over the nodes of this layer.

**Returns:** `Self` — The reduced layer.

**Implementation Details:**
- Key calls: `self.__class__`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.select_nodes`

#### `ContinuousLayerWithConstrainedSupport.concatenate`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L333-L338`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L333-L338) (6 LOC)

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
- Key calls: `cls`, `np.concatenate`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.concatenate`

#### `ContinuousLayerWithConstrainedSupport.has_equal_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L340-L343`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L340-L343) (4 LOC)

```python
def has_equal_parameters(self, *, other: Self) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — A layer that `concatenate` may join with this one.

**Returns:** `bool` — Whether every node of both layers has the same parameters.

**Implementation Details:**
- Key calls: `np.array_equal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.has_equal_parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:378 (TruncatedGaussianLayer.has_equal_parameters)`

#### `ContinuousLayerWithConstrainedSupport.apply_translation_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L345-L351`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L345-L351) (7 LOC)

```python
def apply_translation_own(self, *, translation: VariableValues) -> None
```

**Explanation:** Translate the supports of the nodes, see `Layer.apply_translation_own`.

**Parameters:**
- `translation`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.interval`
- Key calls: `self.node_variable_values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_translation_own`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.apply_translation_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:514 (TruncatedGaussianLayer.apply_translation_own)`

#### `ContinuousLayerWithConstrainedSupport.apply_scaling_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L353-L359`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py#L353-L359) (7 LOC)

```python
def apply_scaling_own(self, *, scaling: VariableValues) -> None
```

**Explanation:** Scale the supports of the nodes, see `Layer.apply_scaling_own`.

**Parameters:**
- `scaling`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.interval`
- Key calls: `self.node_variable_values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_scaling_own`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.apply_scaling_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:522 (TruncatedGaussianLayer.apply_scaling_own)`
