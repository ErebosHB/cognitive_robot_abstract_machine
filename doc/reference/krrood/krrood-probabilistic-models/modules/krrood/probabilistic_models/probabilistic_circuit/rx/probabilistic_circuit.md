[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py) (2590 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 13 classes, 2 top-level functions, 187 total functions/methods (169 active, 9 test-only, 9 unreferenced)

## Overview

Implements the rustworkx `PyDAG`-backed `ProbabilisticCircuit` representation (`GroundableCircuit[Unit]`, `SubclassJSONSerializer`), its unit hierarchy (`Unit`, `InnerUnit`, `SumUnit`, `ProductUnit`, `LeafUnit`, `UnivariateLeaf`, `UnivariateContinuousLeaf`, `UnivariateDiscreteLeaf`, `MultivariateLeaf`), the `leaf` factory, `ShallowProbabilisticCircuit` (for exact total variation distance over piecewise-constant densities), and visualization helpers. Supports exact bottom-up/top-down evaluation for log-likelihood, CDF, simple-event probability, MPE/mode, moments, support, batched ancestral sampling, point conditioning, composite-event truncation, marginalization/restriction, graph simplification, and JSON round-tripping; actively used cross-package by `semantic_digital_twin`, `coraplex`, and `experiments`.

> **Module docstring:** Probabilistic circuits as rustworkx graphs of sum, product and leaf units.

## Contents

- **Top-Level Functions:** [`invalidates_topology_cache`](#invalidates_topology_cache), [`leaf`](#leaf)
- **Classes:** [`PlotAlignment`](#class-plotalignment) (0 methods), [`WeightedLeafProduct`](#class-weightedleafproduct) (0 methods), [`Unit`](#class-unit) (23 methods), [`LeafUnit`](#class-leafunit) (23 methods), [`InnerUnit`](#class-innerunit) (6 methods), [`SumUnit`](#class-sumunit) (22 methods), [`ProductUnit`](#class-productunit) (12 methods), [`ProbabilisticCircuit`](#class-probabilisticcircuit) (82 methods), [`ShallowProbabilisticCircuit`](#class-shallowprobabilisticcircuit) (4 methods), [`UnivariateLeaf`](#class-univariateleaf) (1 methods), [`UnivariateContinuousLeaf`](#class-univariatecontinuousleaf) (3 methods), [`UnivariateDiscreteLeaf`](#class-univariatediscreteleaf) (2 methods), [`MultivariateLeaf`](#class-multivariateleaf) (4 methods)

## Top-Level Functions

### `invalidates_topology_cache`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L74-L95`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L74-L95) (22 LOC)

```python
def invalidates_topology_cache(method)
```

**Explanation:** Decorator for `ProbabilisticCircuit` methods that change the graph topology.

After the wrapped method has run, the circuit's cached root and layers are
invalidated so that they are recomputed on the next access. Use this only for
methods whose effect on the topology is unconditional and complete by the time they
return; methods that invalidate conditionally (e.g. only when a new edge is actually
created) or that need a valid cache part-way through their own body invalidate the
cache explicitly instead.

**Parameters:**
- `method` — The method to wrap.

**Returns:** The wrapped method.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1242 (ProbabilisticCircuit.remove_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1251 (ProbabilisticCircuit.remove_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1268 (ProbabilisticCircuit.add_from_subgraph)`

#### `invalidates_topology_cache.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L90-L93`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L90-L93) (4 LOC)

```python
@functools.wraps(method)
def wrapper(self, *args, **kwargs)
```

**Explanation:** Decorator wrapper returned by `invalidates_topology_cache` that invokes the wrapped `ProbabilisticCircuit` mutator method, unconditionally clears the cached root and topological layer list via `self._invalidate_topology_cache()`, and returns the wrapped method's result.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `self._invalidate_topology_cache`, `method`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `invalidates_topology_cache` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `leaf`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2570-L2590`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2570-L2590) (21 LOC)

```python
def leaf(distribution: ProbabilisticModel, probabilistic_circuit: ProbabilisticCircuit | None=None) -> LeafUnit
```

**Explanation:** Factory function wrapping any `ProbabilisticModel` `distribution` into the appropriate `LeafUnit` subclass attached to `probabilistic_circuit`: `MultivariateLeaf` for non-`UnivariateDistribution` models, `UnivariateContinuousLeaf` for univariate continuous variables, and `UnivariateDiscreteLeaf` for univariate discrete variables. Heavily used both intra-package and cross-package (e.g., `semantic_digital_twin/semantic_annotations/mixins.py`).

**Contract (Docstring):** Factory that creates the correct leaf from a distribution.

**Parameters:**
- `distribution`: `ProbabilisticModel`
- `probabilistic_circuit`: `ProbabilisticCircuit | None` = `None`

**Returns:** `LeafUnit` — The leaf.

**Implementation Details:**
- Key calls: `isinstance`, `UnivariateContinuousLeaf`, `UnivariateDiscreteLeaf`, `MultivariateLeaf`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 29, dynamic: 0, tests: 85)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1062 (HasSupportingSurface._untruncated_2d_gaussian_sampler)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1061 (HasSupportingSurface._untruncated_2d_gaussian_sampler)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1060 (HasSupportingSurface._untruncated_2d_gaussian_sampler)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:139 (UnivariateInputLayerToLeavesConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:164 (MultivariateGaussianLayerToLeavesConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:218 (Root.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:286 (ConditionalProbabilityTable.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:259 (MultinomialDistribution.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py:75 (DiscreteLeafFitting.symbolic_leaf)` (+23 more)
- Test references: `test/krrood_probabilistic_models_test/circuit_building.py:43 (uniform_leaf)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:69 (rustworkx_mixture_of_products)`, `test/krrood_probabilistic_models_test/test_causal/causal_circuits.py:55 (point_mass)`, `test/krrood_probabilistic_models_test/test_causal/causal_circuits.py:246 (circuit_with_a_rounded_cause_region)`, `test/krrood_probabilistic_models_test/test_causal/test_cause_regions.py:64 (circuit_writing_one_range_two_ways.uniform)` (+80 more)

## Classes

### Class `PlotAlignment`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L98-L100`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L98-L100) | **Bases:** `IntEnum` | **Class references:** 3 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WeightedLeafProduct`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L104-L117`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L104-L117) | **Decorators:** `@dataclass` | **Class references:** 7 prod, 0 test

A product of leaves with the logarithmic weight it carries in a mixture.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `log_weight` | `float` | *(required)* | The logarithmic weight of the product. |
| `leaves` | `list[LeafUnit]` | *(required)* | The leaves whose distributions are multiplied. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Unit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L121-L331`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L121-L331) | **Bases:** `SubclassJSONSerializer`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 0 test

Class for all units of a probabilistic circuit.

This class should not be used by users directly. Use `ProbabilisticCircuit`
as interface to users.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `probabilistic_circuit` | `ProbabilisticCircuit \| None` | `field(kw_only=True, repr=False, default=None)` | The circuit this component is part of. |
| `result_of_current_query` | `Any` | `field(init=False, default=None, repr=False)` | The result of the current query. |
| `index` | `int \| None` | `field(kw_only=True, default=None, repr=False)` | The index of the node in the graph of its circuit. |

#### `Unit.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L146-L148`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L146-L148) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Automatically registers a newly constructed `Unit` into its owning `ProbabilisticCircuit` when `probabilistic_circuit` is provided at initialization by calling `self.probabilistic_circuit.add_node(self)`. Keeps node graph indices synchronized without requiring callers to call `add_node` manually.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.add_node`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Unit.subcircuits`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L151-L155`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L151-L155) (5 LOC)

```python
@property
def subcircuits(self) -> list[Unit]
```

**Explanation:** Read-only property returning `self.probabilistic_circuit.successors(self)`.

**Returns:** `list[Unit]` — The subcircuits of this unit.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.successors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (32 sites) (cross-pkg: 0, intra-pkg: 32, dynamic: 7, tests: 42)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.subcircuits`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:244 (ExpectationMaximization._add_responsibility_to_children)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:86 (CircuitColumn.children_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:543 (InnerUnit.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:593 (SumUnit.mixture_components)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:618 (SumUnit.log_weighted_subcircuits)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:632 (SumUnit.variables)` (+26 more)
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:403 (test_a_rounded_cause_region_is_intervened_on_with_a_branch_per_region)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:145 (test_leaf_node_has_a_distribution_per_variable)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:146 (test_leaf_node_has_a_distribution_per_variable)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:147 (test_leaf_node_has_a_distribution_per_variable)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:148 (test_leaf_node_has_a_distribution_per_variable)` (+37 more)

#### `Unit.parents`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L158-L162`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L158-L162) (5 LOC)

```python
@property
def parents(self) -> list[InnerUnit]
```

**Explanation:** Returns the list of parent `InnerUnit` instances pointing to this unit in its owning `ProbabilisticCircuit` by delegating to `self.probabilistic_circuit.predecessors(self)`. Used during graph rewrites, structural checks, and cross-package inspections.

**Returns:** `list[InnerUnit]` — The parents of this unit.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.predecessors`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 15, tests: 12)
- Polymorphic/dynamic production references: `cognitive_robot_abstract_machine/orm_generation.py:95 (run_generator)`, `cognitive_robot_abstract_machine/orm_interfaces.py:36 (<module>)`, `coraplex/scripts/generate_orm.py:37 (<module>)`, `cramph/scripts/generate_orm.py:35 (<module>)`, `giskardpy/scripts/generate_orm.py:43 (<module>)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:204 (CoreBoundary.from_enclosed_python_source_file)` (+9 more)
- Test references: `test/cognitive_robot_abstract_machine_test/dataset/generate_orm.py:150 (main)`, `test/cramployer_test/dataset/paths.py:19 (FixturePath)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:63 (test_chow_liu_tree_joins_the_most_dependent_pairs)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:86 (test_chow_liu_tree_of_a_chain_is_the_chain_rooted_at_the_first_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:601 (split_batch_expectation_maximization)` (+7 more)

#### `Unit.support`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L165-L169`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L165-L169) (5 LOC)

```python
@abstractmethod
def support(self)
```

**Explanation:** Calculate the support of this unit.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.support`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit.support`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProductUnit.support`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1880 (ProbabilisticCircuit.support)`

#### `Unit.weighted_leaf_products`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L172-L177`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L172-L177) (6 LOC)

```python
@abstractmethod
def weighted_leaf_products(self) -> list[WeightedLeafProduct]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[WeightedLeafProduct]` — The weighted products of leaves whose mixture is the distribution of this unit.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.weighted_leaf_products`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit.weighted_leaf_products`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProductUnit.weighted_leaf_products`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2272 (ShallowProbabilisticCircuit.from_probabilistic_circuit)`

#### `Unit.is_leaf`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L181-L185`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L181-L185) (5 LOC)

```python
@property
@abstractmethod
def is_leaf(self)
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** If this unit is a leaf unit.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.is_leaf`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.InnerUnit.is_leaf`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:140 (UnitsToLayerConverter.type_of_unit)`

#### `Unit.variables`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L189-L190`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L189-L190) (2 LOC)

```python
@property
@abstractmethod
def variables(self) -> SortedSet
```

**Explanation:** Abstract property declaring the `SortedSet` of `Variable` objects modeled by a `Unit`'s subcircuit. Implemented by `LeafUnit` (from `distribution.variables`), `SumUnit` (from `subcircuits[0].variables`, assuming smoothness), and `ProductUnit` (union across all subcircuits).

**Returns:** `SortedSet`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 37, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.variables`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit.variables`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProductUnit.variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:43 (ColumnStructureMismatchError.error_message)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:41 (ColumnStructureMismatchError.error_message)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:114 (AlignedUnits.match)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:113 (AlignedUnits.match)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:255 (Unit.filter_variable_map_by_self)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1165 (ProbabilisticCircuit.variables)` (+1 more)

#### `Unit.is_product_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L192-L197`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L192-L197) (6 LOC)

```python
def is_product_over(self, variables: SortedSet[Variable]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet[Variable]` — Variables.

**Returns:** `bool` — Whether this unit is a product unit that models all of the variables.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProductUnit.is_product_over`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1672 (ProbabilisticCircuit.lowest_product_nodes_over)`

#### `Unit.mixture_components`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L199-L204`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L199-L204) (6 LOC)

```python
def mixture_components(self) -> list[Unit]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Unit]` — Nothing, since a unit that does not mix has no components. A unit that mixes answers the subcircuits it mixes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit.mixture_components`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1693 (ProbabilisticCircuit.root_mixture_components)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1769 (ProbabilisticCircuit._mixtures_of_unit_over)`

#### `Unit.log_normalization_constant`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L207-L212`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L207-L212) (6 LOC)

```python
@property
def log_normalization_constant(self) -> float
```

**Explanation:** Read-only property returning `0.0`.

**Returns:** `float` — `0.0`, since a unit that mixes nothing has no weights to normalize. A unit that mixes answers what its weights sum to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit.log_normalization_constant`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1746 (ProbabilisticCircuit.unnormalized_mixtures)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1744 (ProbabilisticCircuit.unnormalized_mixtures)`

#### `Unit.leaves`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L215-L223`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L215-L223) (9 LOC)

```python
@property
def leaves(self) -> list[LeafUnit]
```

**Explanation:** Read-only property returning `[unit for unit in self.probabilistic_circuit.descendants(self) if unit.is_leaf]`.

**Returns:** `list[LeafUnit]` — The leaves of the circuit that are descendants of this node.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.descendants`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.leaves`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:232 (Unit.update_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1181 (ProbabilisticCircuit.leaves)`

#### `Unit.update_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L225-L235`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L225-L235) (11 LOC)

```python
def update_variables(self, new_variables: VariableMap)
```

**Explanation:** Update the variables of this unit and its descendants.

**Parameters:**
- `new_variables`: `VariableMap` — A map that maps the variables that should be replaced to their new variable.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1980 (ProbabilisticCircuit.update_variables)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:365 (test_update_variables_renames_a_leaf_root)`, `test/krrood_test/test_random_events/test_product_algebra.py:407 (EventTestCase.test_update_variables)`

#### `Unit.connect_incoming_edges_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L237-L246`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L237-L246) (10 LOC)

```python
def connect_incoming_edges_to(self, other: Unit)
```

**Explanation:** Connect all incoming edges to this unit to another unit.

**Parameters:**
- `other`: `Unit` — The other unit to connect the incoming edges to.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.add_edge`, `self.probabilistic_circuit.in_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:516 (LeafUnit.replace_by_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1026 (ProductUnit.simplify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2443 (UnivariateDiscreteLeaf.as_deterministic_sum)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2533 (MultivariateLeaf.replace_by_dirac_product)`

#### `Unit.filter_variable_map_by_self`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L248-L262`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L248-L262) (15 LOC)

```python
def filter_variable_map_by_self(self, variable_map: VariableMap)
```

**Explanation:** Filter a variable map by the variables of this unit.

**Parameters:**
- `variable_map`: `VariableMap` — The map to filter

**Returns:** The map filtered by the variables of this unit.

**Implementation Details:**
- Key calls: `variable_map.__class__`, `variable_map.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2491 (MultivariateLeaf.log_conditional_in_place)`

#### `Unit.impossible_condition_result`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L265-L269`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L265-L269) (5 LOC)

```python
@property
def impossible_condition_result(self) -> LogTruncation[Unit]
```

**Explanation:** Read-only property returning `LogTruncation.impossible()`.

**Returns:** `LogTruncation[Unit]` — The result of an impossible truncated query.

**Implementation Details:**
- Key calls: `LogTruncation.impossible`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Unit.log_mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L271-L272`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L271-L272) (2 LOC)

```python
def log_mode(self)
```

**Explanation:** Base interface hook for computing the MPE/mode (`LogMode`) of a unit and storing it in `self.result_of_current_query`. Raises `NotImplementedError` on the base `Unit` class and is overridden by `LeafUnit`, `SumUnit`, and `ProductUnit`.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.log_mode`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit.log_mode`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProductUnit.log_mode`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1399 (ProbabilisticCircuit.log_mode)`

#### `Unit.__hash__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L274-L278`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L274-L278) (5 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a stable hash for a `Unit` so units can be stored in sets and dictionaries during graph traversals and remapping. Uses `hash((self.index, id(self.probabilistic_circuit)))` when the unit is attached to a circuit with a graph index, falling back to `id(self)` for detached units.

**Implementation Details:**
- Key calls: `hash`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:586 (SumUnit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:952 (ProductUnit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2374 (UnivariateContinuousLeaf)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2420 (UnivariateDiscreteLeaf)`

#### `Unit.copy_without_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L280-L288`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L280-L288) (9 LOC)

```python
def copy_without_graph(self, memo: dict[int, Any] | None=None) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `memo`: `dict[int, Any] | None` = `None` — The objects already copied during the deep copy this copy is part of, by their id.

**Returns:** `Self` — A deep copy of this unit that belongs to no circuit.

**Implementation Details:**
- Key calls: `self.empty_copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.copy_without_graph`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1277 (ProbabilisticCircuit.add_from_subgraph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1919 (ProbabilisticCircuit.__deepcopy__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2276 (ShallowProbabilisticCircuit.from_probabilistic_circuit)`

#### `Unit.empty_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L290-L300`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L290-L300) (11 LOC)

```python
def empty_copy(self) -> Self
```

**Explanation:** Creat a copy of this circuit without any subcircuits.

Only the parameters should be copied. This is used whenever a new circuit has to
be created during inference.

**Returns:** `Self` — A copy of this circuit without any subcircuits that is not in this units graph.

**Implementation Details:**
- Key calls: `self.__class__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:286 (Unit.copy_without_graph)`

#### `Unit.simplify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L302-L310`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L302-L310) (9 LOC)

```python
def simplify(self)
```

**Explanation:** Simplify the circuit by removing nodes and redirected edges that have no impact
in-place. Essentially, this method transforms the circuit into an alternating
order of sum and product units.

**Returns:** The simplified circuit.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.simplify`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit.simplify`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProductUnit.simplify`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1819 (ProbabilisticCircuit.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1875 (ProbabilisticCircuit.simplify)`

#### `Unit.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L312-L321`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L312-L321) (10 LOC)

```python
def sample(self, *args, **kwargs)
```

**Explanation:** Draw samples from the circuit.

For sampling, a node gets requested a number of samples from all his parents.
The parents write into the `result_of_current_query` attribute a tuple
describing the beginning index of the sampling and how many samples are
requested.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.sample`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit.sample`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProductUnit.sample`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1848 (ProbabilisticCircuit.sample)`

#### `Unit.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L323-L327`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L323-L327) (5 LOC)

```python
def marginal(self, *args, **kwargs) -> Self | None
```

**Explanation:** Remove nodes that are not part of the marginal distribution.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** `Self | None`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.marginal`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.InnerUnit.marginal`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1549 (ProbabilisticCircuit.restrict_to_variables_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1777 (ProbabilisticCircuit._mixtures_of_unit_over)`

#### `Unit.moment`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L330-L331`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L330-L331) (2 LOC)

```python
@abstractmethod
def moment(self, *args, **kwargs)
```

**Explanation:** Abstract method defining the bottom-up moment computation pass on a `Unit`, populating `self.result_of_current_query` with a per-variable moment array. Implemented by `LeafUnit`, `MultivariateLeaf`, `SumUnit` (aliased to `forward`), and `ProductUnit` (aliased to `log_forward`, i.e., summing disjoint variable vectors).

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.moment`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.MultivariateLeaf.moment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1858 (ProbabilisticCircuit.moment)`

### Class `LeafUnit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L335-L521`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L335-L521) | **Bases:** `Unit` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 17 prod, 15 test

Class for Leaf units.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distribution` | `ProbabilisticModel \| None` | *(required)* | The distribution contained in this leaf unit. |

#### `LeafUnit.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L345-L346`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L345-L346) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns a concise string representation of a `LeafUnit` formatted as `f'leaf({repr(self.distribution)}'` for debugging and inspection.

**Implementation Details:**
- Key calls: `repr`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `LeafUnit.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L349-L350`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L349-L350) (2 LOC)

```python
@property
def variables(self) -> Iterable[Variable]
```

**Explanation:** Returns a `SortedSet` of the variables modeled by `self.distribution.variables`. Serves as the base case for scope computation across the circuit DAG.

**Returns:** `Iterable[Variable]`

**Implementation Details:**
- Key calls: `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 23, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:425 (LeafUnit.moment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:475 (LeafUnit.log_conditional_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:185 (test_learn_never_decreases_likelihood_on_iris)`, `test/krrood_probabilistic_models_test/test_rx/test_sum_unit.py:48 (test_structure)`, `test/krrood_probabilistic_models_test/test_rx/test_sum_unit.py:117 (test_expectation)`

#### `LeafUnit.subcircuits`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L353-L354`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L353-L354) (2 LOC)

```python
@property
def subcircuits(self) -> list[Unit]
```

**Explanation:** Read-only property returning `[]`.

**Returns:** `list[Unit]` — The subcircuits of this unit.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 20)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.subcircuits`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:202 (ProductUnitsToProductLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:98 (MarkovChainDistributionTemplate.ground)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:97 (MarkovChainDistributionTemplate.ground)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:104 (MarkovChainDistributionTemplate.ground)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:753 (SumUnit.mount_with_interaction_terms)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1038 (ProductUnit.simplify)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:403 (test_a_rounded_cause_region_is_intervened_on_with_a_branch_per_region)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:145 (test_leaf_node_has_a_distribution_per_variable)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:146 (test_leaf_node_has_a_distribution_per_variable)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:147 (test_leaf_node_has_a_distribution_per_variable)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:148 (test_leaf_node_has_a_distribution_per_variable)` (+15 more)

#### `LeafUnit.is_leaf`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L357-L358`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L357-L358) (2 LOC)

```python
@property
def is_leaf(self)
```

**Explanation:** Read-only property returning `True`.

**Returns:** If this unit is a leaf unit.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.is_leaf`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:222 (Unit.leaves)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1348 (ProbabilisticCircuit.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1369 (ProbabilisticCircuit.cumulative_distribution_function)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1387 (ProbabilisticCircuit.probability_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1423 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1569 (ProbabilisticCircuit._condition_leaves_in_place)`

#### `LeafUnit.leaves`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L361-L362`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L361-L362) (2 LOC)

```python
@property
def leaves(self) -> list[LeafUnit]
```

**Explanation:** Read-only property returning `[self]`.

**Returns:** `list[LeafUnit]` — The leaves of the circuit that are descendants of this node.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.leaves`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:624 (SumUnit.weighted_leaf_products)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:993 (ProductUnit.weighted_leaf_products)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2274 (ShallowProbabilisticCircuit.from_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:143 (test_learn_fits_gaussian_leaf_to_data)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:231 (test_fit_leaves_starting_circuit_unchanged)`

#### `LeafUnit.weighted_leaf_products`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L364-L365`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L364-L365) (2 LOC)

```python
def weighted_leaf_products(self) -> list[WeightedLeafProduct]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[WeightedLeafProduct]` — The weighted products of leaves whose mixture is the distribution of this unit.

**Implementation Details:**
- Key calls: `WeightedLeafProduct`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.weighted_leaf_products`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:627 (SumUnit.weighted_leaf_products)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:997 (ProductUnit.weighted_leaf_products)`

#### `LeafUnit.log_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L367-L372`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L367-L372) (6 LOC)

```python
def log_likelihood(self, *, events: npt.NDArray) -> None
```

**Explanation:** Keeps the log-likelihood of the events under the distribution of this leaf as
the result of the current query.

**Parameters:**
- `events`: `npt.NDArray`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `self.distribution.log_likelihood`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.UnivariateContinuousLeaf.log_likelihood`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2382 (UnivariateContinuousLeaf.log_likelihood)`

#### `LeafUnit.cumulative_distribution`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L374-L377`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L374-L377) (4 LOC)

```python
def cumulative_distribution(self, events: npt.NDArray)
```

**Explanation:** Evaluates `self.distribution.cumulative_distribution_function(events)` on the leaf's sliced event columns and stores the resulting array in `self.result_of_current_query` for bottom-up CDF propagation.

**Parameters:**
- `events`: `npt.NDArray`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `self.distribution.cumulative_distribution_function`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1370 (ProbabilisticCircuit.cumulative_distribution_function)`

#### `LeafUnit.probability_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L379-L382`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L379-L382) (4 LOC)

```python
def probability_of_simple_event(self, event: SimpleEvent)
```

**Explanation:** Evaluates `self.distribution.probability_of_simple_event(event)` and caches the resulting scalar probability in `self.result_of_current_query` for upward propagation by `ProbabilisticCircuit.probability_of_simple_event`.

**Parameters:**
- `event`: `SimpleEvent`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `self.distribution.probability_of_simple_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1389 (ProbabilisticCircuit.probability_of_simple_event)`

#### `LeafUnit.support`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L384-L385`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L384-L385) (2 LOC)

```python
def support(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.support`):** Calculate the support of this unit.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Mutates state: `self.result_of_current_query`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.support`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1880 (ProbabilisticCircuit.support)`

#### `LeafUnit.simplify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L387-L389`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L387-L389) (3 LOC)

```python
def simplify(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.simplify`):** Simplify the circuit by removing nodes and redirected edges that have no impact
in-place. Essentially, this method transforms the circuit into an alternating
order of sum and product units.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** The simplified circuit.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.remove_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.simplify`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1819 (ProbabilisticCircuit.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1875 (ProbabilisticCircuit.simplify)`

#### `LeafUnit.log_truncated_of_simple_event_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L391-L396`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L391-L396) (6 LOC)

```python
def log_truncated_of_simple_event_in_place(self, event: SimpleEvent, singleton_allowed: bool=False)
```

**Explanation:** Truncates `self.distribution` in place to `event.as_composite_set()` (passing `singleton_allowed`) via `self.distribution.log_truncated` and records both the truncated distribution and its log-probability via `adopt_truncation`.

**Parameters:**
- `event`: `SimpleEvent`
- `singleton_allowed`: `bool` = `False`

**Implementation Details:**
- Key calls: `self.adopt_truncation`, `self.distribution.log_truncated`, `event.as_composite_set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.UnivariateContinuousLeaf.log_truncated_of_simple_event_in_place`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.MultivariateLeaf.log_truncated_of_simple_event_in_place`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1425 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1481 (ProbabilisticCircuit.log_truncated_in_place)`

#### `LeafUnit.adopt_truncation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L398-L406`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L398-L406) (9 LOC)

```python
def adopt_truncation(self, truncation: LogTruncation) -> None
```

**Explanation:** Replace the distribution of this leaf by its truncation, whose log-probability
becomes the result of the current query.

**Parameters:**
- `truncation`: `LogTruncation` — The truncation of the distribution of this leaf.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.distribution`, `self.result_of_current_query`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:394 (LeafUnit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2402 (UnivariateContinuousLeaf.univariate_log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2560 (MultivariateLeaf.log_truncated_of_simple_event_in_place)`

#### `LeafUnit.adopt_conditioning`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L408-L416`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L408-L416) (9 LOC)

```python
def adopt_conditioning(self, conditioning: LogConditioning) -> None
```

**Explanation:** Replace the distribution of this leaf by its conditioning, whose log-likelihood
becomes the result of the current query.

**Parameters:**
- `conditioning`: `LogConditioning` — The conditioning of the distribution of this leaf.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.distribution`, `self.result_of_current_query`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:476 (LeafUnit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2498 (MultivariateLeaf.log_conditional_in_place)`

#### `LeafUnit.moment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L418-L427`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L418-L427) (10 LOC)

```python
def moment(self, order, center, variable_to_index_map)
```

**Explanation:** Computes requested moments for a `LeafUnit` by allocating a zero array sized to `len(variable_to_index_map)`. If all variables of `self.distribution` are present in `order.keys()`, queries `self.distribution.moment(order, center)` and populates each variable's slot in `self.result_of_current_query` so ancestor `ProductUnit` nodes can sum disjoint leaf vectors.

**Parameters:**
- `order`
- `center`
- `variable_to_index_map`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `set(self.distribution.variables).issubset`, `set`, `self.distribution.moment`, `order.keys`, `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.moment`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.MultivariateLeaf.moment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1858 (ProbabilisticCircuit.moment)`

#### `LeafUnit.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L429-L450`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L429-L450) (22 LOC)

```python
def sample(self, samples: npt.NDArray, variable_to_index_map: dict[Variable, int])
```

**Explanation:** Sample from the distribution and write the samples into the samples array.

During sampling each node accumulates, in `result_of_current_query`, the
indices of the rows in `samples` that are routed to it (as a list of index
arrays, one per parent contribution). This leaf draws all of its samples in a
single batched call instead of once per request.

**Parameters:**
- `samples`: `npt.NDArray` — The array to write the samples into.
- `variable_to_index_map`: `dict[Variable, int]` — The map from variables to column indices in the samples array.

**Implementation Details:**
- Key calls: `self.distribution.sample`, `len`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.sample`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1848 (ProbabilisticCircuit.sample)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_sum_unit.py:111 (test_distinct_samples_lie_in_the_support)`

#### `LeafUnit.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L452-L459`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L452-L459) (8 LOC)

```python
def marginal(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.marginal`):** Remove nodes that are not part of the marginal distribution.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `Iterable[Variable]`

**Returns:** `Self | None`

**Implementation Details:**
- Mutates state: `self.distribution`
- Key calls: `self.probabilistic_circuit.remove_node`, `self.distribution.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.marginal`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1549 (ProbabilisticCircuit.restrict_to_variables_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1777 (ProbabilisticCircuit._mixtures_of_unit_over)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_sum_unit.py:121 (test_marginal_over_all_variables_keeps_the_circuit)`

#### `LeafUnit.log_mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L461-L462`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L461-L462) (2 LOC)

```python
def log_mode(self)
```

**Explanation:** Computes the mode and its log-likelihood for `self.distribution` via `self.distribution.log_mode()` and stores the resulting `LogMode` in `self.result_of_current_query`.

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `self.distribution.log_mode`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.log_mode`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1399 (ProbabilisticCircuit.log_mode)`

#### `LeafUnit.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L464-L467`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L464-L467) (4 LOC)

```python
def to_json(self)
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `to_json`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `LeafUnit._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L470-L472`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L470-L472) (3 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `LeafUnit.log_conditional_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L474-L478`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L474-L478) (5 LOC)

```python
def log_conditional_in_place(self, point: dict[Variable, Any])
```

**Explanation:** Conditions a `LeafUnit` in place on a partial point assignment `point`. If any variable modeled by this leaf appears in `point`, delegates to `self.distribution.log_conditional(point)` and stores the conditioned distribution and log-likelihood via `adopt_conditioning`; otherwise leaves the distribution unchanged and records `0.0` (log-likelihood of 1).

**Parameters:**
- `point`: `dict[Variable, Any]`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `any`, `self.adopt_conditioning`, `self.distribution.log_conditional`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.MultivariateLeaf.log_conditional_in_place`
- Polymorphic/dynamic production references: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:583 (measure_conditioning)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:579 (measure_conditioning)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1571 (ProbabilisticCircuit._condition_leaves_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1645 (ProbabilisticCircuit.log_conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1657 (ProbabilisticCircuit.condition_on_point_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:665 (LayeredProbabilisticCircuit.log_conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:202 (TestConditioningTheLeaf.test_fixing_every_variable_while_keeping_the_structure_leaves_diracs)`

#### `LeafUnit.copy_without_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L480-L481`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L480-L481) (2 LOC)

```python
def copy_without_graph(self, memo: dict[int, Any] | None=None) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `memo`: `dict[int, Any] | None` = `None` — The objects already copied during the deep copy this copy is part of, by their id.

**Returns:** `Self` — A deep copy of this unit that belongs to no circuit.

**Implementation Details:**
- Key calls: `self.__class__`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.copy_without_graph`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1277 (ProbabilisticCircuit.add_from_subgraph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1919 (ProbabilisticCircuit.__deepcopy__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2276 (ShallowProbabilisticCircuit.from_probabilistic_circuit)`

#### `LeafUnit.replace_by_mixture`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L483-L521`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L483-L521) (39 LOC)

```python
def replace_by_mixture(self, truncations: Iterable[LogTruncation]) -> SumUnit | None
```

**Explanation:** Replaces this `LeafUnit` in its owning circuit with a normalized `SumUnit` mixing each non-zero-probability `LogTruncation` in `truncations`, wrapping each truncated distribution in a new leaf of `self.__class__`. If every truncation has probability 0, clears `self.distribution` to `None`, sets `self.result_of_current_query = -np.inf`, removes the temporary `SumUnit`, and returns `None`; otherwise rewires incoming edges to the new `SumUnit`, removes `self`, normalizes the mixture, stores `np.log(total_probability)` as its query result, and returns it.

**Contract (Docstring):** Replace this leaf by the mixture of the given truncations of its distribution,
each weighted by its probability.

**Parameters:**
- `truncations`: `Iterable[LogTruncation]` — Each truncated distribution with its log-probability.

**Returns:** `SumUnit | None` — The sum unit that replaced this leaf, or nothing if every truncation is impossible, in which case this leaf is left without a distribution.

**Implementation Details:**
- Mutates state: `self.distribution`, `self.result_of_current_query`
- Key calls: `np.log`, `result.normalize`, `self.probabilistic_circuit.remove_node`, `self.connect_incoming_edges_to`, `np.exp`, `result.add_subcircuit`, `self.__class__`, `SumUnit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2409 (UnivariateContinuousLeaf.univariate_log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2565 (MultivariateLeaf.log_truncated_of_simple_event_in_place)`

### Class `InnerUnit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L525-L565`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L525-L565) | **Bases:** `Unit`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 12 prod, 0 test

Class for inner units.

#### `InnerUnit.is_leaf`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L531-L532`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L531-L532) (2 LOC)

```python
@property
def is_leaf(self)
```

**Explanation:** Read-only property returning `False`.

**Returns:** If this unit is a leaf unit.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.is_leaf`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:222 (Unit.leaves)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1348 (ProbabilisticCircuit.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1369 (ProbabilisticCircuit.cumulative_distribution_function)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1387 (ProbabilisticCircuit.probability_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1423 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1569 (ProbabilisticCircuit._condition_leaves_in_place)`

#### `InnerUnit.forward`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L535-L536`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L535-L536) (2 LOC)

```python
@abstractmethod
def forward(self, *args, **kwargs)
```

**Explanation:** Abstract method for linear-space bottom-up evaluation on an `InnerUnit` (used by CDF, simple-event probability, and `SumUnit.moment`), aggregating child `result_of_current_query` values into `self.result_of_current_query`.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit.forward`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProductUnit.forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1381 (ProbabilisticCircuit.cumulative_distribution_function)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1392 (ProbabilisticCircuit.probability_of_simple_event)`

#### `InnerUnit.log_forward`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L539-L540`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L539-L540) (2 LOC)

```python
@abstractmethod
def log_forward(self, *args, **kwargs)
```

**Explanation:** Abstract method for log-space bottom-up evaluation on an `InnerUnit` (used by `log_likelihood`, `log_truncated_of_simple_event_in_place`, and `log_conditional_in_place`), combining child `result_of_current_query` log values into `self.result_of_current_query`.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit.log_forward`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProductUnit.log_forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1361 (ProbabilisticCircuit.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1433 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1575 (ProbabilisticCircuit._condition_leaves_in_place)`

#### `InnerUnit.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L542-L546`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L542-L546) (5 LOC)

```python
def marginal(self, *args, **kwargs) -> Self | None
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.marginal`):** Remove nodes that are not part of the marginal distribution.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** `Self | None`

**Implementation Details:**
- Key calls: `len`, `self.probabilistic_circuit.remove_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.marginal`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1549 (ProbabilisticCircuit.restrict_to_variables_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1777 (ProbabilisticCircuit._mixtures_of_unit_over)`

#### `InnerUnit._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L549-L550`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L549-L550) (2 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `InnerUnit.add_subcircuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L552-L565`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L552-L565) (14 LOC)

```python
def add_subcircuit(self, subcircuit: Unit, log_weight: float=None)
```

**Explanation:** Attaches `subcircuit` as a child of this `InnerUnit` by calling `self.probabilistic_circuit.add_edge(self, subcircuit, log_weight)` without normalizing weights (for `SumUnit`, `log_weight` stores the edge's logarithmic weight; for `ProductUnit`, it is omitted/`None`). Heavily used both internally and cross-package (e.g., `semantic_digital_twin/semantic_annotations/mixins.py` for 2D Gaussian surface sampling).

**Contract (Docstring):** Add a subcircuit to the subcircuits of this unit.

> **Note:**

    This method does not normalize the edges to the subcircuits.

Only needed if this is a sum unit

**Parameters:**
- `subcircuit`: `Unit` — The subcircuit to add.
- `log_weight`: `float` = `None` — The logarithmic weight of the subcircuit.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.add_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 34, dynamic: 34, tests: 191)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1043 (HasSupportingSurface._untruncated_2d_gaussian_sampler)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:225 (Root.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:265 (MultinomialDistribution.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:97 (StratifiedLearning.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py:108 (GaussianMixtureLearningMethod._circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:480 (JointProbabilityTree.create_leaf_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:471 (JointProbabilityTree.create_leaf_node)` (+28 more)
- Test references: `test/krrood_probabilistic_models_test/circuit_building.py:87 (mixture_of_intervals)`, `test/krrood_probabilistic_models_test/circuit_building.py:118 (mixture_of_products_of_mixtures)`, `test/krrood_probabilistic_models_test/circuit_building.py:116 (mixture_of_products_of_mixtures)`, `test/krrood_probabilistic_models_test/circuit_building.py:113 (mixture_of_products_of_mixtures)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:76 (rustworkx_mixture_of_products)` (+186 more)

### Class `SumUnit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L569-L942`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L569-L942) | **Bases:** `InnerUnit` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

A unit that mixes its subcircuits, each weighted by the probability of its edge.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_latent_variable` | `Symbolic \| None` | `None` | The latent variable of this unit.  This has to be here due to the rvalue/lvalue problem in random events.  TODO remove this when RE is fixed |

#### `SumUnit.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L583-L584`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L583-L584) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns the mathematical symbol `'⊕'` as the concise display representation of a `SumUnit`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SumUnit.representation`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L589-L590`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L589-L590) (2 LOC)

```python
@property
def representation(self) -> str
```

**Explanation:** Property returning the ASCII symbol `'+'` as an alternate string label for a `SumUnit`. Currently unreferenced in both production and test code (`UNREFERENCED`).

**Returns:** `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SumUnit.mixture_components`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L592-L593`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L592-L593) (2 LOC)

```python
def mixture_components(self) -> list[Unit]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Unit]` — Nothing, since a unit that does not mix has no components. A unit that mixes answers the subcircuits it mixes.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.mixture_components) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.mixture_components`

#### `SumUnit.log_normalization_constant`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L596-L604`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L596-L604) (9 LOC)

```python
@property
def log_normalization_constant(self) -> float
```

**Explanation:** Computes and returns the `log_normalization_constant` value via `float, logsumexp, len`.

**Returns:** `float` — `log(sum(exp(w)))` over the weights of the components this unit mixes, which is `0.0` while it mixes nothing.

**Implementation Details:**
- Key calls: `float`, `logsumexp`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.log_normalization_constant`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1746 (ProbabilisticCircuit.unnormalized_mixtures)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1744 (ProbabilisticCircuit.unnormalized_mixtures)`

#### `SumUnit.log_weighted_subcircuits`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L607-L619`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L607-L619) (13 LOC)

```python
@property
def log_weighted_subcircuits(self) -> list[tuple[float, Unit]]
```

**Explanation:** Read-only property returning `[(self.probabilistic_circuit.graph.get_edge_data(self.index, subcircuit.index), subcircuit) for subcircuit in self.subcircuits]`.

**Returns:** `list[tuple[float, Unit]]` — The weighted subcircuits of this unit.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.graph.get_edge_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 6, tests: 13)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:626 (SumUnit.weighted_leaf_products)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:651 (SumUnit.forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:658 (SumUnit.log_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:667 (SumUnit.log_forward_conditioning)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:687 (SumUnit.log_weights)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:708 (SumUnit.sample)` (+4 more)
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:205 (test_fit_without_an_improving_split_is_one_leaf)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:215 (test_fit_has_at_most_one_leaf_per_minimal_number_of_samples)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:104 (_sum_unit_weights)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:242 (test_new_column_splits_start_weights_between_own_children_and_earlier_columns)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:247 (test_new_column_splits_start_weights_between_own_children_and_earlier_columns)` (+8 more)

#### `SumUnit.weighted_leaf_products`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L621-L628`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L621-L628) (8 LOC)

```python
def weighted_leaf_products(self) -> list[WeightedLeafProduct]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[WeightedLeafProduct]` — The weighted products of leaves whose mixture is the distribution of this unit.

**Implementation Details:**
- Key calls: `WeightedLeafProduct`, `subcircuit.weighted_leaf_products`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.weighted_leaf_products`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:997 (ProductUnit.weighted_leaf_products)`

#### `SumUnit.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L631-L632`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L631-L632) (2 LOC)

```python
@property
def variables(self) -> SortedSet
```

**Explanation:** Returns the `SortedSet` of variables modeled by a smooth `SumUnit` by reading `self.subcircuits[0].variables`, relying on the smoothness invariant that all children of a sum unit share identical scope.

**Returns:** `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 41, tests: 99)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:741 (SumUnit.mount_with_interaction_terms)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:821 (SumUnit.mount_from_bayesian_network)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:578 (test_the_best_region_is_near_certain_once_truncated_to_one_branch)`, `test/krrood_probabilistic_models_test/test_copying.py:155 (test_a_deep_copy_of_a_model_shares_its_variables)`, `test/krrood_probabilistic_models_test/test_copying.py:165 (test_a_deep_copy_of_a_circuit_shares_variables_across_its_leaves)`, `test/krrood_probabilistic_models_test/test_copying.py:192 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:284 (test_variable_dependencies_to_json)` (+94 more)

#### `SumUnit.latent_variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L635-L646`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L635-L646) (12 LOC)

```python
@property
def latent_variable(self) -> Symbolic
```

**Explanation:** Dynamically constructs and caches in `_latent_variable` a `Symbolic` variable named `f'{hash(self)}.latent'` whose domain is an `IntEnum` indexing `self.subcircuits` by their hashed identities. Represents the discrete component-choice latent variable of the mixture.

**Returns:** `Symbolic`

**Implementation Details:**
- Mutates state: `self._latent_variable`
- Key calls: `Symbolic`, `Set.from_iterable`, `IntEnum`, `str`, `hash`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:743 (SumUnit.mount_with_interaction_terms)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:748 (SumUnit.mount_with_interaction_terms)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_sum_unit.py:52 (test_latent_variable_has_a_state_per_component)`

#### `SumUnit.forward`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L648-L653`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L648-L653) (6 LOC)

```python
def forward(self, *args, **kwargs)
```

**Explanation:** Computes the linear-space weighted mixture `sum_i exp(log_weight_i) * child_i.result_of_current_query` by streaming across `self.log_weighted_subcircuits` without materializing an intermediate list, storing the sum in `self.result_of_current_query`.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `np.exp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.InnerUnit.forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1381 (ProbabilisticCircuit.cumulative_distribution_function)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1392 (ProbabilisticCircuit.probability_of_simple_event)`

#### `SumUnit.log_forward`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L655-L661`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L655-L661) (7 LOC)

```python
def log_forward(self, *args, **kwargs)
```

**Explanation:** Computes the numerically stable log-space mixture `logsumexp_i (log_weight_i + child_i.result_of_current_query)` by streaming `np.logaddexp` over `self.log_weighted_subcircuits` and storing the result in `self.result_of_current_query`.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `np.logaddexp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.InnerUnit.log_forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1361 (ProbabilisticCircuit.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1433 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1575 (ProbabilisticCircuit._condition_leaves_in_place)`

#### `SumUnit.log_forward_conditioning`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L665-L674`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L665-L674) (10 LOC)

```python
def log_forward_conditioning(self, *args, **kwargs)
```

**Explanation:** Performs the Bayesian weight-update step during truncation or point conditioning on a `SumUnit`. Computes unnormalized posterior log-weights `lw + s.result_of_current_query` for every child, overwrites each outgoing edge's weight via `add_edge`, and stores `logsumexp(result, axis=0)` in `self.result_of_current_query` as the unit's log-evidence.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `logsumexp`, `zip`, `self.probabilistic_circuit.add_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1431 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1573 (ProbabilisticCircuit._condition_leaves_in_place)`

#### `SumUnit.support`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L676-L680`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L676-L680) (5 LOC)

```python
def support(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.support`):** Calculate the support of this unit.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.support`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1880 (ProbabilisticCircuit.support)`

#### `SumUnit.log_weights`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L683-L687`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L683-L687) (5 LOC)

```python
@property
def log_weights(self) -> npt.NDArray
```

**Explanation:** Read-only property returning `np.array([weight for weight, _ in self.log_weighted_subcircuits])`.

**Returns:** `npt.NDArray` — The log_weights of the subcircuits.

**Implementation Details:**
- Key calls: `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 14, tests: 14)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:601 (SumUnit.log_normalization_constant)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:882 (SumUnit.normalize)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:898 (SumUnit.is_normalized)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:211 (test_fit_has_at_most_one_piece_per_quantile)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:250 (test_from_mixture_of_overlapping_uniform_distributions)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:558 (test_optimally_partitioned_fit_is_a_deterministic_distribution)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:97 (test_the_root_weighs_one_component_per_mixture_component)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:366 (test_the_weights_sum_to_one)` (+9 more)

#### `SumUnit.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L689-L723`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L689-L723) (35 LOC)

```python
def sample(self, *args, **kwargs)
```

**Explanation:** Routes accumulated sample row indices from `self.result_of_current_query` down to this `SumUnit`'s children during top-down sampling. Concatenates all incoming parent row arrays, draws a single multinomial partition using `np.exp(log_weight)` probabilities, shuffles `rows` in place for unbiased splitting, and appends each child's contiguous slice to `subcircuit.result_of_current_query` (skipping zero-count children).

**Contract (Docstring):** Route the sample rows accumulated from this unit's parents to its subcircuits.

Every row routed to a mixture is assigned to exactly one subcircuit, drawn
according to the subcircuit weights. The rows are partitioned in a single
multinomial draw rather than once per parent request, which keeps the work
proportional to the number of samples instead of the number of paths through the
circuit.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `zip`, `subcircuit.result_of_current_query.append`, `np.random.shuffle`, `np.random.multinomial`, `len`, `np.exp`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 30)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.sample`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1848 (ProbabilisticCircuit.sample)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:925 (HasSupportingSurface.sample_points_from_surface)`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:188 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:482 (tree_of_gaussian_samples)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:69 (test_samples_are_distinct)`, `test/krrood_probabilistic_models_test/test_rx/test_sum_unit.py:111 (test_distinct_samples_lie_in_the_support)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:473 (test_round_trip_through_rustworkx_keeps_the_likelihood)` (+25 more)

#### `SumUnit.mount_with_interaction_terms`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L725-L810`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L725-L810) (86 LOC)

```python
def mount_with_interaction_terms(self, other: Self, interaction_model: ProbabilisticModel)
```

**Explanation:** Couples `self` with a disjoint-scope `SumUnit` `other` through a joint `interaction_model` over `(self.latent_variable, other.latent_variable)`, replacing each feasible child of `self` with a `ProductUnit` pairing that child with a proxy `SumUnit` over `other`'s children weighted by conditional probabilities `P(other_latent | own_latent)`. Asserts disjoint scopes and exact latent-variable match; currently unreferenced in production and tests (`UNREFERENCED`).

**Contract (Docstring):** Create a distribution that factorizes as follows:

.. math::
    p(self.latent\_variable) \cdot p(self.variables | self.latent\_variable) \cdot
    p(other.latent\_variable | self.latent\_variable) \cdot p(other.variables | other.latent\_variable)

where `self.latent_variable` and `other.latent_variable` are the results of the latent variable interpretation
of mixture models.

**Parameters:**
- `other`: `Self` — The other distribution to mount at this distribution children level.
- `interaction_model`: `ProbabilisticModel` — The interaction probabilities between both latent variables

**Implementation Details:**
- Key calls: `enumerate`, `own_latent_variable.domain.simple_sets[0].element.__class__`, `SimpleEvent.from_data({own_latent_variable: own_index}).as_composite_set`, `SimpleEvent.from_data`, `interaction_model.probability`, `ProductUnit`, `other.empty_copy`, `self.probabilistic_circuit.add_nodes_from`, `self.probabilistic_circuit.remove_edge`, `self.add_subcircuit` (+8 more)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SumUnit.mount_from_bayesian_network`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L812-L836`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L812-L836) (25 LOC)

```python
def mount_from_bayesian_network(self, other: SumUnit)
```

**Explanation:** Pairs each subcircuit of `self` one-to-one with the corresponding subcircuit of a disjoint-scope `SumUnit` `other` under a newly inserted `ProductUnit` proxy node (asserting disjoint variables and equal subcircuit counts). Note that line 834 passes `np.log(own_weight)` to `add_subcircuit` even though `log_weighted_subcircuits` already yields log-weights; currently unreferenced across the repository (`UNREFERENCED`).

**Contract (Docstring):** Mount a distribution from tge `to_probabilistic_circuit` method in bayesian networks.
The distribution is mounted as follows:

**Parameters:**
- `other`: `SumUnit` — The other distribution to mount at this distribution children level.

**Implementation Details:**
- Key calls: `zip`, `ProductUnit`, `self.probabilistic_circuit.add_node`, `self.probabilistic_circuit.remove_edge`, `self.add_subcircuit`, `np.log`, `proxy_product_node.add_subcircuit`, `len`, `set(self.variables).intersection`, `set`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SumUnit.simplify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L838-L876`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L838-L876) (39 LOC)

```python
def simplify(self)
```

**Explanation:** Simplifies a `SumUnit` in place: if it has exactly one child, redirects all incoming edges to that sole child and removes `self`; otherwise removes any `-np.inf`-weighted edges and flattens any child `SumUnit` directly into `self` by adding edges with combined log-weights `sub_weight + weight` and removing the child sum node if it becomes parentless.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.simplify`):** Simplify the circuit by removing nodes and redirected edges that have no impact
in-place. Essentially, this method transforms the circuit into an alternating
order of sum and product units.

