[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.region_graph.region_graph`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py) (466 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 4 classes, 0 top-level functions, 13 total functions/methods (11 active, 2 test-only, 0 unreferenced)

## Overview

Implements `RegionGraph`, `RegionGraphNode`, `VariableRegion`, and `Partition` for constructing randomized variable-partition DAGs and compiling them into folded tensorized RAT-SPN `LayeredProbabilisticCircuit`s (supporting both density estimation and discriminative classification with an optional `predicted_variable`).

> **Module docstring:** Region graphs, the random partitions of variables that randomized and tensorized sum-
product networks (RAT-SPNs) are built from.

## Contents

- **Classes:** [`RegionGraphNode`](#class-regiongraphnode) (0 methods), [`VariableRegion`](#class-variableregion) (2 methods), [`Partition`](#class-partition) (0 methods), [`RegionGraph`](#class-regiongraph) (11 methods)

## Classes

### Class `RegionGraphNode`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L58-L69`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L58-L69) | **Bases:** `ABC` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 4 prod, 0 test

A node of a region graph, compared by identity.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer` | `Layer \| None` | `field(default=None, init=False, repr=False)` | The layer that models this node in the circuit of the region graph, once `RegionGraph.to_probabilistic_circuit` built it: the fully factorized input distributions of a leaf region, the sum layer of any other region and the cross products of a partition. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VariableRegion`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L73-L111`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L73-L111) | **Bases:** `RegionGraphNode` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 8 prod, 2 test

A region in a region graph.

A region is a set of variables. Refer to this paper
https://ml-research.github.io/papers/peharz2019uai_ratspns.pdf
.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `SortedSet` | *(required)* | The variables in the region. |

#### `VariableRegion.random_partition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L87-L105`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L87-L105) (19 LOC)

```python
def random_partition(self, *, random_number_generator: np.random.Generator, number_of_parts: int=2) -> list[Self]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `random_number_generator`: `np.random.Generator` — The generator that shuffles the variables.
- `number_of_parts`: `int` = `2` — The number of regions to split this region into, at most one per variable.

**Returns:** `list[Self]` — Non-empty regions of nearly equal size whose variables partition the variables of this region at random.

**Implementation Details:**
- Key calls: `VariableRegion`, `SortedSet`, `np.array_split`, `min`, `len`, `random_number_generator.permutation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:246 (RegionGraph.random_split)`

#### `VariableRegion.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L107-L111`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L107-L111) (5 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns an unambiguous developer-oriented string representation of the instance.

