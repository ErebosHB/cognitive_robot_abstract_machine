[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py) (631 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 35 total functions/methods (34 active, 0 test-only, 1 unreferenced)

## Overview

Defines `UnivariateInputLayer` (`HasParameterArrays`, `LeafLayer`) and `AbstractContinuousLayer`, the abstract bases for vectorized univariate leaf layers whose nodes are sorted ascending by `node_variables` (supporting both single-variable and folded multi-variable input layers). Handles variable-column selection with cached device copies (`column_of`), backend float broadcasting, per-variable group splitting (`groups_of_one_variable`), batched sampling/moment dispatch, single- and multi-event truncation, point conditioning, marginalization, and interval CDF differencing for continuous probabilities.

> **Module docstring:** Input layers of a layered circuit whose nodes are each a distribution over one variable.

## Contents

- **Classes:** [`UnivariateInputLayer`](#class-univariateinputlayer) (30 methods), [`AbstractContinuousLayer`](#class-abstractcontinuouslayer) (5 methods)

## Classes

### Class `UnivariateInputLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L73-L549`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L73-L549) | **Bases:** `HasParameterArrays`, `LeafLayer`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 15 prod, 4 test

Abstract base class for the input layers of a layered circuit whose nodes are
univariate distributions of one type, every node over its own variable.

The nodes are sorted by variable, and the numeric queries compute with the array
backend of the parameters.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_variables` | `VariableIndices` | *(required)* | The index of the variable of every node, sorted ascending. |
| `structure_array_copies` | `StructureArrayCopies` | `field(default_factory=StructureArrayCopies, kw_only=True, repr=False, metadata=JSONMetadata(serialize=False).as_dict())` | The copies of `node_variables` on the devices of the events it selects from, shared by the copies of this layer with other parameters, but not by its deep copies or its JSON. |

#### `UnivariateInputLayer.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L100-L101`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L100-L101) (2 LOC)

```python
@property
def variables(self) -> VariableIndices
```

**Explanation:** Read-only property returning `np.unique(self.node_variables)`.

**Returns:** `VariableIndices` — The sorted indices of the variables in the scope of this layer.

**Implementation Details:**
- Key calls: `np.unique`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 55, tests: 12)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:119 (UnivariateInputLayer.variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:139 (UnivariateInputLayer.groups_of_one_variable)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:91 (partitions_of)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:186 (test_a_region_of_one_variable_is_a_leaf)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:197 (test_a_region_is_split_into_at_most_one_part_per_variable)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:335 (test_learned_circuit_has_normalized_parameters)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:366 (test_classification_circuit_predicts_a_distribution_over_the_target)` (+7 more)

#### `UnivariateInputLayer.is_over_one_variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L104-L110`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L104-L110) (7 LOC)

```python
@property
def is_over_one_variable(self) -> bool
```

**Explanation:** Read-only property returning `len(self.node_variables) == 0 or bool(self.node_variables[0] == self.node_variables[-1])`.

**Returns:** `bool` — Whether every node of this layer is over the same variable.

**Implementation Details:**
- Key calls: `len`, `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:118 (UnivariateInputLayer.variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:135 (UnivariateInputLayer.groups_of_one_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:160 (UnivariateInputLayer.column_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:273 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:342 (UnivariateInputLayer.sample_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:456 (UnivariateInputLayer.can_truncate_in_one_batch)` (+5 more)

#### `UnivariateInputLayer.variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L113-L120`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L113-L120) (8 LOC)

```python
@property
def variable(self) -> int
```

**Explanation:** Read-only property returning `int(self.node_variables[0])`.

**Returns:** `int` — The index of the variable every node of this layer is over.

**Implementation Details:**
- Key calls: `int`, `LayerOverSeveralVariablesError`
- Raises: `LayerOverSeveralVariablesError` (If the nodes are over several variables.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 5, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:161 (UnivariateInputLayer.column_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:281 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:290 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:289 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:288 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:293 (UnivariateInputLayer.moment_of_nodes)` (+7 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:101 (InputLayerQueryCase.variables)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:115 (InputLayerQueryCase.simple_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:123 (InputLayerQueryCase.moment_query)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:291 (binomial_case)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:302 (truncated_binomial_case)` (+2 more)

#### `UnivariateInputLayer.validate_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L122-L127`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L122-L127) (6 LOC)

```python
def validate_own(self) -> None
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`):** Check the shapes of the parameters stored in this layer alone.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `np.any`, `np.diff`, `UnsortedNodeVariablesError`
- Raises: `ShapeMismatchError` (If a shape is inconsistent.); `UnsortedNodeVariablesError` (If the nodes are not sorted by variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.validate_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:149 (UnivariateInputLayer.remap_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:214 (ContinuousLayerWithConstrainedSupport.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:88 (DiracDeltaLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:148 (DiscreteLayer.validate_own)`

#### `UnivariateInputLayer.groups_of_one_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L129-L140`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L129-L140) (12 LOC)

```python
def groups_of_one_variable(self) -> list[Self]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Self]` — One layer per variable of this layer, with the nodes over it in their order, the variables ascending; this layer itself if it is over one variable.

**Implementation Details:**
- Key calls: `self.select_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:277 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:348 (UnivariateInputLayer.sample_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:444 (UnivariateInputLayer.log_truncated_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:511 (UnivariateInputLayer.log_conditional_of_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:592 (AbstractContinuousLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:314 (BinomialLayer.probability_of_simple_event_of_nodes)` (+2 more)

#### `UnivariateInputLayer.remap_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L143-L149`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L143-L149) (7 LOC)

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
- Mutates state: `self.node_variables`
- Key calls: `self.validate_own`, `np.asarray`
- Raises: `UnsortedNodeVariablesError` (If the remap reorders the variables of the nodes.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.remap_variables`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:834 (InnerLayer.remap_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:166 (LayeredProducts.conditioned_copy_factors)`

#### `UnivariateInputLayer.column_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L151-L167`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L151-L167) (17 LOC)

```python
def column_of(self, *, events: SampleArray) -> LeafValues
```

**Explanation:** Select the values of the variables of the nodes from an event array.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).

**Returns:** `LeafValues` — The column of the variable of a layer over one variable, shape (#events,), else the value of the variable of every node, shape (#events, #nodes).

**Implementation Details:**
- Key calls: `self.structure_array_copies.placed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:562 (AbstractContinuousLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:616 (AbstractContinuousLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:270 (BinomialLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:288 (BinomialLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:199 (DiscreteLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:548 (IntegerLayer.cumulative_distribution_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:92 (layer_queried_with_torch)`

#### `UnivariateInputLayer.float_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L169-L182`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L169-L182) (14 LOC)

```python
def float_column(self, *, values: LeafValues) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `LeafValues` — Values for every node, shape (#events,), or a value per node, shape (#events, #nodes).

**Returns:** `BackendArray` — The values as floats in an array of the backend of the parameters, shape (#events, 1) or (#events, #nodes), so that they broadcast against the nodes.

**Implementation Details:**
- Key calls: `self.namespace.reshape`, `self.namespace.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:235 (BinomialLayer.successes_of_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:225 (ContinuousLayerWithConstrainedSupport.included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:139 (DiracDeltaLayer.log_likelihood_of_nodes_from_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:150 (DiracDeltaLayer.cumulative_distribution_of_nodes_from_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:177 (DiscreteLayer.state_indices_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:548 (IntegerLayer.cumulative_distribution_of_nodes)` (+5 more)

#### `UnivariateInputLayer.node_variable_values`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L184-L189`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L184-L189) (6 LOC)

```python
def node_variable_values(self, *, values: VariableValues) -> NodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `VariableValues` — One value per variable of the circuit.

**Returns:** `NodeValues` — The value of the variable of every node.

**Implementation Details:**
- Key calls: `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:405 (BinomialLayer.apply_translation_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:350 (ContinuousLayerWithConstrainedSupport.apply_translation_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:358 (ContinuousLayerWithConstrainedSupport.apply_scaling_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:255 (DiracDeltaLayer.apply_translation_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:261 (DiracDeltaLayer.apply_scaling_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:275 (GaussianLayer.apply_translation_own)` (+3 more)

#### `UnivariateInputLayer.node_distribution`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L194-L204`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L194-L204) (11 LOC)

```python
@abstractmethod
def node_distribution(self, *, index: int, variable: Variable) -> UnivariateDistribution
```

**Explanation:** Materialize one node of this layer as a univariate distribution.

**Parameters:**
- `index`: `int` — The index of the node.
- `variable`: `Variable` — The variable of the node.

**Returns:** `UnivariateDistribution` — The distribution of that node.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.node_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.node_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.node_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.SymbolicLayer.node_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.IntegerLayer.node_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.node_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.node_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.uniform_layer.UniformLayer.node_distribution`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:239 (UnivariateInputLayer.node_distributions)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:316 (UnivariateInputLayer.moment_of_nodes_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:390 (UnivariateInputLayer.sample_of_node)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1323 (test_a_distribution_over_elements_with_large_hashes_keeps_its_probabilities)`

#### `UnivariateInputLayer.from_distributions`

- **Kind:** `abstract_classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L208-L218`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L208-L218) (11 LOC)

```python
@classmethod
@abstractmethod
def from_distributions(cls, *, variable_index: int, distributions: list[UnivariateDistribution]) -> Self
```

**Explanation:** Create a layer from a list of distributions of the type of this layer.

**Parameters:**
- `variable_index`: `int` — The index of the variable of the distributions.
- `distributions`: `list[UnivariateDistribution]` — The distributions.

**Returns:** `Self` — The layer, every node over that variable.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.from_distributions`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.from_distributions`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.from_distributions`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.from_distributions`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.from_distributions`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.from_distributions`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.uniform_layer.UniformLayer.from_distributions`

#### `UnivariateInputLayer.select_nodes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L221-L228`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L221-L228) (8 LOC)

```python
@abstractmethod
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation:** Create a layer that only holds the nodes selected by a mask.

**Parameters:**
- `mask`: `NodeMask` — A boolean mask over the nodes of this layer.

**Returns:** `Self` — The reduced layer.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.select_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.select_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.select_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.select_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.select_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.select_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.select_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:138 (UnivariateInputLayer.groups_of_one_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:531 (UnivariateInputLayer.rebuild)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:549 (UnivariateInputLayer.marginal)`

#### `UnivariateInputLayer.node_distributions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L230-L241`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L230-L241) (12 LOC)

```python
def node_distributions(self, *, variables: SortedSet) -> list[UnivariateDistribution]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `list[UnivariateDistribution]` — Every node of this layer as a univariate distribution over its variable.

**Implementation Details:**
- Key calls: `self.node_distribution`, `int`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:140 (UnivariateInputLayerToLeavesConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:251 (UnivariateInputLayer.support_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:260 (UnivariateInputLayer.log_mode_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:101 (test_the_nodes_are_the_distributions_the_layer_was_made_of)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:211 (test_a_truncated_layer_holds_the_truncated_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:248 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:305 (test_a_layer_of_truncated_distributions_holds_them)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:322 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)` (+1 more)

#### `UnivariateInputLayer.support_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L246-L252`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L246-L252) (7 LOC)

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

#### `UnivariateInputLayer.log_mode_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L255-L264`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L255-L264) (10 LOC)

```python
@memoized
def log_mode_of_nodes(self, variables: SortedSet, cache: QueryCache | None=None) -> tuple[list[Event], NodeValues]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_mode_of_nodes`):** Calculate the mode of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `tuple[list[Event], NodeValues]` — One event per node and the log-likelihoods of the modes.

**Implementation Details:**
- Key calls: `np.array`, `distribution.log_mode`, `self.node_distributions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_mode_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:343 (ProductLayer.log_mode_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:548 (SumLayer.log_mode_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1287 (test_the_mode_of_a_product_fills_in_the_variables_of_the_other_factors)`

#### `UnivariateInputLayer.moment_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L267-L295`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L267-L295) (29 LOC)

```python
@memoized
def moment_of_nodes(self, query: MomentQuery, variables: SortedSet, cache: QueryCache | None=None) -> NodeVariableValues
```

**Explanation:** Computes the `(number_of_nodes, query.number_of_variables)` moment array for a `UnivariateInputLayer` (memoized). Recursively splits and concatenates per-variable groups when folded across multiple variables; for a single-variable layer, returns an all-zero array if `query.requested[self.variable]` is `False`, or evaluates `moment_of_nodes_own` and scatters it into column `self.variable` using Array-API `where`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.moment_of_nodes`):** Calculate the moment of every node of this layer.

**Parameters:**
- `query`: `MomentQuery` — The order and center of the moment.
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `NodeVariableValues` — The moments with shape (#nodes, #variables of the circuit).

**Implementation Details:**
- Key calls: `self.namespace.where`, `self.namespace.asarray`, `np.arange`, `self.moment_of_nodes_own`, `int`, `float`, `self.namespace.zeros`, `self.namespace.concat`, `group.moment_of_nodes`, `self.groups_of_one_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.moment_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:373 (ProductLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:587 (SumLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:163 (test_moments_are_those_of_the_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:225 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:222 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:451 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:450 (test_moment_of_nodes_on_every_backend)`

#### `UnivariateInputLayer.moment_of_nodes_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L297-L325`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L297-L325) (29 LOC)

```python
def moment_of_nodes_own(self, *, order: int, center: float, variable: Variable) -> NodeValues
```

**Explanation:** Default fallback computing the `order`-th moment centered at `center` for every node of a single-variable `UnivariateInputLayer`. Materializes each node's scalar `UnivariateDistribution` via `node_distribution`, evaluates its `.moment(order_map, center_map)`, and transfers the resulting vector to `self.namespace` and `self.device` (overridden in closed form by Gaussian, uniform, Dirac, integer, and binomial layers).

**Contract (Docstring):** Calculate the moment of the variable of this layer for every node of a layer
over one variable.

The fallback evaluates the nodes one by one on the host; layers whose moment has
a closed form override it.

**Parameters:**
- `order`: `int` — The order of the moment.
- `center`: `float` — The center of the moment.
- `variable`: `Variable` — The variable of this layer.

**Returns:** `NodeValues` — The moments with shape (#nodes,).

**Implementation Details:**
- Key calls: `self.namespace.asarray`, `np.array`, `self.node_distribution(index=index, variable=variable).moment`, `self.node_distribution`, `range`, `VariableMap`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.moment_of_nodes_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.moment_of_nodes_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.IntegerLayer.moment_of_nodes_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.moment_of_nodes_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.uniform_layer.UniformLayer.moment_of_nodes_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:287 (UnivariateInputLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1047 (test_uniform_moment_is_the_difference_of_the_antiderivative)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1124 (test_samples_of_every_node_have_the_mean_of_the_node)`

#### `UnivariateInputLayer.sample_forward`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L327-L355`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L327-L355) (29 LOC)

```python
def sample_forward(self, assignment: ForwardSampleAssignment, samples: SampleArray, variables: SortedSet)
```

**Explanation:** Executes the leaf sampling step during `LayeredProbabilisticCircuit.sample`. Collects all non-empty `(row, node)` assignments routed to this layer into flat arrays; for single-variable layers writes `self.sample_of_nodes` directly into `samples[rows, self.variable]`, and for folded multi-variable layers iterates through `groups_of_one_variable()` to sample each variable's contiguous node slice into its column.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.sample_forward`):** Route the sample rows that the parents of this layer assigned to its nodes.

**Parameters:**
- `assignment`: `ForwardSampleAssignment` — The rows assigned to every node of every layer so far.
- `samples`: `SampleArray` — The array the input layers write their samples into.
- `variables`: `SortedSet` — The variables of the circuit.

**Implementation Details:**
- Key calls: `self.groups_of_one_variable`, `group.sample_of_nodes`, `self.sample_of_nodes`, `np.concatenate`, `enumerate`, `assignment.rows_of`, `rows.append`, `nodes.append`, `np.full`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.sample_forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:448 (LayeredProbabilisticCircuit.sample)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1141 (test_sampling_forward_fills_every_row_from_its_node)`

#### `UnivariateInputLayer.sample_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L357-L377`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L357-L377) (21 LOC)

```python
def sample_of_nodes(self, *, nodes: NodeIndices, variables: SortedSet) -> SampleColumn
```

**Explanation:** Draw one sample from the node of every entry of `nodes`, for a layer over one
variable.

The fallback draws node by node through `sample_of_node`; layers that
sample all their nodes at once override it.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each sample from.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `SampleColumn` — The samples with shape (#entries of `nodes`,).

**Implementation Details:**
- Key calls: `np.unique`, `self.sample_of_node`, `int`, `of_node.sum`, `np.empty`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.sample_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.sample_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.sample_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.sample_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.sample_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.uniform_layer.UniformLayer.sample_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:343 (UnivariateInputLayer.sample_forward)`

#### `UnivariateInputLayer.sample_of_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L379-L393`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L379-L393) (15 LOC)

```python
def sample_of_node(self, node: int, amount: int, variables: SortedSet) -> SampleColumn
```

**Explanation:** Draw samples from a single node of this layer.

**Parameters:**
- `node`: `int` — The index of the node.
- `amount`: `int` — The number of samples.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `SampleColumn` — The samples with shape (amount,).

**Implementation Details:**
- Key calls: `distribution.sample`, `self.node_distribution`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:374 (UnivariateInputLayer.sample_of_nodes)`

#### `UnivariateInputLayer.log_truncated_of_assignment`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L398-L415`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L398-L415) (18 LOC)

```python
@abstractmethod
def log_truncated_of_assignment(self, *, assignment: AbstractCompositeSet, variable: Variable, singleton_allowed: bool) -> LayerWithLogProbabilities
```

**Explanation:** Truncate every node of a layer over one variable to the assignment of its
variable at once.

**Parameters:**
- `assignment`: `AbstractCompositeSet` — The assignment of the variable of this layer.
- `variable`: `Variable` — The variable of this layer.
- `singleton_allowed`: `bool` — Whether singletons are allowed.

**Returns:** `LayerWithLogProbabilities` — The truncated layer, with as many nodes as this one, and the log- probabilities of its nodes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 9)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.log_truncated_of_assignment`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithDensity.log_truncated_of_assignment`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.log_truncated_of_assignment`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.log_truncated_of_assignment`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:476 (UnivariateInputLayer.log_truncated_of_simple_events)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:201 (test_a_truncated_layer_holds_the_truncated_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:226 (test_a_truncated_layer_keeps_the_success_probabilities_as_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:240 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:243 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:319 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)` (+4 more)

#### `UnivariateInputLayer.type_of_truncated_layer`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L418-L427`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L418-L427) (10 LOC)

```python
@abstractmethod
def type_of_truncated_layer(self, *, assignment: AbstractCompositeSet, singleton_allowed: bool) -> type[Layer]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `assignment`: `AbstractCompositeSet` — The assignment of the variable of this layer.
- `singleton_allowed`: `bool` — Whether singletons are allowed.

**Returns:** `type[Layer]` — The type of the layer `log_truncated_of_assignment` returns for that assignment.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.type_of_truncated_layer`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithDensity.type_of_truncated_layer`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.type_of_truncated_layer`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.type_of_truncated_layer`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:460 (UnivariateInputLayer.can_truncate_in_one_batch)`

#### `UnivariateInputLayer.log_truncated_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L430-L447`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L430-L447) (18 LOC)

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
- Key calls: `query.log_probabilities.record`, `SumLayer.concatenation_of_pieces`, `group.log_truncated_of_assignment`, `self.groups_of_one_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_event`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:447 (ProductLayer.log_truncated_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:727 (SumLayer.log_truncated_of_simple_event)`

#### `UnivariateInputLayer.can_truncate_in_one_batch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L449-L465`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L449-L465) (17 LOC)

```python
def can_truncate_in_one_batch(self, events: list[SimpleEvent], query: StructuralQuery) -> bool
```

**Explanation:** The truncations to the events are joined with `concatenate`, which needs
them all to be input layers of one type, from a layer over one variable.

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

#### `UnivariateInputLayer.log_truncated_of_simple_events`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L468-L489`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L468-L489) (22 LOC)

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
- Key calls: `query.log_probabilities.record`, `LayerWithLogProbabilities`, `type(layers[0]).concatenate`, `type`, `np.concatenate`, `self.log_truncated_of_assignment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_events`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:464 (ProductLayer.log_truncated_of_simple_events)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:740 (SumLayer.log_truncated_of_simple_events)`

#### `UnivariateInputLayer.log_conditional_of_value`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L492-L501`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L492-L501) (10 LOC)

```python
@abstractmethod
def log_conditional_of_value(self, *, value: Any) -> LayerWithLogProbabilities
```

**Explanation:** Condition every node of a layer over one variable on a value of its variable at
once.

**Parameters:**
- `value`: `Any` — The value.

**Returns:** `LayerWithLogProbabilities` — The conditioned layer, with as many nodes as this one, and the log- likelihoods of the value under its nodes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.log_conditional_of_value`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithDensity.log_conditional_of_value`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.log_conditional_of_value`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.log_conditional_of_value`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:518 (UnivariateInputLayer.log_conditional_of_point)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:261 (test_conditioning_on_a_value_keeps_only_that_value)`

#### `UnivariateInputLayer.log_conditional_of_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L504-L521`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L504-L521) (18 LOC)

```python
@memoized
def log_conditional_of_point(self, point: PartialPointType, query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_conditional_of_point`):** Condition every node of this layer on a partial point.

See `log_truncated_of_simple_event` for the contract of the result.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `point`: `PartialPointType` — The partial point.
- `query`: `StructuralQuery` — The arguments of the conditioning, which records the log- probabilities of the new layers.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `LayerWithLogProbabilities` — The conditioned layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `query.log_probabilities.record`, `SumLayer.concatenation_of_pieces`, `self.groups_of_one_variable`, `pieces.append`, `LayerWithLogProbabilities`, `np.zeros`, `group.log_conditional_of_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_conditional_of_point`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:501 (ProductLayer.log_conditional_of_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:791 (SumLayer.log_conditional_of_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:104 (LayeredProducts.stacked_copies)`

#### `UnivariateInputLayer.rebuild`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L523-L531`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L523-L531) (9 LOC)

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

#### `UnivariateInputLayer.node_scopes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L534-L539`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L534-L539) (6 LOC)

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
- Key calls: `np.arange`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.node_scopes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:849 (InnerLayer.scopes_of_edges)`

#### `UnivariateInputLayer.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L541-L549`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L541-L549) (9 LOC)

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
- Key calls: `self.select_nodes`, `over_kept.all`, `copy.deepcopy`, `over_kept.any`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.marginal`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:959 (LayeredProbabilisticCircuit._mixtures_of_layer_over)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:379 (test_classification_circuit_predicts_a_distribution_over_the_target)`

### Class `AbstractContinuousLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L553-L631`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L553-L631) | **Bases:** `UnivariateInputLayer`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 4 prod, 2 test

Abstract base class for the input layers of continuous univariate distributions.

#### `AbstractContinuousLayer.log_likelihood_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L559-L562`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L559-L562) (4 LOC)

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
- Key calls: `self.log_likelihood_of_nodes_from_column`, `self.column_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1520 (test_dirac_delta_layer_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1563 (test_gaussian_layer_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:281 (test_product_layer_adds_the_log_likelihoods_of_factors_in_one_child_layer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:278 (test_product_layer_adds_the_log_likelihoods_of_factors_in_one_child_layer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:307 (test_a_cross_product_multiplies_every_combination_of_child_nodes)` (+1 more)

#### `AbstractContinuousLayer.log_likelihood_of_nodes_from_column`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L565-L576`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L565-L576) (12 LOC)

```python
@abstractmethod
def log_likelihood_of_nodes_from_column(self, values: LeafValues) -> SampleNodeValues
```

**Explanation:** Calculate the log-likelihood of every node for values of the variables of the
nodes.

**Parameters:**
- `values`: `LeafValues` — The values for every node, shape (#events,), or the value of every node, shape (#events, #nodes).

**Returns:** `SampleNodeValues` — The log-likelihoods with shape (#events, #nodes).

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.log_likelihood_of_nodes_from_column`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.log_likelihood_of_nodes_from_column`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.log_likelihood_of_nodes_from_column`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.uniform_layer.UniformLayer.log_likelihood_of_nodes_from_column`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:562 (AbstractContinuousLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:119 (ContinuousLayerWithDensity.log_truncated_of_simple_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:130 (ContinuousLayerWithDensity.log_conditional_of_value)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1129 (test_samples_of_every_node_have_the_mean_of_the_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1143 (test_sampling_forward_fills_every_row_from_its_node)`

#### `AbstractContinuousLayer.probability_of_simple_event_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L579-L609`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L579-L609) (31 LOC)

```python
@memoized
def probability_of_simple_event_of_nodes(self, *, event: SimpleEvent, variables: SortedSet, cache: QueryCache | None=None) -> NodeValues
```

**Explanation:** Computes the probability of a `SimpleEvent` for every node of a continuous univariate layer (memoized). Concatenates per-variable groups when multi-variable; otherwise initializes a zero accumulator on `self.device` and sums `CDF(upper) - CDF(lower)` across every disjoint `simple_interval` in `event[variables[self.variable]].simple_sets` via `cumulative_distribution_of_nodes_from_column`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`):** Calculate the probability of a simple event for every node of this layer.

**Parameters:**
- `event`: `SimpleEvent` — The simple event.
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `NodeValues` — The probabilities with shape (#nodes,).

**Implementation Details:**
- Key calls: `self.cumulative_distribution_of_nodes_from_column`, `self.namespace.asarray`, `self.namespace.zeros`, `self.namespace.concat`, `group.probability_of_simple_event_of_nodes`, `self.groups_of_one_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.probability_of_simple_event_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:234 (DiracDeltaLayer.probability_of_simple_event_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:546 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`

#### `AbstractContinuousLayer.cumulative_distribution_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L612-L617`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L612-L617) (6 LOC)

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
- Key calls: `self.cumulative_distribution_of_nodes_from_column`, `self.column_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`

#### `AbstractContinuousLayer.cumulative_distribution_of_nodes_from_column`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L620-L631`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py#L620-L631) (12 LOC)

```python
@abstractmethod
def cumulative_distribution_of_nodes_from_column(self, values: LeafValues) -> SampleNodeValues
```

**Explanation:** Calculate the cumulative distribution function of every node for values of the
variables of the nodes.

**Parameters:**
- `values`: `LeafValues` — The values for every node, shape (#events,), or the value of every node, shape (#events, #nodes).

**Returns:** `SampleNodeValues` — The values with shape (#events, #nodes).

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.cumulative_distribution_of_nodes_from_column`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.cumulative_distribution_of_nodes_from_column`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.cumulative_distribution_of_nodes_from_column`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.uniform_layer.UniformLayer.cumulative_distribution_of_nodes_from_column`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:601 (AbstractContinuousLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:615 (AbstractContinuousLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:282 (ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval)`
