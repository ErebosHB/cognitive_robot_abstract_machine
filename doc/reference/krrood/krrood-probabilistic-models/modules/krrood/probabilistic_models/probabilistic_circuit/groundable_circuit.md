[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py) (195 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Declares the abstract `GroundableCircuit[NodeType]` interface (subclassing `ProbabilisticCircuitRepresentation`) and the `ConditionedCopies` / `ProductsOfCopies` dataclasses used by representation-independent relational grounding. Specifies the node-level operations—in-place point conditioning, lowest product-node lookup, subcircuit extraction, variable removal, root mixture inspection, and multiplying product nodes by mixtures of conditioned copies—that both rustworkx `ProbabilisticCircuit` and `LayeredProbabilisticCircuit` implement so `RelationalProbabilisticCircuit` can ground cleanly in either backend.

> **Module docstring:** Circuits that are grounded into copies of themselves, one per object of a relational query.

## Contents

- **Classes:** [`ConditionedCopies`](#class-conditionedcopies) (0 methods), [`ProductsOfCopies`](#class-productsofcopies) (0 methods), [`GroundableCircuit`](#class-groundablecircuit) (10 methods)

## Classes

### Class `ConditionedCopies`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L34-L53`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L34-L53) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

Copies of a circuit, one per point of a `ProductsOfCopies`, each conditioned
on its point and restricted to some variables of the circuit, which are renamed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit` | `GroundableCircuit` | *(required)* | The circuit to copy. Copies of the same circuit have the same structure. |
| `variables` | `SortedSet[Variable]` | *(required)* | The variables of the circuit the copies keep. |
| `renaming` | `dict[Variable, Variable]` | *(required)* | The new name of every kept variable. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ProductsOfCopies`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L57-L81`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L57-L81) | **Decorators:** `@dataclass` | **Class references:** 11 prod, 0 test

Products whose `i`-th one multiplies the `i`-th copy of every factor.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `points` | `list[PartialPointType]` | *(required)* | The point every product conditions its conditioned copies on, one per product. |
| `conditioned_copies` | `list[ConditionedCopies]` | *(required)* | The conditioned copies every product multiplies. |
| `point_masses` | `dict[Variable, list[Any]]` | `field(default_factory=dict)` | Variables every product multiplies a point mass of, with the value of the point mass in every product. |
| `components` | `list[GroundableCircuit]` | `field(default_factory=list)` | A circuit every product multiplies, one per product, or nothing. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GroundableCircuit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L85-L195`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L85-L195) | **Bases:** `ProbabilisticCircuitRepresentation[NodeType]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 20 prod, 0 test

A circuit type that relational probabilistic circuits are fitted and grounded in.

#### `GroundableCircuit.variable_to_index_map`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L92-L96`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L92-L96) (5 LOC)

```python
@property
@abstractmethod
def variable_to_index_map(self) -> dict[Variable, int]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `dict[Variable, int]` — The index of every variable in the variables of the circuit.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.variable_to_index_map`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.variable_to_index_map`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:440 (ExchangeablePartGrounder._node_local_latent_log_likelihoods)`

#### `GroundableCircuit.log_mode`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L99-L104`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L99-L104) (6 LOC)

```python
@abstractmethod
def log_mode(self, check_determinism: bool=True) -> LogMode
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode`):** Calculate the mode of the model.

Check the documentation of `mode` for more information.

Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `check_determinism`: `bool` = `True` — Whether to check that the circuit is deterministic.

**Returns:** `LogMode` — The mode of the circuit and its log-likelihood.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.log_mode`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.log_mode`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:531 (ExchangeablePartGrounder._representative_value)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1399 (ProbabilisticCircuit.log_mode)`

#### `GroundableCircuit.marginal_in_place`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L107-L114`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L107-L114) (8 LOC)

```python
@abstractmethod
def marginal_in_place(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation:** Marginalize the circuit to the variables in place.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to keep.

**Returns:** `Self | None` — The marginalized circuit, or `None` if it keeps no variable.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.marginal_in_place`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.marginal_in_place`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:439 (ExchangeablePartGrounder._node_local_latent_log_likelihoods)`

#### `GroundableCircuit.update_variables`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L117-L123`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L117-L123) (7 LOC)

```python
@abstractmethod
def update_variables(self, new_variables: VariableMap)
```