**Returns:** The simplified circuit.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.remove_edge`, `type`, `self.add_subcircuit`, `self.probabilistic_circuit.graph.has_edge`, `self.probabilistic_circuit.in_edges`, `self.probabilistic_circuit.remove_node`, `len`, `list`, `self.probabilistic_circuit.add_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.simplify`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1819 (ProbabilisticCircuit.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1875 (ProbabilisticCircuit.simplify)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:412 (test_simplifying_one_parent_keeps_a_shared_child_for_the_other)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:414 (test_simplifying_one_parent_keeps_a_shared_child_for_the_other)`, `test/krrood_test/test_eql/test_backends.py:201 (test_underspecified_parameters_with_partly_symbolic_expression)`

#### `SumUnit.normalize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L878-L886`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L878-L886) (9 LOC)

```python
def normalize(self)
```

**Explanation:** Normalize the log_weights of the subcircuits such that they sum up to 1 inplace.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.graph.add_edge`, `logsumexp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 6, tests: 10)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:287 (ProgressiveProbabilisticCircuit.weight_root_by_sample_count)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:519 (LeafUnit.replace_by_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1516 (ProbabilisticCircuit.log_truncated_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1795 (ProbabilisticCircuit.mixture_of)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:109 (_make_mixture_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:79 (_make_mixture_template)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:782 (_make_indicator_mixture)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:839 (_make_nested_layout)`, `test/krrood_probabilistic_models_test/test_rx/test_sum_unit.py:78 (test_normalize)` (+5 more)

#### `SumUnit.is_normalized`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L888-L901`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L888-L901) (14 LOC)

```python
def is_normalized(self, tolerance: float=1e-06) -> bool
```

**Explanation:** Return True iff this SumUnit's log-weights sum to log(1) == 0.

Uses logsumexp for numerical stability, matching normalize(). An empty SumUnit
(no subcircuits) is considered normalized.

**Parameters:**
- `tolerance`: `float` = `1e-06` — Maximum absolute deviation from 0.0 permitted.

**Returns:** `bool` — True if the weights are normalised within tolerance.

**Implementation Details:**
- Key calls: `abs`, `float`, `logsumexp`, `len`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:166 (test_add_column_registers_column_below_normalized_root)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:208 (test_new_column_reads_from_earlier_column)`

#### `SumUnit.is_deterministic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L903-L916`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L903-L916) (14 LOC)

```python
def is_deterministic(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — If this unit is deterministic or not.

**Implementation Details:**
- Key calls: `itertools.combinations`, `subcircuit_a.result_of_current_query.intersection_with(other=subcircuit_b.result_of_current_query).is_empty`, `subcircuit_a.result_of_current_query.intersection_with`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 7)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2014 (ProbabilisticCircuit.is_deterministic)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:275 (test_fitted_distribution_is_deterministic)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:885 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:905 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:906 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_rx/test_product_unit.py:73 (test_is_deterministic)` (+2 more)

#### `SumUnit.log_mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L918-L932`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L918-L932) (15 LOC)

```python
def log_mode(self)
```

**Explanation:** Computes the exact MPE/mode of a deterministic `SumUnit` by maximizing `log_weight + subcircuit.result_of_current_query.log_likelihood` across all children. Unions (`|=`) the mode `Event` objects of all tied maximal children and stores `LogMode(arg_log_max, log_max)` in `self.result_of_current_query`.

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `LogMode`, `zip`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.log_mode`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1399 (ProbabilisticCircuit.log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:453 (test_mode_of_a_tree)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:626 (test_mode_of_a_deterministic_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:384 (test_mode_is_the_mean)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:626 (test_mode_of_a_truncated_gaussian)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:627 (test_mode_of_a_truncated_gaussian)`

#### `SumUnit.subcircuit_index_of_samples`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L934-L942`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L934-L942) (9 LOC)

```python
def subcircuit_index_of_samples(self, samples: npt.NDArray) -> npt.NDArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `samples`: `npt.NDArray`

**Returns:** `npt.NDArray` — the index of the subcircuit where p(sample) > 0 and None if p(sample) = 0 for all subcircuits.

**Implementation Details:**
- Key calls: `enumerate`, `subcircuit.log_likelihood`, `np.full`, `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ProductUnit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L946-L1092`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L946-L1092) | **Bases:** `InnerUnit` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 46 prod, 50 test

Decomposable Product Units for Probabilistic Circuits.

#### `ProductUnit.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L954-L955`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L954-L955) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns the mathematical symbol `'⊗'` as the concise display representation of a `ProductUnit`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProductUnit.forward`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L957-L960`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L957-L960) (4 LOC)

```python
def forward(self, *args, **kwargs)
```

**Explanation:** Computes the linear-space product of all children's `result_of_current_query` values using `math.prod` and stores the result in `self.result_of_current_query`.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `math.prod`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.InnerUnit.forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1381 (ProbabilisticCircuit.cumulative_distribution_function)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1392 (ProbabilisticCircuit.probability_of_simple_event)`

#### `ProductUnit.log_forward`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L962-L966`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L962-L966) (5 LOC)

```python
def log_forward(self, *args, **kwargs)
```

**Explanation:** Computes the log-space product by summing all children's `result_of_current_query` values along `axis=0` via `np.sum` and storing the sum in `self.result_of_current_query` (also aliased as `ProductUnit.moment` because child moment vectors occupy disjoint variable slots).

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `np.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.InnerUnit.log_forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1361 (ProbabilisticCircuit.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1433 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1575 (ProbabilisticCircuit._condition_leaves_in_place)`

#### `ProductUnit.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L971-L975`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L971-L975) (5 LOC)

```python
@property
def variables(self) -> SortedSet
```

**Explanation:** Computes the `SortedSet` of variables modeled by a `ProductUnit` by taking the union of `subcircuit.variables` across all child subcircuits.

**Returns:** `SortedSet`

**Implementation Details:**
- Key calls: `result.union`, `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 38, tests: 81)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:978 (ProductUnit.is_product_over)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:982 (ProductUnit.support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1014 (ProductUnit.log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:199 (test_restriction_keeps_the_named_variables)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:220 (test_restriction_keeps_the_distribution_of_the_variables_it_keeps)`, `test/krrood_probabilistic_models_test/test_copying.py:155 (test_a_deep_copy_of_a_model_shares_its_variables)`, `test/krrood_probabilistic_models_test/test_copying.py:165 (test_a_deep_copy_of_a_circuit_shares_variables_across_its_leaves)`, `test/krrood_probabilistic_models_test/test_copying.py:192 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)` (+76 more)

#### `ProductUnit.is_product_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L977-L978`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L977-L978) (2 LOC)

```python
def is_product_over(self, variables: SortedSet[Variable]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet[Variable]` — Variables.

**Returns:** `bool` — Whether this unit is a product unit that models all of the variables.

**Implementation Details:**
- Key calls: `variables.issubset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.is_product_over`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1672 (ProbabilisticCircuit.lowest_product_nodes_over)`

#### `ProductUnit.support`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L980-L987`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L980-L987) (8 LOC)

```python
def support(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.support`):** Calculate the support of this unit.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `support.fill_missing_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.support`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1880 (ProbabilisticCircuit.support)`

#### `ProductUnit.weighted_leaf_products`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L989-L1001`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L989-L1001) (13 LOC)

