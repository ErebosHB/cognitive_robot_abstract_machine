[Master Index](../../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py) (504 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 35 total functions/methods (35 active, 0 test-only, 0 unreferenced)

## Overview

Defines `AbstractMultivariateGaussianLayer` (`LeafLayer`), the shared base for multi-variable continuous Gaussian input layers storing sorted `scope`, `mean`, and `CovarianceArray`. Provides Cartesian-product hyperrectangle extraction (`hyperrectangles_of`), multi-box truncation into `SumLayer.mixture_of_pieces`, batched multi-event truncation, point conditioning (factoring observed variables into `DiracDeltaLayer` nodes via `ProductLayer.node_wise_product_of`), variable remapping with scope reordering, and affine translation/scaling.

> **Module docstring:** The base of input layers whose nodes are each a Gaussian over several continuous
variables.

## Contents

- **Classes:** [`AbstractMultivariateGaussianLayer`](#class-abstractmultivariategaussianlayer) (35 methods)

## Classes

### Class `AbstractMultivariateGaussianLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L72-L504`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L72-L504) | **Bases:** `LeafLayer`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 8 prod, 0 test

Abstract base class for the input layers of Gaussians over several continuous
variables at once.

Every node is a Gaussian over the same variables, and its mean and covariance are
laid out in the order of those variables in the circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scope` | `VariableIndices` | *(required)* | The sorted indices of the variables of every node. |
| `mean` | `NodeScopeValues` | *(required)* | The mean of every node. |
| `covariance` | `CovarianceArray` | *(required)* | The covariance matrix of every node. |

#### `AbstractMultivariateGaussianLayer.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L97-L98`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L97-L98) (2 LOC)

```python
@property
def variables(self) -> VariableIndices
```

**Explanation:** Read-only property returning `self.scope`.

**Returns:** `VariableIndices` — The sorted indices of the variables in the scope of this layer.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.variables`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:140 (UnivariateInputLayerToLeavesConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:165 (MultivariateGaussianLayerToLeavesConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:174 (LayeredCircuitToRustworkxCircuitConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:148 (AbstractMultivariateGaussianLayer.scope_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:340 (AbstractMultivariateGaussianLayer.log_truncated_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:352 (AbstractMultivariateGaussianLayer.can_truncate_in_one_batch)` (+2 more)

#### `AbstractMultivariateGaussianLayer.number_of_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L101-L102`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L101-L102) (2 LOC)

```python
@property
def number_of_nodes(self) -> int
```

**Explanation:** Read-only property returning `len(self.mean)`.

**Returns:** `int` — The number of nodes in this layer.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (26 sites) (cross-pkg: 0, intra-pkg: 26, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:114 (AbstractMultivariateGaussianLayer.number_of_own_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:119 (AbstractMultivariateGaussianLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:118 (AbstractMultivariateGaussianLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:120 (AbstractMultivariateGaussianLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:212 (AbstractMultivariateGaussianLayer.node_distributions)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:304 (AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangles)` (+20 more)

#### `AbstractMultivariateGaussianLayer.number_of_scope_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L105-L109`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L105-L109) (5 LOC)

```python
@property
def number_of_scope_variables(self) -> int
```

**Explanation:** Read-only property returning `len(self.scope)`.

**Returns:** `int` — How many variables every node is over.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:113 (AbstractMultivariateGaussianLayer.number_of_own_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:117 (AbstractMultivariateGaussianLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:406 (AbstractMultivariateGaussianLayer.log_conditional_of_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:463 (AbstractMultivariateGaussianLayer.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:171 (MultivariateGaussianLayer.log_mode_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:200 (MultivariateGaussianLayer.samples_of_nodes)` (+3 more)

#### `AbstractMultivariateGaussianLayer.number_of_own_parameters`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L112-L114`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L112-L114) (3 LOC)

```python
@property
def number_of_own_parameters(self) -> int
```

**Explanation:** Read-only property returning `self.number_of_nodes * (dimension + dimension * (dimension + 1) // 2)`.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.number_of_own_parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:99 (TruncatedMultivariateGaussianLayer.number_of_own_parameters)`

#### `AbstractMultivariateGaussianLayer.validate_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L116-L122`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L116-L122) (7 LOC)

```python
def validate_own(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`):** Check the shapes of the parameters stored in this layer alone.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `ShapeMismatchError`
- Raises: `ShapeMismatchError` (If a shape is inconsistent.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.validate_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:104 (TruncatedMultivariateGaussianLayer.validate_own)`

#### `AbstractMultivariateGaussianLayer.values_of_scope`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L124-L129`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L124-L129) (6 LOC)

```python
def values_of_scope(self, events: SampleArray) -> SampleScopeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).

**Returns:** `SampleScopeValues` — The columns of the variables of this layer.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:117 (MultivariateGaussianLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:123 (MultivariateGaussianLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:223 (TruncatedMultivariateGaussianLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:236 (TruncatedMultivariateGaussianLayer.cumulative_distribution_of_nodes)`

#### `AbstractMultivariateGaussianLayer.scope_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L131-L136`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L131-L136) (6 LOC)

```python
def scope_variables(self, variables: SortedSet) -> list[Variable]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `list[Variable]` — The variables of this layer.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:175 (AbstractMultivariateGaussianLayer.hyperrectangles_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:189 (AbstractMultivariateGaussianLayer.untruncated_distribution)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:389 (AbstractMultivariateGaussianLayer.log_conditional_of_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:159 (MultivariateGaussianLayer.log_mode_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:121 (TruncatedMultivariateGaussianLayer.node_distribution)`

#### `AbstractMultivariateGaussianLayer.scope_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L139-L149`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L139-L149) (11 LOC)

```python
@staticmethod
def scope_of(variables: SortedSet, distribution: MultivariateGaussianDistribution) -> VariableIndices
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `distribution`: `MultivariateGaussianDistribution` — A Gaussian over some of them.

**Returns:** `VariableIndices` — The sorted indices of the variables of the Gaussian.

**Implementation Details:**
- Key calls: `np.sort([variables.index(variable) for variable in distribution.variables]).astype`, `np.sort`, `variables.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:88 (MultivariateGaussianLayer.from_distributions)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:139 (TruncatedMultivariateGaussianLayer.from_distributions)`

#### `AbstractMultivariateGaussianLayer.untruncated_gaussians`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L154-L159`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L154-L159) (6 LOC)

```python
@property
def untruncated_gaussians(self) -> MultivariateGaussianArray
```

**Explanation:** Read-only property returning `MultivariateGaussianArray(self.mean, self.covariance)`.

**Returns:** `MultivariateGaussianArray` — The Gaussian of every node, without any hyperrectangle that confines it.

**Implementation Details:**
- Key calls: `MultivariateGaussianArray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:117 (MultivariateGaussianLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:146 (MultivariateGaussianLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:228 (MultivariateGaussianLayer.log_truncated_of_hyperrectangle)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:246 (MultivariateGaussianLayer.log_conditional_of_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:256 (MultivariateGaussianLayer.marginal_over)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:226 (TruncatedMultivariateGaussianLayer.log_likelihood_of_nodes)` (+3 more)

#### `AbstractMultivariateGaussianLayer.hyperrectangles_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L161-L178`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L161-L178) (18 LOC)

```python
def hyperrectangles_of(self, event: SimpleEvent, variables: SortedSet) -> list[HyperrectangleArray]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `event`: `SimpleEvent` — A simple event.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `list[HyperrectangleArray]` — The hyperrectangles the event makes of the variables of this layer, one per combination of their simple intervals.

**Implementation Details:**
- Key calls: `HyperrectangleArray.of_simple_intervals`, `itertools.product`, `self.scope_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:322 (AbstractMultivariateGaussianLayer.type_of_truncated_layer)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:340 (AbstractMultivariateGaussianLayer.log_truncated_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:368 (AbstractMultivariateGaussianLayer.log_truncated_of_simple_events)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:149 (MultivariateGaussianLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:265 (TruncatedMultivariateGaussianLayer.probability_of_simple_event_of_nodes)`

#### `AbstractMultivariateGaussianLayer.untruncated_distribution`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L180-L192`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L180-L192) (13 LOC)

```python
def untruncated_distribution(self, index: int, variables: SortedSet) -> MultivariateGaussianDistribution
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `index`: `int` — The index of a node.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `MultivariateGaussianDistribution` — The untruncated Gaussian of that node.

**Implementation Details:**
- Key calls: `MultivariateGaussianDistribution`, `tuple`, `self.scope_variables`, `self.mean[index].copy`, `self.covariance.covariance_at`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:74 (MultivariateGaussianLayer.node_distribution)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:119 (TruncatedMultivariateGaussianLayer.node_distribution)`

#### `AbstractMultivariateGaussianLayer.node_distribution`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L197-L203`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L197-L203) (7 LOC)

```python
@abstractmethod
def node_distribution(self, *, index: int, variables: SortedSet) -> Any
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `index`: `int` — The index of a node.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `Any` — The distribution of that node.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.node_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.node_distribution`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:211 (AbstractMultivariateGaussianLayer.node_distributions)`

#### `AbstractMultivariateGaussianLayer.node_distributions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L205-L213`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L205-L213) (9 LOC)

```python
def node_distributions(self, *, variables: SortedSet) -> list[Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `list[Any]` — The distribution of every node.

**Implementation Details:**
- Key calls: `self.node_distribution`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:165 (MultivariateGaussianLayerToLeavesConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:236 (AbstractMultivariateGaussianLayer.support_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:277 (TruncatedMultivariateGaussianLayer.log_mode_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:297 (TruncatedMultivariateGaussianLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:101 (test_the_nodes_are_the_distributions_the_layer_was_made_of)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:211 (test_a_truncated_layer_holds_the_truncated_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:248 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:322 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)`

#### `AbstractMultivariateGaussianLayer.select_nodes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L216-L221`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L216-L221) (6 LOC)

```python
@abstractmethod
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `mask`: `NodeMask` — A boolean mask over the nodes of this layer.

**Returns:** `Self` — A layer that only holds the selected nodes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.select_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.select_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:447 (AbstractMultivariateGaussianLayer.rebuild)`

#### `AbstractMultivariateGaussianLayer.has_equal_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L223-L226`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L223-L226) (4 LOC)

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
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.has_equal_parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:205 (TruncatedMultivariateGaussianLayer.has_equal_parameters)`

#### `AbstractMultivariateGaussianLayer.support_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L231-L237`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L231-L237) (7 LOC)

```python
@memoized
def support_of_nodes(self, variables: SortedSet, cache: QueryCache | None=None) -> list[Event]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.support_of_nodes`):** Calculate the support of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `list[Event]` — One event per node.

**Implementation Details:**
- Key calls: `self.node_distributions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.support_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:320 (ProductLayer.support_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:316 (SumLayer.component_supports)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:529 (SumLayer.support_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:653 (SumLayer.is_deterministic_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1279 (test_the_support_of_a_sum_does_not_alter_the_support_of_its_children)`

#### `AbstractMultivariateGaussianLayer.sample_forward`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L239-L256`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L239-L256) (18 LOC)

```python
def sample_forward(self, assignment: ForwardSampleAssignment, samples: SampleArray, variables: SortedSet)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.sample_forward`):** Route the sample rows that the parents of this layer assigned to its nodes.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `assignment`: `ForwardSampleAssignment` — The rows assigned to every node of every layer so far.
- `samples`: `SampleArray` — The array the input layers write their samples into.
- `variables`: `SortedSet` — The variables of the circuit.

**Implementation Details:**
- Key calls: `self.samples_of_nodes`, `np.concatenate`, `enumerate`, `assignment.rows_of`, `rows.append`, `nodes.append`, `np.full`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.sample_forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:448 (LayeredProbabilisticCircuit.sample)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1141 (test_sampling_forward_fills_every_row_from_its_node)`

#### `AbstractMultivariateGaussianLayer.samples_of_nodes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L259-L264`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L259-L264) (6 LOC)

```python
@abstractmethod
def samples_of_nodes(self, nodes: NodeIndices) -> SampleScopeValues
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each sample from.

**Returns:** `SampleScopeValues` — One sample per entry of `nodes`.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.samples_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.samples_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:254 (AbstractMultivariateGaussianLayer.sample_forward)`

#### `AbstractMultivariateGaussianLayer.type_of_layer_truncated_to_hyperrectangle`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L269-L277`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L269-L277) (9 LOC)

```python
@abstractmethod
def type_of_layer_truncated_to_hyperrectangle(self, hyperrectangle: HyperrectangleArray) -> type[Layer]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `hyperrectangle`: `HyperrectangleArray` — A single hyperrectangle.

**Returns:** `type[Layer]` — The type of the layer `log_truncated_of_hyperrectangle` returns for it.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.type_of_layer_truncated_to_hyperrectangle`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.type_of_layer_truncated_to_hyperrectangle`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:327 (AbstractMultivariateGaussianLayer.type_of_truncated_layer)`

#### `AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangle`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L280-L290`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L280-L290) (11 LOC)

```python
@abstractmethod
def log_truncated_of_hyperrectangle(self, hyperrectangle: HyperrectangleArray) -> LayerWithLogProbabilities
```

**Explanation:** Truncate every node to the same hyperrectangle.

**Parameters:**
- `hyperrectangle`: `HyperrectangleArray` — A single hyperrectangle.

**Returns:** `LayerWithLogProbabilities` — The truncated layer, with as many nodes as this one, and the log- probability of the hyperrectangle under every node.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.log_truncated_of_hyperrectangle`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.log_truncated_of_hyperrectangle`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:307 (AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangles)`

#### `AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L292-L312`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L292-L312) (21 LOC)

```python
def log_truncated_of_hyperrectangles(self, hyperrectangles: list[HyperrectangleArray]) -> LayerWithLogProbabilities
```

**Explanation:** Truncate every node to the union of disjoint hyperrectangles.

**Parameters:**
- `hyperrectangles`: `list[HyperrectangleArray]` — The hyperrectangles.

**Returns:** `LayerWithLogProbabilities` — The truncated layer and the log-probabilities of its nodes. A node truncated to several hyperrectangles becomes a mixture of its truncations.

**Implementation Details:**
- Key calls: `SumLayer.mixture_of_pieces`, `len`, `self.log_truncated_of_hyperrectangle`, `LayerWithLogProbabilities`, `copy.deepcopy`, `np.full`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:339 (AbstractMultivariateGaussianLayer.log_truncated_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:367 (AbstractMultivariateGaussianLayer.log_truncated_of_simple_events)`

#### `AbstractMultivariateGaussianLayer.type_of_truncated_layer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L314-L327`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L314-L327) (14 LOC)

```python
def type_of_truncated_layer(self, *, event: SimpleEvent, variables: SortedSet) -> type[Layer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `event`: `SimpleEvent` — A simple event.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `type[Layer]` — The type of the layer truncating to the event creates.

**Implementation Details:**
- Key calls: `self.type_of_layer_truncated_to_hyperrectangle`, `len`, `self.hyperrectangles_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:352 (AbstractMultivariateGaussianLayer.can_truncate_in_one_batch)`

#### `AbstractMultivariateGaussianLayer.log_truncated_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L330-L342`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L330-L342) (13 LOC)

```python
@memoized
def log_truncated_of_simple_event(self, event: SimpleEvent, query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_event`):** Truncate every node of this layer to a simple event.

The returned layer has exactly as many nodes, in the same order, as this layer,
so that the edges of the parents stay valid. Nodes that became impossible are
reported with a log-probability of `-inf` and are removed by the following
`prune` pass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `SimpleEvent` — The simple event to truncate to.
- `query`: `StructuralQuery` — The arguments of the truncation, which records the log- probabilities of the new layers.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `LayerWithLogProbabilities` — The truncated layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `query.log_probabilities.record`, `self.log_truncated_of_hyperrectangles`, `self.hyperrectangles_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_event`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:447 (ProductLayer.log_truncated_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:727 (SumLayer.log_truncated_of_simple_event)`

#### `AbstractMultivariateGaussianLayer.can_truncate_in_one_batch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L344-L357`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L344-L357) (14 LOC)

```python
def can_truncate_in_one_batch(self, events: list[SimpleEvent], query: StructuralQuery) -> bool
```

**Explanation:** Like `Layer.can_truncate_in_one_batch`, only if the truncations are all
layers of one Gaussian type.

**Parameters:**
- `events`: `list[SimpleEvent]` — The simple events to truncate to.
- `query`: `StructuralQuery` — The arguments of the truncation.

**Returns:** `bool` — Whether `log_truncated_of_simple_events` can truncate this layer to all the events at once.

**Implementation Details:**
- Key calls: `len`, `issubclass`, `types.pop`, `self.type_of_truncated_layer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.can_truncate_in_one_batch`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:589 (LayeredProbabilisticCircuit.can_truncate_in_one_batch)`

#### `AbstractMultivariateGaussianLayer.log_truncated_of_simple_events`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L360-L378`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L360-L378) (19 LOC)

```python
@memoized
def log_truncated_of_simple_events(self, events: list[SimpleEvent], query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_events`):** Truncate this layer to several simple events at once.

The result holds one copy of every node per event: the node `i` truncated to the
`k`-th event sits at index `k * self.number_of_nodes + i`. Truncating to an
event with many simple sets this way keeps the number of *layers* constant and
grows the parameter blocks instead, where truncating once per simple set and
mixing the results produces one set of layers per simple set and takes the layered
representation apart.

Only valid if `can_truncate_in_one_batch` holds for every layer below.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `list[SimpleEvent]` — The simple events to truncate to.
- `query`: `StructuralQuery` — The arguments of the truncation, which records the log-probabilities of the new layers.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `LayerWithLogProbabilities` — The truncated layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `query.log_probabilities.record`, `LayerWithLogProbabilities`, `type(layers[0]).concatenate`, `type`, `np.concatenate`, `self.log_truncated_of_hyperrectangles`, `self.hyperrectangles_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_events`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:464 (ProductLayer.log_truncated_of_simple_events)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:740 (SumLayer.log_truncated_of_simple_events)`

#### `AbstractMultivariateGaussianLayer.log_conditional_of_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L381-L423`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L381-L423) (43 LOC)

```python
@memoized
def log_conditional_of_point(self, point: PartialPointType, query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation:** Conditions a multivariate Gaussian layer on a partial point assignment `point` (memoized). Partitioning scope variables into `fixed` (observed) and `free` (unobserved), returns a deep copy with zero log-probabilities if `fixed` is empty; otherwise calls `self.log_conditional_of_values(fixed, free, values)`, builds one `DiracDeltaLayer` per fixed variable, and combines the conditioned layer (when `free` is non-empty) with all Dirac layers via `ProductLayer.node_wise_product_of`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_conditional_of_point`):** Condition every node of this layer on a partial point.

See `log_truncated_of_simple_event` for the contract of the result.

**Parameters:**
- `point`: `PartialPointType` — The partial point.
- `query`: `StructuralQuery` — The arguments of the conditioning, which records the log- probabilities of the new layers.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `LayerWithLogProbabilities` — The conditioned layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `query.log_probabilities.record`, `LayerWithLogProbabilities`, `ProductLayer.node_wise_product_of`, `len`, `DiracDeltaLayer`, `np.full`, `np.ones`, `zip`, `self.log_conditional_of_values`, `np.setdiff1d` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_conditional_of_point`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:501 (ProductLayer.log_conditional_of_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:791 (SumLayer.log_conditional_of_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:104 (LayeredProducts.stacked_copies)`

#### `AbstractMultivariateGaussianLayer.log_conditional_of_values`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L426-L437`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L426-L437) (12 LOC)

```python
@abstractmethod
def log_conditional_of_values(self, fixed: NodeIndices, free: NodeIndices, values: ScopeValues) -> LayerWithLogProbabilities
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `fixed`: `NodeIndices` — The positions in the scope of the variables held at a value.
- `free`: `NodeIndices` — The positions in the scope of the other variables, possibly none.
- `values`: `ScopeValues` — What the fixed variables are held at.

**Returns:** `LayerWithLogProbabilities` — The layer over the free variables conditioned on the values, which is meaningless without free variables, and the log-likelihood of the values under every node.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.log_conditional_of_values`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.log_conditional_of_values`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:407 (AbstractMultivariateGaussianLayer.log_conditional_of_point)`

#### `AbstractMultivariateGaussianLayer.rebuild`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L439-L447`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L439-L447) (9 LOC)

```python
def rebuild(self, needed: dict[int, NodeMask], rebuilt: dict[int, Layer | None]) -> Layer | None
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.rebuild`):** Create the pruned version of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `needed`: `dict[int, NodeMask]` — The live node mask of every layer, keyed by layer id.
- `rebuilt`: `dict[int, Layer | None]` — The already pruned child layers, keyed by the id of the original layer. A value of `None` marks a layer that lost all of its nodes.

**Returns:** `Layer | None` — The pruned layer, or `None` if no node survives.

**Implementation Details:**
- Key calls: `self.select_nodes`, `alive.any`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.rebuild`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:613 (Layer.prune)`

#### `AbstractMultivariateGaussianLayer.node_scopes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L450-L455`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L450-L455) (6 LOC)

```python
@memoized
def node_scopes(self, *, width: int, cache: QueryCache | None=None) -> NodeVariableMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `width`: `int` — The number of variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `NodeVariableMask` — Whether every node of this layer has every variable in its scope.

**Implementation Details:**
- Key calls: `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.node_scopes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:849 (InnerLayer.scopes_of_edges)`

#### `AbstractMultivariateGaussianLayer.marginal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L457-L465`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L457-L465) (9 LOC)

```python
def marginal(self, kept: VariableMask, cache: QueryCache | None=None) -> Layer | None
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.marginal`):** Restrict this layer to a subset of the variables.

A node over none of the kept variables marginalizes to one: it is removed, and
the edges of the parents to it are dropped.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kept`: `VariableMask` — The variables of the circuit to keep.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `Layer | None` — The marginal of the nodes of `nodes_over`, in their order, or `None` if no node is over a kept variable.

**Implementation Details:**
- Key calls: `self.marginal_over`, `len`, `copy.deepcopy`, `np.flatnonzero`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.marginal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.marginal`

#### `AbstractMultivariateGaussianLayer.marginal_over`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L468-L473`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L468-L473) (6 LOC)

```python
@abstractmethod
def marginal_over(self, positions: NodeIndices) -> Layer
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `positions`: `NodeIndices` — Some, but not all, positions in the scope, ascending.

**Returns:** `Layer` — The marginal of every node over those variables.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.marginal_over`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.marginal_over`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:465 (AbstractMultivariateGaussianLayer.marginal)`

#### `AbstractMultivariateGaussianLayer.remap_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L476-L480`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L476-L480) (5 LOC)

```python
@memoized
def remap_variables(self, remap: VariableIndices, cache: QueryCache | None=None)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.remap_variables`):** Rewrite the variable indices of this layer in-place.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `remap`: `VariableIndices` — An array that maps the old variable index to the new one.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Implementation Details:**
- Mutates state: `self.scope`
- Key calls: `self.reorder_scope`, `np.argsort`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.remap_variables`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:834 (InnerLayer.remap_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:166 (LayeredProducts.conditioned_copy_factors)`

#### `AbstractMultivariateGaussianLayer.reorder_scope`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L482-L489`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L482-L489) (8 LOC)

```python
def reorder_scope(self, order: NodeIndices)
```

**Explanation:** Lay the parameters out in a new order of the variables, in place.

**Parameters:**
- `order`: `NodeIndices` — The old position of every variable, in the new order.

**Implementation Details:**
- Mutates state: `self.covariance`, `self.mean`
- Key calls: `self.covariance.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.reorder_scope`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:480 (AbstractMultivariateGaussianLayer.remap_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:426 (TruncatedMultivariateGaussianLayer.reorder_scope)`

#### `AbstractMultivariateGaussianLayer.apply_translation_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L491-L495`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L491-L495) (5 LOC)

```python
def apply_translation_own(self, *, translation: VariableValues) -> None
```

**Explanation:** Moves the mean of every node by the translation of its variables.

**Parameters:**
- `translation`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.mean`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_translation_own`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.apply_translation_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:434 (TruncatedMultivariateGaussianLayer.apply_translation_own)`

#### `AbstractMultivariateGaussianLayer.apply_scaling_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:L497-L504`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py#L497-L504) (8 LOC)

```python
def apply_scaling_own(self, *, scaling: VariableValues) -> None
```

**Explanation:** Multiplies the mean of every node by the scaling of its variables and scales its
covariance with them.

**Parameters:**
- `scaling`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.covariance`, `self.mean`
- Key calls: `self.covariance.scaled`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_scaling_own`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.apply_scaling_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:442 (TruncatedMultivariateGaussianLayer.apply_scaling_own)`