**Returns:** `str` — The names of the variables of this region as a set.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `Partition`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L115-L118`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L115-L118) | **Bases:** `RegionGraphNode` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 4 prod, 1 test

A partition in a region graph.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RegionGraph`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L125-L466`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L125-L466) | **Bases:** `DirectedAcyclicGraph[RegionGraphNode]` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 37 test

A region graph is a directed acyclic bipartite graph that represents a (potentially
repeated) partition of variables, built as in Algorithm 1 of
https://ml-research.github.io/papers/peharz2019uai_ratspns.pdf .

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `SortedSet` | *(required)* | The variables of the region graph. |
| `partitions` | `int` | `2` | The number of regions every partition splits its region into. |
| `depth` | `int` | `2` | The number of times each repetition splits the root region and the regions it produces. |
| `repetitions` | `int` | `2` | The number of repetitions to create in the region graph.  A repetition is another partitioning on the set of variables. |
| `seed` | `int` | `69` | The seed of `random_number_generator`, which fixes the graph and the initial parameters of its circuits. |
| `initial_weight_range` | `SimpleInterval` | `field(default_factory=lambda: SimpleInterval.from_data(lower=0.1, upper=1.0))` | The interval the initial weights of the sum units of a circuit are drawn uniformly from. |
| `initial_location_range` | `SimpleInterval` | `field(default_factory=lambda: SimpleInterval.from_data(lower=-1.0, upper=1.0))` | The interval the initial means of the Gaussian input distributions of a circuit are drawn uniformly from. |
| `initial_scale_range` | `SimpleInterval` | `field(default_factory=lambda: SimpleInterval.from_data(lower=0.5, upper=3.0))` | The interval the initial standard deviations of the Gaussian input distributions of a circuit are drawn uniformly from. |
| `initial_probability_range` | `SimpleInterval` | `field(default_factory=lambda: SimpleInterval.from_data(lower=0.1, upper=1.0))` | The interval the initial probabilities of the categorical input distributions of a circuit are drawn uniformly from, before they are normalized. |
| `random_number_generator` | `np.random.Generator` | `field(init=False, repr=False)` | The generator that draws the random partitions and the initial parameters of the circuits. |

#### `RegionGraph.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L199-L203`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L199-L203) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Seed `random_number_generator` with `seed`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.random_number_generator`
- Key calls: `np.random.default_rng`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RegionGraph.create_random_region_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L205-L215`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L205-L215) (11 LOC)

```python
def create_random_region_graph(self) -> Self
```

**Explanation:** Populates a `RegionGraph` in place by adding a root `VariableRegion(variables=self.variables)` and invoking `self.random_split(region=root, depth=self.depth)` for `self.repetitions` independent random recursive bisections. Actively called cross-package in `experiments/circuit_learning/methods.py` (`RandomTensorizedSumProductNetworkLearning.random_circuit`).

**Contract (Docstring):** Split the root region `repetitions` times, in place.

**Returns:** `Self` — This region graph.

**Implementation Details:**
- Key calls: `range`, `self.random_split`, `self.add_node`, `VariableRegion`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 25)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:390 (RandomTensorizedSumProductNetworkLearning.random_circuit)`
- Test references: `test/experiments_test/circuit_learning_test/test_log_likelihood_evaluation.py:28 (test_chunked_log_likelihoods_of_a_jax_circuit_are_those_of_its_host_circuit)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:138 (test_region_graph_circuit_converts_into_the_same_rustworkx_distribution)`, `test/krrood_probabilistic_models_test/test_orm/test_layered_circuit_storage.py:40 (circuit)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:59 (region_graph)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:97 (test_region_graphs_with_the_same_seed_build_circuits_with_the_same_parameters)` (+20 more)

#### `RegionGraph.regions`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L217-L223`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L217-L223) (7 LOC)

```python
def regions(self) -> Iterable[VariableRegion]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterable[VariableRegion]` — An iterator over all regions.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.nodes`, `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:92 (partitions_of)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:185 (test_a_region_of_one_variable_is_a_leaf)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:197 (test_a_region_is_split_into_at_most_one_part_per_variable)`

#### `RegionGraph.partition_nodes`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L225-L231`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L225-L231) (7 LOC)

```python
def partition_nodes(self) -> Iterable[Partition]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterable[Partition]` — An iterator over all partitions.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.nodes`, `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:173 (test_every_repetition_splits_every_region_in_two_until_the_depth)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:200 (test_a_region_is_split_into_at_most_one_part_per_variable)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:301 (test_every_partition_of_a_deep_region_graph_over_few_variables_has_children)`

#### `RegionGraph.random_split`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L233-L251`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L233-L251) (19 LOC)

```python
def random_split(self, *, region: VariableRegion, depth: int) -> None
```

**Explanation:** Add a random partition of a region and split its regions again, until
`depth` splits are made or a region holds a single variable, which stays a
leaf.

**Parameters:**
- `region`: `VariableRegion` — The region to split.
- `depth`: `int` — The number of splits left.

**Returns:** `None`

**Implementation Details:**
- Recursive implementation.
- Key calls: `region.random_partition`, `self.add_edge`, `self.random_split`, `Partition`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:214 (RegionGraph.create_random_region_graph)`

#### `RegionGraph.root`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L254-L261`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L254-L261) (8 LOC)

```python
@property
def root(self) -> VariableRegion
```

**Explanation:** Read-only property returning `possible_roots[0]`.