```python
def weighted_leaf_products(self) -> list[WeightedLeafProduct]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[WeightedLeafProduct]` — The weighted products of leaves whose mixture is the distribution of this unit.

**Implementation Details:**
- Key calls: `WeightedLeafProduct`, `sum`, `itertools.product`, `subcircuit.weighted_leaf_products`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.weighted_leaf_products`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:627 (SumUnit.weighted_leaf_products)`

#### `ProductUnit.is_decomposable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1003-L1009`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1003-L1009) (7 LOC)

```python
def is_decomposable(self)
```

**Explanation:** Checks whether this `ProductUnit` satisfies decomposability by testing all distinct pairs of child subcircuits for variable-set intersection, returning `False` as soon as any two children share a variable and `True` otherwise.

**Implementation Details:**
- Key calls: `enumerate`, `len`, `set(subcircuit_.variables).intersection`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1893 (ProbabilisticCircuit.is_decomposable)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:215 (test_distilled_circuit_is_a_normalized_decomposable_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:884 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:378 (test_classification_circuit_predicts_a_distribution_over_the_target)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1327 (test_conversion_of_a_learned_circuit_is_valid)`, `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:348 (test_products_of_factors_from_one_mixed_leaf_layer_are_decomposable)`

#### `ProductUnit.log_mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1011-L1020`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1011-L1020) (10 LOC)

```python
def log_mode(self)
```

**Explanation:** Computes the MPE/mode of a decomposable `ProductUnit` by padding the first child's mode event to `self.variables`, iteratively intersecting (`intersection_with`) it with every remaining child's mode event, summing their `log_likelihood` scalars, and storing the resulting `LogMode` in `self.result_of_current_query`.

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `LogMode`, `arg_log_max.intersection_with`, `arg_log_max.fill_missing_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.log_mode`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1399 (ProbabilisticCircuit.log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:453 (test_mode_of_a_tree)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:626 (test_mode_of_a_deterministic_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:384 (test_mode_is_the_mean)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:626 (test_mode_of_a_truncated_gaussian)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:627 (test_mode_of_a_truncated_gaussian)`

#### `ProductUnit.simplify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1022-L1046`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1022-L1046) (25 LOC)

```python
def simplify(self)
```

**Explanation:** Simplifies a `ProductUnit` in place: if it has a single child, redirects all incoming edges to that child and removes `self`; otherwise flattens any child `ProductUnit` by reattaching its grandchildren directly onto `self`, removing the intermediate edge, and deleting the child node if no incoming edges remain.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.simplify`):** Simplify the circuit by removing nodes and redirected edges that have no impact
in-place. Essentially, this method transforms the circuit into an alternating
order of sum and product units.

**Returns:** The simplified circuit.

**Implementation Details:**
- Key calls: `type`, `self.add_subcircuit`, `self.probabilistic_circuit.graph.has_edge`, `self.probabilistic_circuit.remove_edge`, `self.probabilistic_circuit.in_edges`, `self.probabilistic_circuit.remove_node`, `len`, `self.connect_incoming_edges_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.simplify`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1819 (ProbabilisticCircuit.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1875 (ProbabilisticCircuit.simplify)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:412 (test_simplifying_one_parent_keeps_a_shared_child_for_the_other)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:414 (test_simplifying_one_parent_keeps_a_shared_child_for_the_other)`, `test/krrood_test/test_eql/test_backends.py:201 (test_underspecified_parameters_with_partly_symbolic_expression)`

#### `ProductUnit.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1048-L1063`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1048-L1063) (16 LOC)

```python
def sample(self, *args, **kwargs)
```

**Explanation:** Routes accumulated sample row indices through a decomposable `ProductUnit` during top-down sampling. Concatenates all parent-provided row arrays in `self.result_of_current_query` (returning immediately if empty) and appends the identical `rows` array to every child's `result_of_current_query` so each child fills its disjoint variable columns.

**Contract (Docstring):** Route the sample rows accumulated from this unit's parents to its subcircuits.

A decomposable product factorizes over disjoint variables, so every sample row
is forwarded unchanged to each subcircuit; the subcircuits then fill in their
respective columns of the same rows.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `subcircuit.result_of_current_query.append`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 31)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.sample`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1848 (ProbabilisticCircuit.sample)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:925 (HasSupportingSurface.sample_points_from_surface)`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:188 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:482 (tree_of_gaussian_samples)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:135 (TestReadingTheColumnsOfTheLeaf.test_samples_land_in_the_columns_of_their_own_variables)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:69 (test_samples_are_distinct)`, `test/krrood_probabilistic_models_test/test_rx/test_product_unit.py:97 (test_distinct_samples_lie_in_the_support)` (+26 more)

#### `ProductUnit.attach_marginal_circuit`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1065-L1092`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1065-L1092) (28 LOC)