**Explanation:** Replace variables of the circuit in place.

**Parameters:**
- `new_variables`: `VariableMap` — The new variable of every variable to replace.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 2)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.update_variables`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.update_variables`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:177 (RelationalCircuitRegistry._ground_and_rename)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:365 (test_update_variables_renames_a_leaf_root)`, `test/krrood_test/test_random_events/test_product_algebra.py:407 (EventTestCase.test_update_variables)`

#### `GroundableCircuit.condition_on_point_in_place`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L128-L137`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L128-L137) (10 LOC)

```python
@abstractmethod
def condition_on_point_in_place(self, point: PartialPointType) -> bool
```

**Explanation:** Condition the circuit on a point in place, keeping its structure. Variables of
the point that the circuit does not model are ignored.

**Parameters:**
- `point`: `PartialPointType` — The point.

**Returns:** `bool` — Whether the point is possible. An impossible point leaves the circuit unchanged.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.condition_on_point_in_place`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.condition_on_point_in_place`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:234 (ExchangeablePartGrounder.ground)`

#### `GroundableCircuit.lowest_product_nodes_over`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L140-L148`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L140-L148) (9 LOC)

```python
@abstractmethod
def lowest_product_nodes_over(self, variables: SortedSet[Variable]) -> list[NodeType]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables every returned node must model.

**Returns:** `list[NodeType]` — The product nodes that model all of the variables and have no such node below them, so none of them is an ancestor of another.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.lowest_product_nodes_over`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.lowest_product_nodes_over`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:235 (ExchangeablePartGrounder.ground)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:136 (test_groundable_circuits_return_nodes_of_their_node_type)`

#### `GroundableCircuit.subcircuit_at`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L151-L156`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L151-L156) (6 LOC)

```python
@abstractmethod
def subcircuit_at(self, node: NodeType) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `node`: `NodeType` — A node of the circuit.

**Returns:** `Self` — The circuit rooted at the node.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.subcircuit_at`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.subcircuit_at`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:386 (ExchangeablePartGrounder.exact_partition_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:414 (ExchangeablePartGrounder._sample_undetermined_latents)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:438 (ExchangeablePartGrounder._node_local_latent_log_likelihoods)`

#### `GroundableCircuit.remove_variables_in_place`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L159-L169`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L159-L169) (11 LOC)

```python
@abstractmethod
def remove_variables_in_place(self, variables: SortedSet[Variable], nodes: list[NodeType]) -> list[NodeType]
```

**Explanation:** Marginalize variables out of the circuit in place, keeping its structure.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables to remove.
- `nodes`: `list[NodeType]` — Nodes of the circuit to keep track of.

**Returns:** `list[NodeType]` — The nodes in the marginalized circuit.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.remove_variables_in_place`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.remove_variables_in_place`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:251 (ExchangeablePartGrounder.remove_undetermined_latents)`

#### `GroundableCircuit.root_mixture_components`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L172-L177`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L172-L177) (6 LOC)

```python
@abstractmethod
def root_mixture_components(self) -> list[Self]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[Self]` — The circuits that the root of the circuit mixes, or nothing if the root does not mix.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.root_mixture_components`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.root_mixture_components`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:496 (ExchangeablePartGrounder._distinct_component_regions)`

#### `GroundableCircuit.multiply_nodes_by_mixtures`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py:L180-L195`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/groundable_circuit.py#L180-L195) (16 LOC)

```python
@abstractmethod
def multiply_nodes_by_mixtures(self, nodes: list[NodeType], products: ProductsOfCopies, log_weights: DenseEdgeValues | None)
```

**Explanation:** Make product nodes of the circuit multiply mixtures of products, in place.

**Parameters:**
- `nodes`: `list[NodeType]` — The product nodes.
- `products`: `ProductsOfCopies` — The products.
- `log_weights`: `DenseEdgeValues | None` — The weight of every product in the mixture of every node, shape (#nodes, #products), `-inf` where a node does not use a product. `None` if there is one product, which every node multiplies.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.multiply_nodes_by_mixtures`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.multiply_nodes_by_mixtures`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:261 (ExchangeablePartGrounder.single_instance)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:280 (ExchangeablePartGrounder.sampled_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:293 (ExchangeablePartGrounder.partition_mixture)`