**Returns:** `VariableRegion` — The root of the region graph.

**Implementation Details:**
- Key calls: `len`, `MultipleRootsError`, `self.nodes`, `self.in_degree`
- Raises: `MultipleRootsError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 5, tests: 31)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:296 (RegionGraph.to_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:319 (RegionGraph.to_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:322 (RegionGraph.to_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:320 (RegionGraph.to_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:138 (test_the_circuit_of_a_region_graph_is_folded)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:187 (test_the_root_region_has_a_sum_unit_per_category_of_the_predicted_variable)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:277 (test_cross_entropy_is_the_negative_log_probability_of_the_category_given_the_rest)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:297 (test_the_cross_entropy_of_a_torch_circuit_is_the_one_of_its_jax_circuit)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:296 (test_the_cross_entropy_of_a_torch_circuit_is_the_one_of_its_jax_circuit)` (+26 more)

#### `RegionGraph.to_probabilistic_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L265-L333`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L265-L333) (69 LOC)

```python
def to_probabilistic_circuit(self, *, input_units: int=5, sum_units: int=5, predicted_variable: Symbolic | None=None) -> LayeredProbabilisticCircuit
```

**Explanation:** Compiles a `RegionGraph` into a folded tensorized RAT-SPN `LayeredProbabilisticCircuit` with random initial NumPy parameters. Traverses BFS layers bottom-up, compiling leaf `VariableRegion`s into `fully_factorized_input_layer`s (`input_units` each), `Partition` nodes into `ProductLayer.cross_product`, and interior `VariableRegion`s into `fully_connected_sum_layer`s (`sum_units` each, or one unit per class when `predicted_variable` is supplied and wrapped with `mixture_of_categories`), then folds sibling layers via `LayerFolding`. Actively called cross-package in `experiments/circuit_learning/methods.py`.

**Contract (Docstring):** Convert the region graph to a folded, randomly initialized RAT-SPN on the host.
With a predicted variable, the root mixes one sum unit per category of it, each
multiplied by the indicator of its category, so that the circuit classifies;
without one, the root region has a single sum unit.

**Parameters:**
- `input_units`: `int` = `5` — The number of input distributions of each leaf region.
- `sum_units`: `int` = `5` — The number of sum units of each inner region.
- `predicted_variable`: `Symbolic | None` = `None` — The symbolic variable the circuit classifies into its categories, if any.

**Returns:** `LayeredProbabilisticCircuit` — The layered circuit.

**Implementation Details:**
- Key calls: `LayeredProbabilisticCircuit`, `LayerFolding(root=root).folded_root`, `LayerFolding`, `self.mixture_of_categories`, `self.successors`, `self.fully_connected_sum_layer`, `reversed`, `rx.bfs_layers`, `self.index_of`, `map` (+7 more)
- Raises: `PredictedVariableInRegionGraphError` (If the predicted variable is one of `variables`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 22)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:390 (RandomTensorizedSumProductNetworkLearning.random_circuit)`
- Test references: `test/experiments_test/circuit_learning_test/test_log_likelihood_evaluation.py:28 (test_chunked_log_likelihoods_of_a_jax_circuit_are_those_of_its_host_circuit)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:138 (test_region_graph_circuit_converts_into_the_same_rustworkx_distribution)`, `test/krrood_probabilistic_models_test/test_orm/test_layered_circuit_storage.py:40 (circuit)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:69 (test_a_region_graph_builds_a_layered_circuit_with_numpy_parameters)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:81 (test_the_circuit_of_a_region_graph_moves_to_jax_with_the_same_likelihoods)` (+17 more)

#### `RegionGraph.fully_connected_sum_layer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L335-L357`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L335-L357) (23 LOC)

```python
def fully_connected_sum_layer(self, *, children: list[RegionGraphNode], number_of_nodes: int) -> SumLayer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `children`: `list[RegionGraphNode]` — The nodes whose layers the sum units mix.
- `number_of_nodes`: `int` — The number of sum units.