```python
def attach_marginal_circuit(self, marginal_circuit: ProbabilisticCircuit, target_circuit: ProbabilisticCircuit) -> None
```

**Explanation:** Copies a flat `marginal_circuit` (either a `SumUnit` over leaves or a single leaf) into `target_circuit` with deep-copied leaf distributions and attaches the copied root as a child of this `ProductUnit`. Currently unreferenced in production and tests (`UNREFERENCED`).

**Contract (Docstring):** Attach the root of marginal_circuit as a child of this ProductUnit, constructing
fresh nodes owned by target_circuit.

marginal() and log_truncated_in_place() return flat circuits (SumUnit -> leaves,
or a single leaf), so one level of recursion suffices to copy all nodes into
target_circuit.

**Parameters:**
- `marginal_circuit`: `ProbabilisticCircuit` — The marginal or truncated circuit whose root to attach as a child of this ProductUnit.
- `target_circuit`: `ProbabilisticCircuit` — The owning circuit for all newly created nodes.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `SumUnit`, `new_sum_unit.add_subcircuit`, `leaf`, `copy.deepcopy`, `self.add_subcircuit`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ProbabilisticCircuit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1096-L2249`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1096-L2249) | **Bases:** `GroundableCircuit[Unit]`, `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 50 test

Probabilistic Circuits as a directed, rooted, acyclic graph.

The nodes of the graph are the units of the circuit. The edges of the graph indicate
how the units are connected. The outgoing edges of a sum unit contain the log-
log_weights of the subcircuits.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graph` | `rx.PyDAG[Unit]` | `field(default_factory=lambda: rx.PyDAG(multigraph=False))` | The graph to check connectivity from. |
| `_root_cache` | `Unit \| None` | `field(init=False, default=None, repr=False, compare=False)` | Cached root unit.  Invalidated whenever the topology of the graph changes. |
| `_layers_cache` | `list[list[Unit]] \| None` | `field(init=False, default=None, repr=False, compare=False)` | Cached layers of the graph.  Invalidated whenever the topology of the graph changes. |

#### `ProbabilisticCircuit._invalidate_topology_cache`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1128-L1139`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1128-L1139) (12 LOC)

```python
def _invalidate_topology_cache(self)
```

**Explanation:** Invalidate the cached root and layers.

This must be called whenever nodes or edges are added to or removed from the
graph. Pure edge-weight updates (which do not change the topology) do not
require invalidation. The `invalidates_topology_cache` decorator calls
this automatically after a mutator; call it directly only from mutators whose
invalidation is conditional (`add_node`, `add_edge`).

**Implementation Details:**
- Mutates state: `self._layers_cache`, `self._root_cache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1212 (ProbabilisticCircuit.add_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1225 (ProbabilisticCircuit.add_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1470 (ProbabilisticCircuit.log_truncated_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1586 (ProbabilisticCircuit._condition_leaves_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2206 (ProbabilisticCircuit.replace_discrete_distribution_with_deterministic_sum)`

#### `ProbabilisticCircuit.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1141-L1147`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1141-L1147) (7 LOC)

```python
def __len__(self)
```

**Explanation:** Return the number of nodes in the graph.

**Returns:** The number of nodes in the graph.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticCircuit.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1149-L1155`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1149-L1155) (7 LOC)

```python
def __iter__(self)
```

**Explanation:** Return an iterator over the nodes in the graph.

**Returns:** An iterator over the nodes in the graph.

**Implementation Details:**
- Key calls: `iter`, `self.graph.nodes`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticCircuit.from_other`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1158-L1161`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1158-L1161) (4 LOC)

```python
@classmethod
def from_other(cls, other: Self) -> Self
```

**Explanation:** Classmethod constructor that instantiates an empty circuit of `cls` and populates it via `add_edges_and_nodes_from_circuit(other)`. Currently unreferenced in production and tests (`UNREFERENCED`).

**Parameters:**
- `other`: `Self`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `result.add_edges_and_nodes_from_circuit`, `cls`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticCircuit.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1164-L1165`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1164-L1165) (2 LOC)

```python
@property
def variables(self) -> SortedSet
```

**Explanation:** Returns the `SortedSet` of all variables modeled by the circuit by reading `self.root.variables`. Actively used cross-package in `semantic_digital_twin/semantic_annotations/mixins.py` and `experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py`.

**Returns:** `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 10, dynamic: 53, tests: 137)
- Cross-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:298 (log_likelihood)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1012 (HasSupportingSurface._2d_gaussian_sampler_from_2d_sample_space)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:397 (RustworkxCircuitToLayeredCircuitConverter.convert_with_layers)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:572 (NygaInduction.from_uniform_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:582 (NygaInduction.from_uniform_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1169 (ProbabilisticCircuit.variable_to_index_map)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1620 (ProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1653 (ProbabilisticCircuit.condition_on_point_in_place)` (+4 more)
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:152 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:156 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:70 (interval_probability)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:94 (value_event)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:566 (truncated_to)` (+132 more)

#### `ProbabilisticCircuit.variable_to_index_map`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1168-L1169`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1168-L1169) (2 LOC)

```python
@property
def variable_to_index_map(self) -> dict[Variable, int]
```

**Explanation:** Read-only property returning `{variable: index for index, variable in enumerate(self.variables)}`.

**Returns:** `dict[Variable, int]` — The index of every variable in the variables of the circuit.

**Implementation Details:**
- Key calls: `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.variable_to_index_map`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:336 (ExpectationMaximization._maximization_step)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1345 (ProbabilisticCircuit.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1365 (ProbabilisticCircuit.cumulative_distribution_function)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1838 (ProbabilisticCircuit.sample)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1856 (ProbabilisticCircuit.moment)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:161 (test_learn_updates_only_learnable_units)`

#### `ProbabilisticCircuit.layers`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1172-L1177`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1172-L1177) (6 LOC)

```python
@property
def layers(self) -> list[list[Unit]]
```

**Explanation:** Returns the cached topological layering of the circuit DAG from root to leaves (`list[list[Unit]]`), lazily computed via `rx.layers(self.graph, [self.root.index], index_output=False)` and cleared automatically whenever graph topology changes.

**Returns:** `list[list[Unit]]`