**Returns:** `SumLayer` — The sum layer that connects every unit to every unit of every child, with dense edges and weights drawn from `initial_weight_range`.

**Implementation Details:**
- Key calls: `SumLayer.from_entries`, `SparseEntries`, `np.log`, `self.random_number_generator.uniform`, `len`, `np.nonzero`, `np.ones`, `sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:304 (RegionGraph.to_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:321 (RegionGraph.to_probabilistic_circuit)`

#### `RegionGraph.fully_factorized_input_layer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L359-L381`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L359-L381) (23 LOC)

```python
def fully_factorized_input_layer(self, *, region: VariableRegion, variables: SortedSet, input_units: int) -> Layer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `region`: `VariableRegion` — A leaf region.
- `variables`: `SortedSet` — The variables of the circuit.
- `input_units`: `int` — The number of input distributions.

**Returns:** `Layer` — The layer whose unit `i` is the product of the `i`-th univariate input distribution of every variable of the region.

**Implementation Details:**
- Key calls: `ProductLayer.node_wise_product_of`, `len`, `self.input_layer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:313 (RegionGraph.to_probabilistic_circuit)`

#### `RegionGraph.input_layer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L383-L426`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L383-L426) (44 LOC)

```python
def input_layer(self, *, variable: Variable, variables: SortedSet, input_units: int) -> GaussianLayer | SymbolicLayer
```

**Explanation:** Builds a randomly initialized tensorized input layer of `input_units` distributions for leaf region `variable` inside a RAT-SPN. For `Continuous` variables it creates a `GaussianLayer` with means sampled uniformly from `initial_location_range` and log-scales from `initial_scale_range`; for `Symbolic` variables it creates a `SymbolicLayer` with row-normalized uniform probabilities drawn from `initial_probability_range`; raises `UnsupportedRegionVariableError` for any other variable type.

**Parameters:**
- `variable`: `Variable` — The variable of a leaf region.
- `variables`: `SortedSet` — The variables of the circuit.
- `input_units`: `int` — The number of input units.

**Returns:** `GaussianLayer | SymbolicLayer` — Gaussians with means drawn from `initial_location_range` and standard deviations from `initial_scale_range` for a continuous variable, categorical distributions with probabilities drawn from `initial_probability_range` and normalized for a symbolic one.

**Implementation Details:**
- Key calls: `UnsupportedRegionVariableError`, `isinstance`, `len`, `self.random_number_generator.uniform`, `probabilities.sum`, `SymbolicLayer`, `np.full`, `np.arange`, `DenseProbabilityTable`, `np.log` (+2 more)
- Raises: `UnsupportedRegionVariableError` (If the variable is of another type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:374 (RegionGraph.fully_factorized_input_layer)`

#### `RegionGraph.mixture_of_categories`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L429-L466`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py#L429-L466) (38 LOC)

```python
@staticmethod
def mixture_of_categories(*, category_conditionals: Layer, predicted_variable: Symbolic, variables: SortedSet) -> SumLayer
```

**Explanation:** Wraps a discriminative RAT-SPN's `category_conditionals` layer (one node per class of `predicted_variable`) into a joint generative classifier root `SumLayer`. Creates an identity-matrix indicator `SymbolicLayer` for `predicted_variable`, combines each class conditional with its indicator via `ProductLayer.node_wise_product_of`, and mixes them uniformly with log-weights `-log(K)` inside a dense single-node `SumLayer`.

**Parameters:**
- `category_conditionals`: `Layer` — The layer with one node per category of the predicted variable.
- `predicted_variable`: `Symbolic` — The variable the circuit predicts.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `SumLayer` — The root that mixes, with equal weights, the product of every category conditional node with the indicator of its category.

**Implementation Details:**
- Key calls: `SumLayer.from_entries`, `SparseEntries`, `np.full`, `np.log`, `np.zeros`, `np.arange`, `ProductLayer.node_wise_product_of`, `np.errstate`, `SymbolicLayer`, `variables.index` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:326 (RegionGraph.to_probabilistic_circuit)`