**Implementation Details:**
- Mutates state: `self._layers_cache`
- Key calls: `rx.layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (18 sites) (cross-pkg: 0, intra-pkg: 18, dynamic: 1, tests: 17)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:383 (RustworkxCircuitToLayeredCircuitConverter.convert_with_layers)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:212 (ExpectationMaximization._expectation_step)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1346 (ProbabilisticCircuit.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1366 (ProbabilisticCircuit.cumulative_distribution_function)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1385 (ProbabilisticCircuit.probability_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1399 (ProbabilisticCircuit.log_mode)` (+12 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:786 (test_truncation_of_a_gaussian_circuit_produces_truncated_gaussian_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:856 (test_the_batched_pass_keeps_the_number_of_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:857 (test_the_batched_pass_keeps_the_number_of_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:859 (test_the_batched_pass_keeps_the_number_of_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:922 (test_truncation_removes_the_impossible_nodes)` (+12 more)

#### `ProbabilisticCircuit.leaves`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1180-L1181`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1180-L1181) (2 LOC)

```python
@property
def leaves(self) -> list[LeafUnit]
```

**Explanation:** Returns all `LeafUnit` nodes reachable from the circuit root by delegating to `self.root.leaves`. Used throughout numeric transformations (`apply_translation`, `apply_scaling`), discretization, and circuit inspection.

**Returns:** `list[LeafUnit]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 3, tests: 22)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:578 (NygaInduction.from_uniform_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:587 (NygaInduction.from_uniform_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1894 (ProbabilisticCircuit.is_decomposable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2190 (ProbabilisticCircuit.replace_discrete_distribution_with_deterministic_sum)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2212 (ProbabilisticCircuit.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2220 (ProbabilisticCircuit.apply_scaling)`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:165 (test_a_deep_copy_of_a_circuit_shares_variables_across_its_leaves)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:249 (test_from_mixture_of_overlapping_uniform_distributions)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:337 (test_fit_narrows_a_given_support_to_stay_inside_it)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:507 (fitted_pieces)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:119 (_leaf_of)` (+17 more)

#### `ProbabilisticCircuit.is_valid`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1183-L1192`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1183-L1192) (10 LOC)

```python
def is_valid(self) -> bool
```

**Explanation:** Check if this graph is:

- acyclic
- connected

**Returns:** `bool` — True if the graph is valid, False otherwise.

**Implementation Details:**
- Key calls: `rx.is_directed_acyclic_graph`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (23 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 23)
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:55 (test_synthetic_fit_is_valid)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:158 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:391 (test_backdoor_adjustment_of_a_shared_cause_subcircuit_is_valid)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:96 (test_deep_copy_is_a_valid_independent_circuit)`, `test/krrood_test/test_eql/test_causal/test_relational_circuit_registry_causal.py:99 (test_registered_causal_circuit_supports_backdoor_adjustment)` (+18 more)

#### `ProbabilisticCircuit.add_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1194-L1212`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1194-L1212) (19 LOC)

```python
def add_node(self, node: Unit)
```

**Explanation:** Adds `node` to `self.graph` if it does not already belong to `self`, assigning `node.index` and `node.probabilistic_circuit = self` and invalidating the topology cache. Returns immediately as a no-op if `node` is already registered in `self`, and raises `NotImplementedError` if `node` belongs to a different circuit.

**Parameters:**
- `node`: `Unit`

**Implementation Details:**
- Key calls: `self._invalidate_topology_cache`, `self.graph.add_node`, `NotImplementedError`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:148 (Unit.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:830 (SumUnit.mount_from_bayesian_network)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1215 (ProbabilisticCircuit.add_nodes_from)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1218 (ProbabilisticCircuit.add_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1219 (ProbabilisticCircuit.add_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1963 (ProbabilisticCircuit._from_json)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:127 (test_plot_of_a_symbolic_leaf_has_traces)`

#### `ProbabilisticCircuit.add_nodes_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1214-L1215`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1214-L1215) (2 LOC)

```python
def add_nodes_from(self, units: Iterable[Unit])
```

**Explanation:** Iteratively adds every `Unit` in `units` to the circuit by invoking `self.add_node(node)` on each element.

**Parameters:**
- `units`: `Iterable[Unit]`

**Implementation Details:**
- Key calls: `self.add_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:772 (SumUnit.mount_with_interaction_terms)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1278 (ProbabilisticCircuit.add_from_subgraph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1923 (ProbabilisticCircuit.__deepcopy__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2031 (ProbabilisticCircuit.add_edges_and_nodes_from_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:65 (test_d_separation_agrees_with_networkx_on_random_graphs)`

#### `ProbabilisticCircuit.add_edge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1217-L1226`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1217-L1226) (10 LOC)

```python
def add_edge(self, parent: Unit, child: Unit, log_weight: float | None=None)
```

**Explanation:** Ensures both `parent` and `child` belong to `self` via `add_node`, conditionally invalidates the cached root and layers only when the edge does not yet exist (preserving the cache on pure log-weight updates), and writes the edge with payload `log_weight` into `self.graph`.

**Parameters:**
- `parent`: `Unit`
- `child`: `Unit`
- `log_weight`: `float | None` = `None`

**Implementation Details:**
- Key calls: `self.graph.add_edge`, `self.graph.has_edge`, `self._invalidate_topology_cache`, `self.add_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 16, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:333 (ExpectationMaximization._maximization_step)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:232 (ProgressiveProbabilisticCircuit._connect_to_earlier_columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:239 (ProgressiveProbabilisticCircuit._connect_to_earlier_columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:270 (ProgressiveProbabilisticCircuit.restrict_root_to)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:286 (ProgressiveProbabilisticCircuit.weight_root_by_sample_count)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:295 (ProgressiveProbabilisticCircuit.weight_root_by_sample_count)` (+5 more)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:224 (causal_learn_graph_of)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:121 (test_an_edge_to_a_node_the_graph_lacks_raises)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:34 (chain_graph)`, `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:34 (chain_graph)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:26 (body_graph)` (+2 more)

#### `ProbabilisticCircuit.add_edges_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1228-L1231`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1228-L1231) (4 LOC)

```python
def add_edges_from(self, edges: Iterable[tuple[Unit, Unit] | tuple[Unit, Unit, float]])
```

**Explanation:** Adds an iterable of `(parent, child)` or `(parent, child, log_weight)` tuples to the circuit by unpacking each tuple into `self.add_edge(*edge)`.

**Parameters:**
- `edges`: `Iterable[tuple[Unit, Unit] | tuple[Unit, Unit, float]]`

**Implementation Details:**
- Key calls: `self.add_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2032 (ProbabilisticCircuit.add_edges_and_nodes_from_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_sum_unit.py:92 (test_mounting_a_circuit_brings_all_its_nodes)`

#### `ProbabilisticCircuit.successors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1233-L1234`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1233-L1234) (2 LOC)

```python
def successors(self, unit: Unit) -> list[Unit]
```

**Explanation:** Returns the direct child `Unit` objects of `unit` in `self.graph` via `self.graph.successors(unit.index)`.

**Parameters:**
- `unit`: `Unit`

**Returns:** `list[Unit]`

**Implementation Details:**
- Key calls: `self.graph.successors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:155 (Unit.subcircuits)`

#### `ProbabilisticCircuit.descendants`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1236-L1237`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1236-L1237) (2 LOC)

```python
def descendants(self, unit: Unit) -> Set[Unit]
```

**Explanation:** Returns the set of all descendant `Unit` instances reachable from `unit` by translating integer node indices from `rx.descendants(self.graph, unit.index)` back into `Unit` objects.

**Parameters:**
- `unit`: `Unit`

**Returns:** `Set[Unit]`

**Implementation Details:**
- Key calls: `rx.descendants`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 3, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:64 (CircuitColumn.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:221 (Unit.leaves)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1406 (ProbabilisticCircuit.remove_unreachable_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2236 (ProbabilisticCircuit.mount)`
- Test references: `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:81 (test_ancestors_and_descendants_follow_directed_paths)`

#### `ProbabilisticCircuit.predecessors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1239-L1240`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1239-L1240) (2 LOC)

```python
def predecessors(self, unit: Unit) -> list[InnerUnit]
```

**Explanation:** Returns the list of direct parent `InnerUnit` instances of `unit` via `self.graph.predecessors(unit.index)`.

**Parameters:**
- `unit`: `Unit`

**Returns:** `list[InnerUnit]`

**Implementation Details:**
- Key calls: `self.graph.predecessors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:162 (Unit.parents)`

#### `ProbabilisticCircuit.remove_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1243-L1246`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1243-L1246) (4 LOC)

```python
@invalidates_topology_cache
def remove_node(self, unit: Unit)
```

**Explanation:** Removes `unit` from `self.graph` by its index, resets `unit.index = None` and `unit.probabilistic_circuit = None`, and unconditionally invalidates the topology cache via `@invalidates_topology_cache`.

**Parameters:**
- `unit`: `Unit`

**Implementation Details:**
- Key calls: `self.graph.remove_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 7, tests: 10)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:389 (LeafUnit.simplify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:455 (LeafUnit.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:513 (LeafUnit.replace_by_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:517 (LeafUnit.replace_by_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:544 (InnerUnit.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:848 (SumUnit.simplify)` (+7 more)
- Test references: `test/cramph_test/test_statechart/test_node_ownership.py:266 (test_a_refused_removal_leaves_the_statechart_usable)`, `test/cramph_test/test_statechart/test_node_ownership.py:377 (test_a_framework_follows_the_owner_removing_a_child_and_its_parent)`, `test/cramph_test/test_statechart/test_node_ownership.py:376 (test_a_framework_follows_the_owner_removing_a_child_and_its_parent)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:416 (TestHeartbeatWhileNodeIsBusy.test_a_client_keeps_announcing_itself_while_its_node_is_busy)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:280 (ControllerManagerMimics.stop)` (+5 more)

#### `ProbabilisticCircuit.remove_nodes_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1248-L1249`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1248-L1249) (2 LOC)

```python
def remove_nodes_from(self, units: Iterable[Unit])
```

**Explanation:** Removes every `Unit` in `units` from the circuit by calling `self.remove_node(unit)` on each element.

**Parameters:**
- `units`: `Iterable[Unit]`

**Implementation Details:**
- Key calls: `self.remove_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1408 (ProbabilisticCircuit.remove_unreachable_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1488 (ProbabilisticCircuit.log_truncated_in_place)`

#### `ProbabilisticCircuit.remove_edge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1252-L1253`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1252-L1253) (2 LOC)

```python
@invalidates_topology_cache
def remove_edge(self, parent: Unit, child: Unit)
```

**Explanation:** Deletes the directed edge from `parent.index` to `child.index` in `self.graph` and invalidates the cached root and layers via `@invalidates_topology_cache`.

**Parameters:**
- `parent`: `Unit`
- `child`: `Unit`

**Implementation Details:**
- Key calls: `self.graph.remove_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 5, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:192 (MarkovChainDistributionTemplate._point_root_at_hidden_markov_chain)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:777 (SumUnit.mount_with_interaction_terms)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:833 (SumUnit.mount_from_bayesian_network)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:874 (SumUnit.simplify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:857 (SumUnit.simplify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1044 (ProductUnit.simplify)` (+1 more)

#### `ProbabilisticCircuit.remove_edges_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1255-L1256`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1255-L1256) (2 LOC)

```python
def remove_edges_from(self, edges: Iterable[tuple[Unit, Unit]])
```

**Explanation:** Removes an iterable of `(parent, child)` edge pairs from the circuit by calling `self.remove_edge(*edge)` on each pair.

**Parameters:**
- `edges`: `Iterable[tuple[Unit, Unit]]`

**Implementation Details:**
- Key calls: `self.remove_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1165 (ClassDiagram.inheritance_subgraph)`

#### `ProbabilisticCircuit.in_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1258-L1266`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1258-L1266) (9 LOC)

```python
def in_edges(self, unit: Unit) -> list[tuple[Unit, Unit, float | None]]
```

**Explanation:** Returns all incoming edges of `unit` as `(parent_unit, unit, edge_data)` triples by resolving parent node indices from `self.graph.in_edges(unit.index)` to `Unit` objects.

**Parameters:**
- `unit`: `Unit`

**Returns:** `list[tuple[Unit, Unit, float | None]]`

**Implementation Details:**
- Key calls: `self.graph.get_node_data`, `self.graph.in_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 7, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:245 (Unit.connect_incoming_edges_to)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:843 (SumUnit.simplify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:875 (SumUnit.simplify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1045 (ProductUnit.simplify)`

#### `ProbabilisticCircuit.add_from_subgraph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1269-L1288`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1269-L1288) (20 LOC)

```python
@invalidates_topology_cache
def add_from_subgraph(self, subgraph: rx.PyDAG[Unit]) -> dict[int, Unit]
```

**Explanation:** Add nodes and edges from a subgraph to this circuit.

**Parameters:**
- `subgraph`: `rx.PyDAG[Unit]` — The subgraph to add nodes from.

**Returns:** `dict[int, Unit]` — A dictionary mapping the node indices in the subgraph to the new units in this circuit.

**Implementation Details:**
- Key calls: `self.graph.add_edge`, `subgraph.get_node_data`, `subgraph.get_edge_data`, `subgraph.edge_list`, `self.add_nodes_from`, `new_nodes.values`, `node.copy_without_graph`, `subgraph.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1507 (ProbabilisticCircuit.log_truncated_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2241 (ProbabilisticCircuit.mount)`

#### `ProbabilisticCircuit.nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1290-L1296`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1290-L1296) (7 LOC)

```python
def nodes(self) -> list[Unit]
```

**Explanation:** Return an iterator over the nodes.

**Returns:** `list[Unit]` — An iterator over the nodes.

**Implementation Details:**
- Key calls: `self.graph.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 27, tests: 61)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1438 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1745 (ProbabilisticCircuit.unnormalized_mixtures)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1919 (ProbabilisticCircuit.__deepcopy__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1941 (ProbabilisticCircuit.to_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2249 (ProbabilisticCircuit.__repr__)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:111 (test_structure)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:113 (test_structure)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:102 (TrueGraph.maximal_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:141 (test_possibly_causal_paths_equal_every_qualifying_sequence_of_nodes)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:236 (test_a_declared_set_that_fails_the_criterion_is_refused_with_its_reason)` (+56 more)

#### `ProbabilisticCircuit.edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1298-L1306`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1298-L1306) (9 LOC)

```python
def edges(self) -> list[tuple[Unit, Unit, float | None]]
```

**Explanation:** Materializes every directed edge in `self.graph` as a `(parent_unit, child_unit, edge_data)` triple by iterating over `self.graph.edge_list()`.

**Returns:** `list[tuple[Unit, Unit, float | None]]`

**Implementation Details:**
- Key calls: `self.graph.get_edge_data`, `self.graph.edge_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 10, tests: 33)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1943 (ProbabilisticCircuit.to_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2249 (ProbabilisticCircuit.__repr__)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:112 (test_structure)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:155 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:236 (test_visibility_agrees_with_causal_learn_on_every_directed_edge)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:294 (test_the_representative_turns_circles_into_tails_without_new_colliders)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:317 (test_the_representative_of_a_nondirected_triangle_is_a_directed_acyclic_graph)` (+28 more)

#### `ProbabilisticCircuit.in_degree`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1308-L1309`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1308-L1309) (2 LOC)

```python
def in_degree(self, unit: Unit)
```

**Explanation:** Returns the number of incoming edges to `unit` by delegating to `self.graph.in_degree(unit.index)`.

**Parameters:**
- `unit`: `Unit`

**Implementation Details:**
- Key calls: `self.graph.in_degree`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:168 (DirectedAcyclicGraph.in_degree)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1331 (ProbabilisticCircuit.root)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:93 (InteractiveGraphVisualizer._layered_positions)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:835 (World.root)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:93 (test_a_long_undirected_chain_has_one_member_graph_per_source)`

#### `ProbabilisticCircuit.has_edge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1311-L1312`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1311-L1312) (2 LOC)

```python
def has_edge(self, parent: Unit, child: Unit) -> bool
```

**Explanation:** Checks whether a directed edge currently exists from `parent` to `child` in `self.graph` via `self.graph.has_edge(parent.index, child.index)`.

**Parameters:**
- `parent`: `Unit`
- `child`: `Unit`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.graph.has_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 5)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:170 (ConversionOrder._order_held_before_holder)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:176 (DirectedAcyclicGraph.has_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:871 (SumUnit.simplify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1041 (ProductUnit.simplify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1224 (ProbabilisticCircuit.add_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2175 (ProbabilisticCircuit.nodes_weights)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:165 (test_add_column_registers_column_below_normalized_root)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:206 (test_new_column_reads_from_earlier_column)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:207 (test_new_column_reads_from_earlier_column)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:225 (test_new_column_reads_from_every_earlier_column)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:285 (test_new_column_without_earlier_column_share_is_independent_of_earlier_columns)`

#### `ProbabilisticCircuit.root`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1315-L1342`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1315-L1342) (28 LOC)

```python
@property
def root(self) -> Unit
```

**Explanation:** Returns the unique root `Unit` (the node with `in_degree == 0`), caching the result in `_root_cache` until graph topology changes. Scans `self.graph.node_indices()` to avoid unnecessary node-list allocation, raising `ValueError` if zero or more than one root exists.

**Contract (Docstring):** The root of the circuit is the node with in-degree 0.

This is the output node, that will perform the final computation.

**Returns:** `Unit` — The root of the circuit.

**Implementation Details:**
- Mutates state: `self._root_cache`
- Key calls: `len`, `ValueError`, `self.graph.node_indices`, `self.graph.in_degree`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (25 sites) (cross-pkg: 0, intra-pkg: 25, dynamic: 71, tests: 146)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:392 (RustworkxCircuitToLayeredCircuitConverter.convert_with_layers)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:210 (ExpectationMaximization._expectation_step)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:146 (MarkovChainDistributionTemplate._mount_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:147 (MarkovChainDistributionTemplate._mount_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1082 (ProductUnit.attach_marginal_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1165 (ProbabilisticCircuit.variables)` (+19 more)
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:402 (test_a_rounded_cause_region_is_intervened_on_with_a_branch_per_region)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:403 (test_a_rounded_cause_region_is_intervened_on_with_a_branch_per_region)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:198 (test_leaf_node_splits_continuous_variables_with_their_split_penalty)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:204 (test_fit_without_an_improving_split_is_one_leaf)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:205 (test_fit_without_an_improving_split_is_one_leaf)` (+141 more)

#### `ProbabilisticCircuit.log_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1344-L1362`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1344-L1362) (19 LOC)

```python
def log_likelihood(self, *, events: npt.NDArray) -> npt.NDArray
```

**Explanation:** Evaluates batched log-likelihoods for `events` (shape `(#events, #variables)`) in a single bottom-up pass over `reversed(self.layers)`. Slices each `LeafUnit`'s variable columns via `variable_to_index_map` and calls `unit.log_likelihood`, invokes `unit.log_forward()` on every `InnerUnit`, and returns `self.root.result_of_current_query`; actively used cross-package in Gaussian mixture and layered-circuit speed benchmarks.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`):** Calculate the log-likelihood of an event.

Check the documentation of `likelihood` for more information.

**Parameters:**
- `events`: `npt.NDArray` — The full evidence event with shape (#events, #variables)

**Returns:** `npt.NDArray` — The log-likelihood of the event with shape (#events).

**Implementation Details:**
- Key calls: `reversed`, `unit.log_likelihood`, `unit.log_forward`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 5, tests: 98)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`
- Cross-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:299 (log_likelihood)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:293 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:356 (measure_query_durations)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:206 (ExpectationMaximization._expectation_step)`
- Test references: `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:124 (test_rustworkx_circuit_converts_into_the_same_layered_distribution)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:123 (test_rustworkx_circuit_converts_into_the_same_layered_distribution)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:147 (test_region_graph_circuit_converts_into_the_same_rustworkx_distribution)`, `test/krrood_probabilistic_models_test/test_copying.py:189 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_copying.py:196 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)` (+93 more)

#### `ProbabilisticCircuit.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1364-L1382`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1364-L1382) (19 LOC)

```python
def cumulative_distribution_function(self, events: npt.NDArray) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`):** Calculate the cumulative distribution function of an event-array.

The event belongs to the class of full evidence queries.

> **Note:** The cdf only exists if all variables are continuous or integers.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `npt.NDArray` — The array of full evidence events. The shape of the array has to be (n, len(self.variables)).

**Returns:** `npt.NDArray` — The cumulative distribution function of the event as an array of shape (n,).

**Implementation Details:**
- Key calls: `reversed`, `unit.cumulative_distribution`, `unit.forward`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:518 (test_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:280 (test_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:604 (test_queries_of_a_truncated_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:603 (test_queries_of_a_truncated_circuit)`

#### `ProbabilisticCircuit.probability_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1384-L1393`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1384-L1393) (10 LOC)

```python
def probability_of_simple_event(self, event: SimpleEvent) -> float
```

**Explanation:** Computes the exact probability of a single `SimpleEvent` by running a bottom-up pass over `reversed(self.layers)` that calls `unit.probability_of_simple_event(event)` on leaves and `unit.forward()` on inner units, returning `self.root.result_of_current_query`. Actively used cross-package in `experiments/probabilistic_model_experiments` benchmarks.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`):** Calculate the probability of a simple event.

The event belongs to the class of marginal queries.

> **Note:** You can read more about queries of this class in Definition 11 in :cite:p:`choi2020probabilistic`
    or watch the `video tutorial <https://youtu.be/2RAG5-L9R70?si=8aEGIqmoDTiUR2u6&t=1089>`_.
    :cite:p:`youtube2020probabilistic`

**Parameters:**
- `event`: `SimpleEvent` — The event.

**Returns:** `float` — The probability of the event.

**Implementation Details:**
- Key calls: `reversed`, `unit.probability_of_simple_event`, `unit.forward`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 0, tests: 12)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:313 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:381 (measure_query_durations)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:607 (NygaInduction.from_uniform_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2462 (UnivariateDiscreteLeaf.from_mixture)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:381 (test_classification_circuit_predicts_a_distribution_over_the_target)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:564 (test_probability_of_a_simple_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:590 (test_probability_of_a_mixed_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1043 (test_conditioning_on_an_integer_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1041 (test_conditioning_on_an_integer_variable)` (+7 more)

#### `ProbabilisticCircuit.log_mode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1395-L1400`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1395-L1400) (6 LOC)

```python
def log_mode(self, check_determinism: bool=True) -> LogMode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `check_determinism`: `bool` = `True` — Whether to check that the circuit is deterministic.

**Returns:** `LogMode` — The mode of the circuit and its log-likelihood.

**Implementation Details:**
- Key calls: `unit.log_mode`, `reversed`, `self.is_deterministic`, `IntractableError`
- Raises: `IntractableError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.log_mode, krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.log_mode`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:453 (test_mode_of_a_tree)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:626 (test_mode_of_a_deterministic_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:384 (test_mode_is_the_mean)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:626 (test_mode_of_a_truncated_gaussian)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:627 (test_mode_of_a_truncated_gaussian)`

#### `ProbabilisticCircuit.remove_unreachable_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1402-L1408`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1402-L1408) (7 LOC)

```python
def remove_unreachable_nodes(self, root: Unit)
```

**Explanation:** Remove all nodes that are not reachable from the root.

**Parameters:**
- `root`: `Unit`

**Implementation Details:**
- Key calls: `self.remove_nodes_from`, `set`, `self.graph.nodes`, `self.descendants`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:179 (BayesianNetwork.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:108 (MarkovChainDistributionTemplate.ground)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1446 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1555 (ProbabilisticCircuit.restrict_to_variables_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1591 (ProbabilisticCircuit._condition_leaves_in_place)`

#### `ProbabilisticCircuit.log_truncated_of_simple_event_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1410-L1450`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1410-L1450) (41 LOC)

```python
def log_truncated_of_simple_event_in_place(self, simple_event: SimpleEvent, singleton_allowed: bool=False) -> LogTruncation[Self]
```

**Explanation:** Truncates the circuit in place to a single `SimpleEvent` (optionally permitting continuous singletons when `singleton_allowed=True`). Runs a bottom-up pass calling `unit.log_truncated_of_simple_event_in_place` on leaves, `log_forward_conditioning` on `SumUnit` nodes, and `log_forward` on `ProductUnit` nodes; removes every node with `-np.inf` evidence (returning `LogTruncation.impossible()` if the root is pruned), deletes unreachable nodes, simplifies, normalizes, and returns `LogTruncation(self, root.result_of_current_query)`.

**Contract (Docstring):** Construct the truncated circuit from a simple event.

**Parameters:**
- `simple_event`: `SimpleEvent` — The simple event to condition on.
- `singleton_allowed`: `bool` = `False` — Whether to allow singletons in the simple sets of the event.

**Returns:** `LogTruncation[Self]` — The truncated circuit and the log-probability of the event

**Implementation Details:**
- Key calls: `LogTruncation`, `self.normalize`, `self.simplify`, `self.remove_unreachable_nodes`, `set`, `self.graph.nodes`, `LogTruncation.impossible`, `self.remove_node`, `self.nodes`, `reversed` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1475 (ProbabilisticCircuit.log_truncated_in_place)`

#### `ProbabilisticCircuit.log_truncated_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1452-L1517`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1452-L1517) (66 LOC)

```python
def log_truncated_in_place(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[Self]
```

**Explanation:** Truncates the circuit in place to an arbitrary composite `Event`. Clears the graph and returns `LogTruncation.impossible()` for an empty event, delegates directly to `log_truncated_of_simple_event_in_place` for single-box events, and for multi-box events deep-copies and truncates `self` per disjoint simple set, discards impossible branches, rebuilds `self` as a normalized root `SumUnit` over surviving branch subgraphs, and returns the total `logsumexp` log-probability. Actively used cross-package.

**Contract (Docstring):** Truncate the circuit to an Event in place.

A composite event is handled by truncating a deep copy of the circuit to each of
its (disjoint) simple sets and combining the results into a normalized mixture.

**Parameters:**
- `event`: `Event` — The event to condition on.
- `singleton_allowed`: `bool` = `False` — Whether to allow singletons in the simple sets of the event.

**Returns:** `LogTruncation[Self]` — The truncated circuit and the log-probability of the event, or ``(None, -inf)`` if the event has zero probability.

**Implementation Details:**
- Key calls: `LogTruncation`, `result.normalize`, `logsumexp`, `np.array`, `result.probabilistic_circuit.add_from_subgraph`, `result.add_subcircuit`, `SumUnit`, `len`, `LogTruncation.impossible`, `self.remove_nodes_from` (+9 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 4, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1013 (HasSupportingSurface._2d_gaussian_sampler_from_2d_sample_space)`

#### `ProbabilisticCircuit.log_truncated`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1519-L1523`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1519-L1523) (5 LOC)

```python
def log_truncated(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[Self]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`):** Calculate the truncated distribution P(*| event) and the probability of the
event.

Check the documentation of `truncated` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `Event` — The event to condition on.
- `singleton_allowed`: `bool` = `False` — If True, allow singletons in the event.

**Returns:** `LogTruncation[Self]` — The truncated distribution and the log-probability of the event.

**Implementation Details:**
- Key calls: `result.log_truncated_in_place`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:251 (TestConditioningATruncatedLeaf.truncated_circuit)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:329 (TestTruncatingTheLeaf.test_an_event_of_several_boxes_is_the_mixture_of_the_boxes)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:356 (TestTruncatingTheLeaf.test_an_event_of_one_box_confines_the_leaf)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:329 (test_truncation_of_mixed_leaves_reports_the_probability_of_the_event)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:338 (test_truncation_of_mixed_leaves_places_all_mass_inside_the_event)` (+4 more)

#### `ProbabilisticCircuit.marginal_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1525-L1530`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1525-L1530) (6 LOC)

```python
def marginal_in_place(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.marginal_in_place`):** Marginalize the circuit to the variables in place.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to keep.

**Returns:** `Self | None` — The marginalized circuit, or `None` if it keeps no variable.

**Implementation Details:**
- Key calls: `self.simplify`, `self.restrict_to_variables_in_place`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.marginal_in_place`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1622 (ProbabilisticCircuit.log_conditional_in_place)`

#### `ProbabilisticCircuit.restrict_to_variables_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1532-L1556`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1532-L1556) (25 LOC)

```python
def restrict_to_variables_in_place(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation:** Marginalizes the circuit down to `variables` in place by calling `node.marginal(variables)` bottom-up across `reversed(self.layers)` and pruning unreachable nodes, deliberately omitting the trailing `simplify()` call. Preserves nested `SumUnit` boundaries required by structural checks like `CausalCircuit.verify_support_determinism` and relational grounding; returns `None` if no requested variable is modeled.

**Contract (Docstring):** Restrict the circuit to variables in place, without `simplify()`'s same-type
merge.

`marginal_in_place` is this plus a trailing `simplify()` call: that call
flattens nested SumUnits into their parent, which leaves the represented
distribution unchanged but can erase branch boundaries a caller relies on -- for
instance `CausalCircuit.verify_support_determinism` inspecting whether a
support-deterministic circuit's own branches stay disjoint.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to keep.

**Returns:** `Self | None` — `self`, or `None` if none of `variables` are modeled.

**Implementation Details:**
- Key calls: `self.remove_unreachable_nodes`, `node.marginal`, `reversed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1526 (ProbabilisticCircuit.marginal_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1687 (ProbabilisticCircuit.remove_variables_in_place)`

#### `ProbabilisticCircuit._condition_leaves_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1558-L1592`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1558-L1592) (35 LOC)

```python
def _condition_leaves_in_place(self, point: dict[Variable, Any]) -> Unit | None
```

**Explanation:** Executes the core bottom-up point-conditioning pass on `self` without marginalizing or restructuring surviving units. Evaluates `log_conditional_in_place(point)` on leaves, updates `SumUnit` edge log-weights via `log_forward_conditioning`, sums log-likelihoods on `ProductUnit` nodes, removes all `-np.inf` nodes and invalidates the topology cache, and returns the surviving `root` (after pruning unreachable nodes) or `None` if the point is impossible.

**Contract (Docstring):** Push `point` into every leaf and sum unit's own forward pass, in place, and
drop whatever that leaves with zero probability. Every unit that survives stays
exactly where it was: this alone neither marginalizes, merges nor moves a unit.

**Parameters:**
- `point`: `dict[Variable, Any]` — The value to condition each of the given variables on.

**Returns:** `Unit | None` — The surviving root, or `None` if `point` has no probability.

**Implementation Details:**
- Key calls: `self.remove_unreachable_nodes`, `self.graph.nodes`, `self._invalidate_topology_cache`, `self.graph.remove_node`, `reversed`, `unit.log_conditional_in_place`, `isinstance`, `unit.log_forward_conditioning`, `unit.log_forward`, `NotImplementedError`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1609 (ProbabilisticCircuit.log_conditional_in_place)`

#### `ProbabilisticCircuit.log_conditional_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1594-L1641`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1594-L1641) (48 LOC)

```python
def log_conditional_in_place(self, point: dict[Variable, Any], preserve_structure: bool=False) -> LogConditioning[Self]
```

**Explanation:** Conditions the circuit in place on a partial point assignment `point` and returns `LogConditioning(self, log_probability)` (or `LogConditioning.impossible()` if zero probability). When `preserve_structure=True`, simply normalizes surviving sum units in place; otherwise marginalizes out conditioned variables, attaches fresh `make_dirac` leaves under a new `ProductUnit` root alongside the remaining subcircuit, simplifies, and normalizes.

**Contract (Docstring):** Condition the circuit on a point, in place.

**Parameters:**
- `point`: `dict[Variable, Any]` — The value to condition each of the given variables on.
- `preserve_structure`: `bool` = `False` — Skip the rebuild below, which marginalizes the conditioned variables out and simplifies -- like `marginal_in_place`, unlike `restrict_to_variables_in_place`, flattening nested sums and erasing which branch a unit belonged to. Keeps that structure, at the cost of leaving the conditioned variables' point leaves in place.

**Returns:** `LogConditioning[Self]` — The conditioned circuit, or `None` if the point has no probability, and the point's log-likelihood.

**Implementation Details:**
- Key calls: `LogConditioning`, `self.normalize`, `self.simplify`, `point.items`, `new_root.add_subcircuit`, `leaf`, `make_dirac`, `len`, `ProductUnit`, `self.marginal_in_place` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1660 (ProbabilisticCircuit.condition_on_point_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:202 (TestConditioningTheLeaf.test_fixing_every_variable_while_keeping_the_structure_leaves_diracs)`

#### `ProbabilisticCircuit.log_conditional`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1643-L1645`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1643-L1645) (3 LOC)

```python
def log_conditional(self, point: dict[Variable, Any]) -> LogConditioning[Self]
```

**Explanation:** Non-mutating point conditioning that deep-copies `self` and delegates to `log_conditional_in_place(point)`. Actively used cross-package.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`):** Calculate the conditioned distribution P(*| point) and the probability of the
event. Check the documentation of `conditional` for more information.

**Parameters:**
- `point`: `dict[Variable, Any]` — A partial point to calculate the conditioned distribution on.

**Returns:** `LogConditioning[Self]` — The conditioned distribution and the log-likelihood of the point.

**Implementation Details:**
- Key calls: `result.log_conditional_in_place`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 19)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:435 (GaussianMixtureBenchmark.measure_conditioning)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:165 (TestConditioningTheLeaf.test_a_circuit_of_only_the_leaf_answers_what_the_distribution_cannot)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:179 (TestConditioningTheLeaf.test_fixing_every_variable_of_the_leaf_leaves_a_dirac_on_each)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:191 (TestConditioningTheLeaf.test_fixing_every_variable_keeps_the_rest_of_the_circuit)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:218 (TestConditioningTheLeaf.test_fixing_some_variables_of_the_leaf_leaves_the_gaussian_conditional)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:219 (TestConditioningTheLeaf.test_fixing_some_variables_of_the_leaf_leaves_the_gaussian_conditional)` (+14 more)

#### `ProbabilisticCircuit.condition_on_point_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1649-L1661`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1649-L1661) (13 LOC)

```python
def condition_on_point_in_place(self, point: PartialPointType) -> bool
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.condition_on_point_in_place`):** Condition the circuit on a point in place, keeping its structure. Variables of
the point that the circuit does not model are ignored.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `point`: `PartialPointType` — The point.

**Returns:** `bool` — Whether the point is possible. An impossible point leaves the circuit unchanged.

**Implementation Details:**
- Key calls: `self.log_conditional_in_place`, `self.marginal(point).log_conditional_in_place`, `self.marginal`, `point.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.condition_on_point_in_place`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1727 (ProbabilisticCircuit._mounted_product)`

#### `ProbabilisticCircuit.lowest_product_nodes_over`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1663-L1677`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1663-L1677) (15 LOC)

```python
def lowest_product_nodes_over(self, variables: SortedSet[Variable]) -> list[ProductUnit]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables every returned node must model.

**Returns:** `list[ProductUnit]` — The product nodes that model all of the variables and have no such node below them, so none of them is an ancestor of another.

**Implementation Details:**
- Key calls: `reversed`, `node.is_product_over`, `found_nodes.append`, `ancestor_indices.add`, `ancestor_indices.update`, `rx.ancestors`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.lowest_product_nodes_over) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.lowest_product_nodes_over`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:136 (test_groundable_circuits_return_nodes_of_their_node_type)`

#### `ProbabilisticCircuit.subcircuit_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1679-L1682`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1679-L1682) (4 LOC)

```python
def subcircuit_at(self, node: Unit) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `Unit` — A node of the circuit.

**Returns:** `Self` — The circuit rooted at the node.

**Implementation Details:**
- Key calls: `result.mount`, `self.__class__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.subcircuit_at`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1692 (ProbabilisticCircuit.root_mixture_components)`

#### `ProbabilisticCircuit.remove_variables_in_place`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1684-L1688`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1684-L1688) (5 LOC)

```python
def remove_variables_in_place(self, variables: SortedSet[Variable], nodes: list[ProductUnit]) -> list[ProductUnit]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.remove_variables_in_place`):** Marginalize variables out of the circuit in place, keeping its structure.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables to remove.
- `nodes`: `list[ProductUnit]` — Nodes of the circuit to keep track of.

**Returns:** `list[ProductUnit]` — The nodes in the marginalized circuit.

**Implementation Details:**
- Key calls: `self.restrict_to_variables_in_place`, `SortedSet`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.remove_variables_in_place) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.remove_variables_in_place`

#### `ProbabilisticCircuit.root_mixture_components`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1690-L1694`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1690-L1694) (5 LOC)

```python
def root_mixture_components(self) -> list[Self]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Self]` — The circuits that the root of the circuit mixes, or nothing if the root does not mix.

**Implementation Details:**
- Key calls: `self.subcircuit_at`, `self.root.mixture_components`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.root_mixture_components`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:496 (ExchangeablePartGrounder._distinct_component_regions)`

#### `ProbabilisticCircuit.multiply_nodes_by_mixtures`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1696-L1716`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1696-L1716) (21 LOC)

```python
def multiply_nodes_by_mixtures(self, nodes: list[ProductUnit], products: ProductsOfCopies, log_weights: DenseEdgeValues | None)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.multiply_nodes_by_mixtures`):** Make product nodes of the circuit multiply mixtures of products, in place.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `nodes`: `list[ProductUnit]` — The product nodes.
- `products`: `ProductsOfCopies` — The products.
- `log_weights`: `DenseEdgeValues | None` — The weight of every product in the mixture of every node, shape (#nodes, #products), `-inf` where a node does not use a product. `None` if there is one product, which every node multiplies.

**Implementation Details:**
- Key calls: `zip`, `SumUnit`, `node.add_subcircuit`, `sum_unit.add_subcircuit`, `float`, `sum_unit.normalize`, `self._mounted_product`, `range`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.multiply_nodes_by_mixtures) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.multiply_nodes_by_mixtures`

#### `ProbabilisticCircuit._mounted_product`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1718-L1736`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1718-L1736) (19 LOC)

```python
def _mounted_product(self, products: ProductsOfCopies, index: int) -> ProductUnit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `products`: `ProductsOfCopies` — The products.
- `index`: `int` — The index of a product.

**Returns:** `ProductUnit` — The root of the product, mounted into this circuit.

**Implementation Details:**
- Key calls: `root.add_subcircuit`, `self.mount`, `products.point_masses.items`, `leaf`, `make_dirac`, `copy.deepcopy`, `conditioned.condition_on_point_in_place`, `conditioned.restrict_to_variables_in_place`, `conditioned.update_variables`, `ProductUnit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1703 (ProbabilisticCircuit.multiply_nodes_by_mixtures)`

#### `ProbabilisticCircuit.unnormalized_mixtures`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1740-L1747`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1740-L1747) (8 LOC)

```python
def unnormalized_mixtures(self, tolerance: float=1e-06) -> list[UnnormalizedMixture[Unit]]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.unnormalized_mixtures`):** Find the mixtures whose component weights do not sum to one.

A mixture of no component counts as normalized.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `tolerance`: `float` = `1e-06` — How far the logarithmic weights of a mixture may sum away from zero.

**Returns:** `list[UnnormalizedMixture[Unit]]` — Every mixture of the circuit that is not normalized.

**Implementation Details:**
- Key calls: `UnnormalizedMixture`, `self.nodes`, `abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.unnormalized_mixtures`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:382 (CausalCircuit._check_mixtures_normalized)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:95 (test_a_normalized_circuit_reports_no_unnormalized_mixture)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:103 (test_an_unnormalized_mixture_is_reported_with_what_its_weights_sum_to)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:110 (test_a_mixture_within_the_tolerance_is_not_reported)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:116 (test_a_circuit_of_one_leaf_has_no_mixture_to_report)`

#### `ProbabilisticCircuit.mixtures_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1749-L1758`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1749-L1758) (10 LOC)

```python
def mixtures_over(self, variables: SortedSet[Variable]) -> list[MixtureOverVariable[Unit]]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.mixtures_over`):** Read what every component of every mixture models of some variables.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables to read the mixtures through.

**Returns:** `list[MixtureOverVariable[Unit]]` — Every mixture of the circuit that mixes at least two components, once per variable it models.

**Implementation Details:**
- Key calls: `self._mixtures_of_unit_over`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.mixtures_over`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:453 (CausalCircuit._check_support_disjointness)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:161 (test_a_mixture_of_one_component_is_not_reported)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:168 (test_a_variable_the_circuit_does_not_model_reports_nothing)`

#### `ProbabilisticCircuit._mixtures_of_unit_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1760-L1783`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1760-L1783) (24 LOC)

```python
def _mixtures_of_unit_over(self, unit: Unit, variables: SortedSet[Variable]) -> list[MixtureOverVariable[Unit]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `unit`: `Unit` — The unit to read.
- `variables`: `SortedSet[Variable]` — The variables to read it through.

**Returns:** `list[MixtureOverVariable[Unit]]` — One report per variable the unit models, or nothing if it mixes fewer than two components.

**Implementation Details:**
- Key calls: `MixtureOverVariable`, `component.result_of_current_query.marginal`, `len`, `unit.mixture_components`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1757 (ProbabilisticCircuit.mixtures_over)`

#### `ProbabilisticCircuit.mixture_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1788-L1796`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1788-L1796) (9 LOC)

```python
@classmethod
def mixture_of(cls, components: list[Self], log_weights: Iterable[float]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.mixture_of`):** Mix copies of circuits over the same variables, normalized.

The components stay as they are.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `components`: `list[Self]` — The components to mix, at least one.
- `log_weights`: `Iterable[float]` — The logarithmic weight of every component.

**Returns:** `Self` — The mixture.

**Implementation Details:**
- Key calls: `root.normalize`, `zip`, `root.add_subcircuit`, `result._mounted_copy_of`, `SumUnit`, `cls`, `ProbabilisticCircuitRepresentation.validate_mixture`, `list`
- Raises: `EmptyCompositionError` (If there is no component.); `MixtureOverDifferentVariablesError` (If the components are not over the same variables.); `NumberOfWeightsMismatchError` (If there is not one weight per component.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 9)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.mixture_of`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:639 (CausalCircuit._interventional_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:724 (CausalCircuit._effect_branch_adjusted_over)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_composition.py:106 (test_a_mixture_weights_every_component)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:114 (test_a_mixture_normalizes_weights_that_do_not_sum_to_one)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:126 (test_a_mixture_is_over_the_variables_of_its_components)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:132 (test_a_mixture_of_one_component_is_that_component)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:141 (test_a_mixture_leaves_its_components_as_they_are)` (+4 more)

#### `ProbabilisticCircuit.product_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1799-L1805`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1799-L1805) (7 LOC)

```python
@classmethod
def product_of(cls, factors: list[Self]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.product_of`):** Multiply copies of circuits over disjoint variables.

The factors stay as they are.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `factors`: `list[Self]` — The factors to multiply, at least one.

**Returns:** `Self` — The product.

**Implementation Details:**
- Key calls: `root.add_subcircuit`, `result._mounted_copy_of`, `ProductUnit`, `cls`, `ProbabilisticCircuitRepresentation.validate_product`
- Raises: `EmptyCompositionError` (If there is no factor.); `ProductOverSharedVariablesError` (If several factors are over one variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 8)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.product_of`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:590 (CausalCircuit._product_for_cause_region)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_composition.py:176 (test_a_product_multiplies_the_probabilities_of_its_factors)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:184 (test_a_product_is_over_the_variables_of_all_of_its_factors)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:192 (test_a_product_of_one_factor_is_that_factor)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:201 (test_a_product_leaves_its_factors_as_they_are)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:208 (test_a_product_of_no_factor_raises)` (+3 more)

#### `ProbabilisticCircuit._mounted_copy_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1807-L1813`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1807-L1813) (7 LOC)

```python
def _mounted_copy_of(self, other: Self) -> Unit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — A circuit to copy into this one.

**Returns:** `Unit` — The root of the copy, a unit of this circuit.

**Implementation Details:**
- Key calls: `self.mount`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1794 (ProbabilisticCircuit.mixture_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1804 (ProbabilisticCircuit.product_of)`

#### `ProbabilisticCircuit.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1815-L1820`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1815-L1820) (6 LOC)

```python
def marginal(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`):** Calculate the marginal distribution of a set of variables.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to calculate the marginal distribution on.

**Returns:** `Self | None` — The marginal distribution over the variables.

**Implementation Details:**
- Key calls: `result.simplify`, `self.restrict_to_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 23)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1657 (ProbabilisticCircuit.condition_on_point_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:447 (test_univariate_marginal)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:379 (test_classification_circuit_predicts_a_distribution_over_the_target)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:192 (TestConditioningTheLeaf.test_fixing_every_variable_keeps_the_rest_of_the_circuit)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:221 (TestConditioningTheLeaf.test_fixing_some_variables_of_the_leaf_leaves_the_gaussian_conditional)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:231 (TestConditioningTheLeaf.test_fixing_only_other_variables_leaves_the_leaf_alone)` (+18 more)

#### `ProbabilisticCircuit.restrict_to_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1822-L1831`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1822-L1831) (10 LOC)

```python
def restrict_to_variables(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation:** Restrict a copy of the circuit to variables, without `simplify()`'s same-type
merge. See `restrict_to_variables_in_place`.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to keep.

**Returns:** `Self | None` — The restricted copy, or `None` if none of `variables` are modeled.

**Implementation Details:**
- Key calls: `result.restrict_to_variables_in_place`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1816 (ProbabilisticCircuit.marginal)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:196 (test_restriction_keeps_the_named_variables)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:206 (test_restriction_keeps_the_branches_of_the_mixtures_it_restricts_to)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:216 (test_restriction_keeps_the_distribution_of_the_variables_it_keeps)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:230 (test_restriction_to_a_variable_the_circuit_does_not_model_gives_nothing)`

#### `ProbabilisticCircuit.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1833-L1853`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1833-L1853) (21 LOC)

```python
def sample(self, amount: int) -> npt.NDArray
```

**Explanation:** Draws `amount` independent samples as an `(amount, len(variables))` NumPy array via a top-down batched routing pass over `self.layers`. Seeds `self.root.result_of_current_query` with `np.arange(amount)`, initializes the output matrix with `np.nan`, and invokes `node.sample(samples, variable_to_index_map)` layer by layer so each leaf executes one vectorized draw. Heavily used cross-package across benchmarks (`gaussian_mixture_speed.py`, `layered_circuit_speed.py`) and spatial sampling.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`):** Sample from the model.

**Parameters:**
- `amount`: `int` — The number of samples to draw.

**Returns:** `npt.NDArray` — The samples.

**Implementation Details:**
- Key calls: `node.sample`, `np.full`, `len`, `self.root.result_of_current_query.append`, `np.arange`, `self.graph.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 0, dynamic: 5, tests: 43)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:254 (GaussianMixtureBenchmark.range_of_samples)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:291 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:304 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:421 (GaussianMixtureBenchmark.measure_conditioning)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:354 (measure_query_durations)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:370 (measure_query_durations)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:237 (events_over)`, `test/krrood_probabilistic_models_test/test_copying.py:188 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:482 (tree_of_gaussian_samples)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:150 (test_a_box_is_as_probable_as_the_fraction_of_samples_in_it)`, `test/krrood_probabilistic_models_test/test_learning/test_row_kernel_mixture.py:44 (test_samples_lie_near_the_rows_fitted_on)` (+38 more)

#### `ProbabilisticCircuit.moment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1855-L1869`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1855-L1869) (15 LOC)

```python
def moment(self, order: OrderType, center: CenterType) -> MomentType
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`):** Calculate the (centralized) moment of the distribution.

.. math::

    \int_{-\infty}^{\infty} (x - center)^{order} pdf(x) dx

> **Note:** You can read more about queries of this class in Definition 22 in :cite:p:`choi2020probabilistic`_.
    :cite:p:`youtube2020probabilistic`

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `order`: `OrderType` — The orders of the moment as a variable map for every continuous and integer variable.
- `center`: `CenterType` — The center of the moment as a variable map for every continuous and integer variable.

**Returns:** `MomentType` — The moments of the variables in `order`.

**Implementation Details:**
- Key calls: `MomentType`, `zip`, `variable_to_index_map.keys`, `node.moment`, `reversed`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:299 (TestMomentsOfTheLeaf.test_the_moment_of_every_variable)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:304 (TestMomentsOfTheLeaf.test_the_moment_of_some_variables_of_the_leaf)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:310 (TestMomentsOfTheLeaf.test_the_moment_of_a_variable_of_the_leaf_and_one_outside_of_it)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:525 (test_moment)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:540 (test_moment_of_a_subset_of_the_variables)` (+4 more)

#### `ProbabilisticCircuit.simplify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1871-L1876`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1871-L1876) (6 LOC)

```python
def simplify(self) -> Self
```

**Explanation:** Simplify the circuit inplace.

**Returns:** `Self` — Returns `self`.

**Implementation Details:**
- Key calls: `node.simplify`, `reversed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:180 (BayesianNetwork.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py:109 (GaussianMixtureLearningMethod._circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:109 (MarkovChainDistributionTemplate.ground)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1447 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1529 (ProbabilisticCircuit.marginal_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1638 (ProbabilisticCircuit.log_conditional_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:151 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:384 (test_simplify_flattens_a_nested_product_unit)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:412 (test_simplifying_one_parent_keeps_a_shared_child_for_the_other)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:414 (test_simplifying_one_parent_keeps_a_shared_child_for_the_other)`, `test/krrood_test/test_eql/test_backends.py:201 (test_underspecified_parameters_with_partly_symbolic_expression)`

#### `ProbabilisticCircuit.support`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1879-L1881`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1879-L1881) (3 LOC)

```python
@property
def support(self) -> Event
```

**Explanation:** Computes and returns the composite support `Event` of the circuit by invoking `node.support()` bottom-up across `reversed(self.layers)` (unions at `SumUnit`, intersections at `ProductUnit`) and returning `self.root.result_of_current_query`. Actively used cross-package in benchmark scripts and causal/relational support extraction.

**Returns:** `Event` — The support of the model.

**Implementation Details:**
- Key calls: `node.support`, `reversed`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 4, tests: 20)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.support`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:375 (measure_query_durations)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:473 (measure_truncation_scaling)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1752 (ProbabilisticCircuit.mixtures_over)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2010 (ProbabilisticCircuit.is_deterministic)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2461 (UnivariateDiscreteLeaf.from_mixture)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:509 (test_a_union_of_values_is_split_into_its_elements)`, `test/krrood_probabilistic_models_test/test_causal/test_cause_regions.py:155 (SupportListedInReverse.simple_sets)`, `test/krrood_probabilistic_models_test/test_causal/test_cause_regions.py:209 (test_the_regions_come_in_the_order_of_their_values)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:216 (test_fit_support_spans_the_data)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:302 (test_fit_narrows_the_default_support_to_data_range_widened_by_tolerance)` (+15 more)

#### `ProbabilisticCircuit.is_decomposable`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1883-L1897`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1883-L1897) (15 LOC)

```python
def is_decomposable(self) -> bool
```

**Explanation:** Check if the whole circuit is decomposed.

A circuit is decomposed if all its product units are decomposed.

**Returns:** `bool` — if the whole circuit is decomposed

**Implementation Details:**
- Key calls: `all`, `subcircuit.is_decomposable`, `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:215 (test_distilled_circuit_is_a_normalized_decomposable_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:884 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:889 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:897 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:378 (test_classification_circuit_predicts_a_distribution_over_the_target)` (+2 more)

#### `ProbabilisticCircuit.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1899-L1900`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1899-L1900) (2 LOC)

```python
def __eq__(self, other: Self)
```

**Explanation:** Explicitly raises `NotImplementedError` because structural/distributional equality between arbitrary rustworkx `ProbabilisticCircuit` graphs is not defined via `==`.

**Parameters:**
- `other`: `Self`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticCircuit.empty_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1902-L1912`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1902-L1912) (11 LOC)

```python
def empty_copy(self) -> Self
```

**Explanation:** Create a copy of this circuit without any nodes.

Only the parameters should be copied. This is used whenever a new circuit has to
be created during inference.

**Returns:** `Self` — A copy of this circuit without any subcircuits that is not in this units graph.

**Implementation Details:**
- Key calls: `self.__class__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1915 (ProbabilisticCircuit.__deepcopy__)`

#### `ProbabilisticCircuit.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1914-L1935`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1914-L1935) (22 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any] | None=None) -> Self
```

**Explanation:** Creates a deep copy of the circuit by instantiating `self.empty_copy()`, deep-copying every node without its graph via `node.copy_without_graph(memo)`, inserting the copied nodes into the new circuit, and re-creating all edges with their original edge data (`log_weight`). Actively used cross-package whenever inference operations preserve an original circuit.

**Parameters:**
- `memo`: `dict[int, Any] | None` = `None`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `result.graph.add_edge`, `self.graph.get_edge_data`, `self.graph.edge_list`, `result.add_nodes_from`, `remapped_indices.values`, `node.copy_without_graph`, `self.nodes`, `self.empty_copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 27)
- Polymorphic/dynamic production references: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:310 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:494 (measure_truncation_scaling)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:492 (measure_truncation_scaling)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:579 (measure_conditioning)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:261 (probabilities_of)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:824 (test_the_batched_pass_agrees_with_truncating_once_per_simple_set)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:826 (test_the_batched_pass_agrees_with_truncating_once_per_simple_set)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:849 (test_the_batched_pass_keeps_the_number_of_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:851 (test_the_batched_pass_keeps_the_number_of_layers)` (+22 more)

#### `ProbabilisticCircuit.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1937-L1949`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1937-L1949) (13 LOC)

```python
def to_json(self) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `self.edges`, `to_json`, `self.nodes`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Intra-package callers: `krrood/krrood-probabilistic-models/scripts/mlflow_example.py:57 (<module>)`

#### `ProbabilisticCircuit.parameters_from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1952-L1953`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1952-L1953) (2 LOC)

```python
@classmethod
def parameters_from_json(cls, data: dict[str, Any]) -> Self
```

**Explanation:** Factory hook invoked by `_from_json` to construct an empty `cls()` instance before deserializing nodes and edges from JSON, allowing subclasses to override constructor parameter loading.

**Parameters:**
- `data`: `dict[str, Any]`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1957 (ProbabilisticCircuit._from_json)`

#### `ProbabilisticCircuit._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1956-L1972`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1956-L1972) (17 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `result.graph.add_edge`, `data['index_to_node_map'].items`, `from_json`, `int`, `result.add_node`, `dict`, `cls.parameters_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `ProbabilisticCircuit.update_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1974-L1980`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1974-L1980) (7 LOC)

```python
def update_variables(self, new_variables: VariableMap)
```

**Explanation:** Update the variables of this unit and its descendants.

**Parameters:**
- `new_variables`: `VariableMap` — The new variables to set.

**Implementation Details:**
- Key calls: `self.root.update_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.update_variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2003 (ProbabilisticCircuit.rename_variables_with_prefix)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:365 (test_update_variables_renames_a_leaf_root)`, `test/krrood_test/test_random_events/test_product_algebra.py:407 (EventTestCase.test_update_variables)`

#### `ProbabilisticCircuit.rename_variables_with_prefix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1982-L2003`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L1982-L2003) (22 LOC)

```python
def rename_variables_with_prefix(self, prefix: str, excluded_variables: Iterable[Variable]=()) -> None
```

**Explanation:** Rename each variable in this circuit to include `prefix` as a namespace.

Produces names of the form `"{prefix}.{variable.name}"`. Variables in
`excluded_variables`, and variables already inside that namespace, are left
unchanged.

**Parameters:**
- `prefix`: `str` — String prefix to prepend to every variable name.
- `excluded_variables`: `Iterable[Variable]` = `()` — Variables that should keep their current names.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.update_variables`, `type(variable)`, `type`, `variable.name.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:132 (MarkovChainDistributionTemplate._ground_and_rename_part)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_variable_namespacing.py:38 (test_renaming_with_prefix_namespaces_every_variable)`, `test/krrood_probabilistic_models_test/test_rx/test_variable_namespacing.py:53 (test_renaming_with_prefix_leaves_variables_already_in_the_namespace)`, `test/krrood_probabilistic_models_test/test_rx/test_variable_namespacing.py:65 (test_renaming_with_prefix_leaves_excluded_variables)`

#### `ProbabilisticCircuit.is_deterministic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2005-L2017`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2005-L2017) (13 LOC)

```python
def is_deterministic(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether, this circuit is deterministic or not.

**Implementation Details:**
- Key calls: `all`, `node.is_deterministic`, `self.graph.nodes`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 11)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1397 (ProbabilisticCircuit.log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:324 (test_leaves_stay_deterministic_when_data_is_denser_than_tolerance)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:275 (test_fitted_distribution_is_deterministic)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:557 (test_optimally_partitioned_fit_is_a_deterministic_distribution)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:885 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:890 (test_edges_between_columns_preserve_decomposability_but_break_determinism)` (+6 more)

#### `ProbabilisticCircuit.normalize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2019-L2023`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2019-L2023) (5 LOC)

```python
def normalize(self)
```

**Explanation:** Normalize every sum node of this circuit in-place.

**Implementation Details:**
- Key calls: `node.normalize`, `self.graph.nodes`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 5, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:553 (NygaInduction.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1448 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1616 (ProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1639 (ProbabilisticCircuit.log_conditional_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:189 (TestStackingConditionedCopies.test_node_of_every_copy_is_that_copy)`

#### `ProbabilisticCircuit.add_edges_and_nodes_from_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2025-L2033`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2025-L2033) (9 LOC)

```python
def add_edges_and_nodes_from_circuit(self, other: Self)
```

**Explanation:** Add all edges and nodes from another circuit to this circuit.

**Parameters:**
- `other`: `Self` — The other circuit to add.

**Implementation Details:**
- Key calls: `self.add_weighted_edges_from`, `self.graph.add_edges_from`, `self.add_nodes_from`, `other.graph.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1160 (ProbabilisticCircuit.from_other)`

#### `ProbabilisticCircuit.add_weighted_edges_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2035-L2036`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2035-L2036) (2 LOC)

```python
def add_weighted_edges_from(self, ebunch_to_add, weight='log_weight', **attr)
```

**Explanation:** Thin wrapper delegating to `self.graph.add_weighted_edges_from(ebunch_to_add, weight=weight, **attr)` used by `add_edges_and_nodes_from_circuit`.

**Parameters:**
- `ebunch_to_add`
- `weight` = `'log_weight'`
- `**attr`

**Implementation Details:**
- Key calls: `self.graph.add_weighted_edges_from`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2033 (ProbabilisticCircuit.add_edges_and_nodes_from_circuit)`

#### `ProbabilisticCircuit.subgraph_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2038-L2047`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2038-L2047) (10 LOC)

```python
def subgraph_of(self, node: Unit) -> Self
```

**Explanation:** Create a subgraph with a node as root.

**Parameters:**
- `node`: `Unit` — The root of the subgraph.

**Returns:** `Self` — The subgraph.

**Implementation Details:**
- Key calls: `result.mount`, `self.__class__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2293 (ShallowProbabilisticCircuit.cells_of_constant_density)`

#### `ProbabilisticCircuit.fill_node_colors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2049-L2061`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2049-L2061) (13 LOC)

```python
def fill_node_colors(self, node_colors: dict[Unit, str])
```

**Explanation:** Fill the node colors for the structure plot.

**Parameters:**
- `node_colors`: `dict[Unit, str]` — The node colors to fill.

**Returns:** Returns `node_colors`.

**Implementation Details:**
- Key calls: `self.graph.nodes`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2124 (ProbabilisticCircuit.plot_structure)`

#### `ProbabilisticCircuit.breadth_first_search_layout`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2063-L2099`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2063-L2099) (37 LOC)

```python
def breadth_first_search_layout(self, scale: float=1.0, align: PlotAlignment=PlotAlignment.VERTICAL) -> dict[int, npt.NDArray]
```

**Explanation:** Computes normalized 2D drawing coordinates for every node index based on `self.layers`. Places each layer's nodes evenly along one axis centered at the origin, rescales coordinates to `(-scale, scale)` preserving aspect ratio, swaps X/Y coordinates when `align == PlotAlignment.HORIZONTAL`, and returns `{node.index: coord}`.

**Contract (Docstring):** Generate a bfs layout for this circuit.

**Parameters:**
- `scale`: `float` = `1.0`
- `align`: `PlotAlignment` = `PlotAlignment.VERTICAL`

**Returns:** `dict[int, npt.NDArray]` — A dict mapping the node indices to 2d coordinates.

**Implementation Details:**
- Key calls: `dict`, `zip`, `np.abs(position).max`, `np.abs`, `position.mean`, `enumerate`, `len`, `np.repeat`, `np.arange`, `np.column_stack` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2129 (ProbabilisticCircuit.plot_structure)`

#### `ProbabilisticCircuit.plot_structure`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2101-L2158`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2101-L2158) (58 LOC)

```python
def plot_structure(self, node_colors: dict[Unit, str] | None=None, variable_name_offset=0.2, plot_inference=False, inference_representation: Callable=lambda node: str(node.result_of_current_query), inference_result_offset: float=-0.25)
```

**Explanation:** Renders the circuit DAG using `rustworkx.visualization.mpl_draw` with coordinates from `breadth_first_search_layout(scale=1.0, align=PlotAlignment.VERTICAL)` and custom `node_labels`/`edge_labels` callbacks. Currently exercised only in tests (`TEST_ONLY`).

**Contract (Docstring):** Plot the structure of the circuit using matplotlib.

**Parameters:**
- `node_colors`: `dict[Unit, str] | None` = `None` — Optionally specified colors of the node. If nodes are not specified in the dictionary, they will be black.
- `variable_name_offset` = `0.2` — The offset to the right of the variable names.
- `plot_inference` = `False` — If the results of the inference should be plotted.
- `inference_representation`: `Callable` = `lambda node: str(node.result_of_current_query)` — The representation of the inference results as a function from node to string.
- `inference_result_offset`: `float` = `-0.25` — The vertical offset of the inference results.

**Implementation Details:**
- Key calls: `rustworkx.visualization.mpl_draw`, `positions.items`, `self.breadth_first_search_layout`, `self.fill_node_colors`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:112 (test_plot_structure_with_inference_results)`

##### `ProbabilisticCircuit.plot_structure.<locals>.node_labels`

- **Kind:** `nested_function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2136-L2144`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2136-L2144) (9 LOC)

```python
def node_labels(node: Unit) -> str
```

**Explanation:** Nested callback inside `plot_structure` that formats each `Unit` for Matplotlib rendering: `'+'` for `SumUnit`, `'×'` for `ProductUnit`, `str(node.distribution)` for `LeafUnit`, raising `NotImplementedError` for unknown unit types.

**Parameters:**
- `node`: `Unit`

**Returns:** `str`

**Implementation Details:**
- Key calls: `isinstance`, `str`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Local helper inside test-only function `plot_structure` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `ProbabilisticCircuit.plot_structure.<locals>.edge_labels`

- **Kind:** `nested_function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2146-L2150`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2146-L2150) (5 LOC)

```python
def edge_labels(data) -> str
```

**Explanation:** Nested callback inside `plot_structure` that renders edge payloads as empty string when `data is None` or `str(np.round(data, decimals=2))` for weighted sum edges.

**Parameters:**
- `data`

**Returns:** `str`

**Implementation Details:**
- Key calls: `str`, `np.round`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Local helper inside test-only function `plot_structure` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticCircuit.nodes_weights`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2160-L2183`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2160-L2183) (24 LOC)

```python
def nodes_weights(self) -> dict
```

**Explanation:** Implementation defined in source.

**Returns:** `dict` — dict with keys as nodes and values as list of all the log_weights for the node.

**Implementation Details:**
- Key calls: `to_visit_nodes.empty`, `to_visit_nodes.get`, `self.graph.successors`, `self.graph.has_edge`, `self.graph.get_edge_data(node, succ).get`, `self.graph.get_edge_data`, `hash`, `node_weights.get`, `seen_nodes.add`, `to_visit_nodes.put` (+2 more)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticCircuit.replace_discrete_distribution_with_deterministic_sum`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2185-L2206`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2185-L2206) (22 LOC)

```python
def replace_discrete_distribution_with_deterministic_sum(self)
```

**Explanation:** Splits the distribution into sum unit with all the discrete possibilities as
leaf.

**Implementation Details:**
- Key calls: `self._invalidate_topology_cache`, `isinstance`, `leaf.as_deterministic_sum`, `list`, `self.graph.predecessors`, `self.graph.get_edge_data(predecessor, leaf).get`, `self.graph.get_edge_data`, `predecessor.add_subcircuit`, `self.graph.remove_edge`, `self.graph.remove_node`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticCircuit.apply_translation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2208-L2214`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2208-L2214) (7 LOC)

```python
def apply_translation(self, *, translation: dict[Variable, float]) -> None
```

**Explanation:** Translates the distribution of every leaf over a numeric variable.

**Parameters:**
- `translation`: `dict[Variable, float]` — The variable value pairs to translate the model by.

**Returns:** `None`

**Implementation Details:**
- Key calls: `any`, `leaf.distribution.apply_translation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:382 (TestMarginalAndTranslation.test_translating_the_circuit_moves_the_leaf)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:85 (test_translation_moves_the_probability_along)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1199 (test_transformation_matches_rustworkx)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:888 (test_translation_moves_the_density)`

#### `ProbabilisticCircuit.apply_scaling`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2216-L2222`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2216-L2222) (7 LOC)

```python
def apply_scaling(self, *, scaling: dict[Variable, float]) -> None
```

**Explanation:** Scales the distribution of every leaf over a numeric variable.

**Parameters:**
- `scaling`: `dict[Variable, float]` — The variable value pairs to scale the model by.

**Returns:** `None`

**Implementation Details:**
- Key calls: `any`, `leaf.distribution.apply_scaling`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1204 (test_transformation_matches_rustworkx)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:901 (test_scaling_scales_the_density)`

#### `ProbabilisticCircuit.mount`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2224-L2246`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2224-L2246) (23 LOC)

```python
def mount(self, other: Unit) -> dict[int, Unit]
```

**Explanation:** Mount another unit including its descendants.

There will be no edge from `self` to `other`. This will also remove the nodes in
other and their descendants from their circuit.

**Parameters:**
- `other`: `Unit` — The other unit to mount.

**Returns:** `dict[int, Unit]` — A mapping from the indices of the nodes in `other` to the nodes in `self` that were added.

**Implementation Details:**
- Key calls: `other.probabilistic_circuit.descendants`, `descendants.union`, `other.probabilistic_circuit.graph.subgraph`, `self.add_from_subgraph`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 3, tests: 10)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:342 (ConditionalProbabilisticCircuit.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:96 (StratifiedLearning.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:467 (JointProbabilityTree.create_leaf_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:198 (ProgressiveProbabilisticCircuit.add_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:147 (MarkovChainDistributionTemplate._mount_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1730 (ProbabilisticCircuit._mounted_product)` (+2 more)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:341 (test_stratifying_on_a_symbolic_variable_keeps_each_value_in_one_branch)`, `test/krrood_probabilistic_models_test/test_learning/test_learning_method.py:56 (_branch_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:77 (_make_mixture_template)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:145 (test_progressive_circuit_leaves_template_unchanged)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:329 (test_add_column_rejects_changed_template_before_changing_circuit)` (+5 more)

#### `ProbabilisticCircuit.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2248-L2249`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2248-L2249) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats a concise summary string `f'{self.__class__.__name__} with {len(self.nodes())} nodes and {len(self.edges())} edges'` for debugging and logs.

**Implementation Details:**
- Key calls: `len`, `self.nodes`, `self.edges`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ShallowProbabilisticCircuit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2252-L2356`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2252-L2356) | **Bases:** `ProbabilisticCircuit` | **Class references:** 0 prod, 10 test

Class for PC in shallow form, sum unit as root followed by product units which only
have leafs as children.

#### `ShallowProbabilisticCircuit.from_probabilistic_circuit`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2259-L2279`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2259-L2279) (21 LOC)

```python
@classmethod
def from_probabilistic_circuit(cls, probabilistic_circuit: ProbabilisticCircuit) -> Self
```

**Explanation:** Create the shallow circuit with the same distribution as a circuit, leaving that
circuit unchanged.

**Parameters:**
- `probabilistic_circuit`: `ProbabilisticCircuit` — The circuit to convert.

**Returns:** `Self` — The shallow circuit.

**Implementation Details:**
- Key calls: `probabilistic_circuit.root.weighted_leaf_products`, `ProductUnit`, `leaf_unit.copy_without_graph`, `product.add_subcircuit`, `root.add_subcircuit`, `SumUnit`, `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_shallow_circuit_conversion.py:110 (test_conversion_has_one_product_per_mixture_component)`, `test/krrood_probabilistic_models_test/test_rx/test_shallow_circuit_conversion.py:123 (test_conversion_keeps_the_likelihood_of_a_product_of_a_mixture)`, `test/krrood_probabilistic_models_test/test_rx/test_shallow_circuit_conversion.py:138 (test_conversion_of_nested_mixtures_is_shallow)`, `test/krrood_probabilistic_models_test/test_rx/test_shallow_circuit_conversion.py:150 (test_conversion_keeps_the_likelihood_of_nested_mixtures)`, `test/krrood_probabilistic_models_test/test_rx/test_shallow_circuit_conversion.py:164 (test_conversion_leaves_the_original_circuit_unchanged)`

#### `ShallowProbabilisticCircuit.cells_of_constant_density`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2281-L2306`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2281-L2306) (26 LOC)

```python
def cells_of_constant_density(self, other: Self) -> list[Event]
```

**Explanation:** Partitions the union of supports of `self` and `other` (both shallow sum-of-products circuits) into pairwise-disjoint composite `Event` cells that lie entirely inside or entirely outside every product component's support. Iteratively refines `cells` against each product's support by splitting every overlapping cell into `cell & support` and `cell - support` and appending any remaining `uncovered` portion.

**Contract (Docstring):** Partition the union of the supports of this and another shallow circuit into
disjoint cells that each lie either entirely inside or entirely outside the
support of every product unit of both circuits.

**Parameters:**
- `other`: `Self` — The other shallow circuit.

**Returns:** `list[Event]` — The cells of the partition.

**Implementation Details:**
- Key calls: `circuit.subgraph_of`, `refined_cells.extend`, `part.is_empty`, `uncovered.is_empty`, `refined_cells.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2325 (ShallowProbabilisticCircuit.event_of_higher_density)`

#### `ShallowProbabilisticCircuit.event_of_higher_density`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2308-L2336`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2308-L2336) (29 LOC)

```python
def event_of_higher_density(self, other: Self, tolerance: float=1e-07) -> Event
```

**Explanation:** Builds the composite `Event` on which `self` has strictly higher density than `other` (by more than `tolerance`). Evaluates both circuits at the center point of each disjoint constant-density cell from `cells_of_constant_density(other)` and unions (`|=`) all winning cells; exact for piecewise-uniform shallow circuits and used by `total_variation_distance`.

**Contract (Docstring):** Construct the event where this shallow circuit has a higher density than another
one.

> **Note:**

    The densities are compared at one point per cell of
    `cells_of_constant_density`, which is exact when every leaf is
    uniform.

**Parameters:**
- `other`: `Self` — The other shallow circuit.
- `tolerance`: `float` = `1e-07` — The likelihood difference below which two likelihoods count as equal.

**Returns:** `Event` — The event where this circuit is more likely.

**Implementation Details:**
- Key calls: `self.cells_of_constant_density`, `np.array`, `assignment.simple_sets[0].center`, `cell.simple_sets[0].values`, `self.likelihood`, `other.likelihood`, `Event.from_simple_sets`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2353 (ShallowProbabilisticCircuit.total_variation_distance)`

#### `ShallowProbabilisticCircuit.total_variation_distance`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2338-L2356`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2338-L2356) (19 LOC)

```python
def total_variation_distance(self, other: Self, tolerance: float=1e-07) -> float
```

**Explanation:** Calculate the total variation distance :math:`\frac{1}{2} \int |p(x) - q(x)| dx`
between this circuit and another shallow circuit, which lies in :math:`[0, 1]`.

> **Note:**

    Call `replace_discrete_distribution_with_deterministic_sum` on a
    circuit before making it shallow.

**Parameters:**
- `other`: `Self` — The other shallow circuit.
- `tolerance`: `float` = `1e-07` — The likelihood difference below which two likelihoods count as equal when constructing the event where this circuit is more likely.

**Returns:** `float` — The total variation distance between the two circuits.

**Implementation Details:**
- Key calls: `self.probability`, `other.probability`, `self.event_of_higher_density`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_shallow_probabilistic_circuit.py:54 (test_total_variation_distance_of_overlapping_models)`, `test/krrood_probabilistic_models_test/test_rx/test_shallow_probabilistic_circuit.py:70 (test_total_variation_distance_of_mixtures)`, `test/krrood_probabilistic_models_test/test_rx/test_shallow_probabilistic_circuit.py:81 (test_total_variation_distance_of_disjoint_models_is_one)`, `test/krrood_probabilistic_models_test/test_rx/test_shallow_probabilistic_circuit.py:89 (test_total_variation_distance_of_identical_models_is_zero)`, `test/krrood_probabilistic_models_test/test_rx/test_shallow_probabilistic_circuit.py:107 (test_total_variation_distance_where_a_component_boundary_splits_an_overlap)`

### Class `UnivariateLeaf`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2360-L2363`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2360-L2363) | **Bases:** `LeafUnit` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

#### `UnivariateLeaf.variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2362-L2363`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2362-L2363) (2 LOC)

```python
@property
def variable(self) -> Variable
```

**Explanation:** Returns the single `Variable` modeled by a `UnivariateLeaf` by reading `self.distribution.variables[0]`.

**Returns:** `Variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2388 (UnivariateContinuousLeaf.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2436 (UnivariateDiscreteLeaf.as_deterministic_sum)`

### Class `UnivariateContinuousLeaf`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2367-L2414`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2367-L2414) | **Bases:** `UnivariateLeaf` | **Decorators:** `@dataclass` | **Class references:** 8 prod, 5 test

A leaf of a distribution over one continuous variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distribution` | `ContinuousDistribution \| None` | *(required)* |  |

#### `UnivariateContinuousLeaf.log_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2376-L2382`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2376-L2382) (7 LOC)

```python
def log_likelihood(self, *, events: npt.NDArray) -> None
```

**Explanation:** Like `LeafUnit.log_likelihood`, but reads the events as numbers, so that
rows of a circuit over symbolic and continuous variables may hold the domain
elements of the symbolic ones.

**Parameters:**
- `events`: `npt.NDArray`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().log_likelihood`, `super`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.log_likelihood`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:940 (SumUnit.subcircuit_index_of_samples)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1350 (ProbabilisticCircuit.log_likelihood)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:106 (test_plot_structure_with_inference_results)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:261 (test_probability_of_a_point_that_only_one_component_supports)`

#### `UnivariateContinuousLeaf.log_truncated_of_simple_event_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2384-L2389`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2384-L2389) (6 LOC)

```python
def log_truncated_of_simple_event_in_place(self, event: SimpleEvent, singleton_allowed: bool=False)
```

**Explanation:** Overrides `LeafUnit.log_truncated_of_simple_event_in_place` for univariate continuous distributions by extracting `event[self.variable]` and delegating to `univariate_log_truncated_of_simple_event_in_place`, which either adopts a single truncated interval leaf or replaces the leaf with a `SumUnit` over multi-interval truncations.

**Parameters:**
- `event`: `SimpleEvent`
- `singleton_allowed`: `bool` = `False`

**Implementation Details:**
- Key calls: `self.univariate_log_truncated_of_simple_event_in_place`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.log_truncated_of_simple_event_in_place`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1425 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1481 (ProbabilisticCircuit.log_truncated_in_place)`

#### `UnivariateContinuousLeaf.univariate_log_truncated_of_simple_event_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2391-L2414`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2391-L2414) (24 LOC)

```python
def univariate_log_truncated_of_simple_event_in_place(self, event: Interval, singleton_allowed: bool=False)
```

**Explanation:** Condition this distribution on a simple event in-place but use sum units to
create conditions on composite intervals.

**Parameters:**
- `event`: `Interval` — The simple event to condition on.
- `singleton_allowed`: `bool` = `False`

**Implementation Details:**
- Key calls: `self.replace_by_mixture`, `self.distribution.log_conditional_from_simple_interval`, `len`, `self.adopt_truncation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2387 (UnivariateContinuousLeaf.log_truncated_of_simple_event_in_place)`

### Class `UnivariateDiscreteLeaf`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2418-L2477`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2418-L2477) | **Bases:** `UnivariateLeaf` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 6 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distribution` | `DiscreteDistribution \| None` | *(required)* |  |

#### `UnivariateDiscreteLeaf.as_deterministic_sum`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2422-L2445`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2422-L2445) (24 LOC)

```python
def as_deterministic_sum(self) -> SumUnit
```

**Explanation:** Convert this distribution to a deterministic sum unit that encodes the same
distribution in-place. The result has as many children as the probability
dictionary of this distribution. Each child encodes the value of the variable.

**Returns:** `SumUnit` — The deterministic sum unit that encodes the same distribution.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.remove_node`, `self.connect_incoming_edges_to`, `self.distribution.probabilities.items`, `result.add_subcircuit`, `leaf`, `self.distribution.__class__`, `MissingDict`, `np.log`, `SumUnit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2194 (ProbabilisticCircuit.replace_discrete_distribution_with_deterministic_sum)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_distribution.py:145 (test_discrete_leaf_as_deterministic_sum)`, `test/krrood_probabilistic_models_test/test_rx/test_distribution.py:153 (test_discrete_leaf_from_a_deterministic_sum)`

#### `UnivariateDiscreteLeaf.from_mixture`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2448-L2477`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2448-L2477) (30 LOC)

```python
@classmethod
def from_mixture(cls, mixture: ProbabilisticCircuit)
```

**Explanation:** Collapses a univariate discrete `ProbabilisticCircuit` mixture into a single `UnivariateDiscreteLeaf` (`IntegerDistribution` for `Integer` variables or `SymbolicDistribution` otherwise). Evaluates the mixture's probability on each atomic element in `mixture.support` via `probability_of_simple_event`, populates a `MissingDict` keyed by hashed values, and returns a new leaf; currently exercised only in tests (`TEST_ONLY`).

**Contract (Docstring):** Create a discrete distribution from a univariate mixture.

**Parameters:**
- `mixture`: `ProbabilisticCircuit` — The mixture to create the distribution from.

**Returns:** The discrete distribution.

**Implementation Details:**
- Key calls: `cls`, `distribution_class`, `isinstance`, `mixture.probability_of_simple_event`, `SimpleEvent.from_data`, `hash`, `MissingDict`, `len`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_distribution.py:154 (test_discrete_leaf_from_a_deterministic_sum)`

### Class `MultivariateLeaf`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2481-L2567`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2481-L2567) | **Bases:** `LeafUnit` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 9 test

A leaf whose distribution is over several variables at once.

Whatever the distribution cannot represent itself, the circuit represents around
it: conditioning on all of its variables leaves a product of Dirac leaves, and an
event of several boxes becomes a mixture of one truncation per box.

#### `MultivariateLeaf.log_conditional_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2490-L2498`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2490-L2498) (9 LOC)

```python
def log_conditional_in_place(self, point: dict[Variable, Any])
```

**Explanation:** Conditions a `MultivariateLeaf` in place on `point` by filtering `point` to the leaf's variables (`own_point`). Sets `result_of_current_query = 0.0` if disjoint, replaces the leaf with a `ProductUnit` of Dirac leaves via `replace_by_dirac_product(own_point)` when all of the leaf's variables are observed, or delegates partial conditioning to `self.distribution.log_conditional(own_point)` via `adopt_conditioning`.

**Parameters:**
- `point`: `dict[Variable, Any]`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `self.adopt_conditioning`, `self.distribution.log_conditional`, `len`, `self.replace_by_dirac_product`, `self.filter_variable_map_by_self`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.log_conditional_in_place`
- Polymorphic/dynamic production references: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:583 (measure_conditioning)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:579 (measure_conditioning)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1571 (ProbabilisticCircuit._condition_leaves_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1645 (ProbabilisticCircuit.log_conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1657 (ProbabilisticCircuit.condition_on_point_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:665 (LayeredProbabilisticCircuit.log_conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:202 (TestConditioningTheLeaf.test_fixing_every_variable_while_keeping_the_structure_leaves_diracs)`

#### `MultivariateLeaf.moment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2500-L2512`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2500-L2512) (13 LOC)

```python
def moment(self, order, center, variable_to_index_map)
```

**Explanation:** Computes partial or full moments for a `MultivariateLeaf` by selecting only variables present in both `self.distribution.variables` and `order`. Queries `self.distribution.moment` on the filtered `order` and `center` subsets and writes the returned moments into the corresponding variable columns of `self.result_of_current_query`.

**Parameters:**
- `order`
- `center`
- `variable_to_index_map`

**Implementation Details:**
- Mutates state: `self.result_of_current_query`
- Key calls: `self.distribution.moment`, `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.moment`, `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.Unit.moment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1858 (ProbabilisticCircuit.moment)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:299 (TestMomentsOfTheLeaf.test_the_moment_of_every_variable)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:304 (TestMomentsOfTheLeaf.test_the_moment_of_some_variables_of_the_leaf)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:310 (TestMomentsOfTheLeaf.test_the_moment_of_a_variable_of_the_leaf_and_one_outside_of_it)`

#### `MultivariateLeaf.replace_by_dirac_product`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2514-L2535`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2514-L2535) (22 LOC)

```python
def replace_by_dirac_product(self, point: dict[Variable, Any]) -> ProductUnit
```

**Explanation:** Replace this leaf by the product of one Dirac leaf per variable.

**Parameters:**
- `point`: `dict[Variable, Any]` — The value of every variable of this leaf.

**Returns:** `ProductUnit` — The product unit that replaced this leaf, carrying the log-density of the point under the distribution.

**Implementation Details:**
- Key calls: `self.probabilistic_circuit.remove_node`, `self.connect_incoming_edges_to`, `self.distribution.log_likelihood`, `np.array`, `result.add_subcircuit`, `leaf`, `make_dirac`, `ProductUnit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2496 (MultivariateLeaf.log_conditional_in_place)`

#### `MultivariateLeaf.log_truncated_of_simple_event_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2537-L2567`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py#L2537-L2567) (31 LOC)

```python
def log_truncated_of_simple_event_in_place(self, event: SimpleEvent, singleton_allowed: bool=False)
```

**Explanation:** Truncates a `MultivariateLeaf` to a `SimpleEvent` whose variables may each carry unions of intervals. Expands the Cartesian product (`itertools.product`) of per-variable `simple_sets` into disjoint hyperrectangle boxes; adopts a single truncation in place when only one box exists, or calls `replace_by_mixture` to replace the leaf with a normalized `SumUnit` over all non-zero-probability box truncations.

**Contract (Docstring):** Truncate the distribution to every box the event makes of this leaf's variables,
and mix the truncations when there is more than one.

**Parameters:**
- `event`: `SimpleEvent` — The simple event to truncate to.
- `singleton_allowed`: `bool` = `False` — Whether singletons are allowed in the event.

**Implementation Details:**
- Key calls: `self.replace_by_mixture`, `self.distribution.log_truncated`, `len`, `self.adopt_truncation`, `SimpleEvent.from_data({variable: simple_interval.as_composite_set() for variable, simple_interval in zip(variables, simp`, `SimpleEvent.from_data`, `simple_interval.as_composite_set`, `zip`, `itertools.product`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.LeafUnit.log_truncated_of_simple_event_in_place`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1425 (ProbabilisticCircuit.log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1481 (ProbabilisticCircuit.log_truncated_in_place)`
