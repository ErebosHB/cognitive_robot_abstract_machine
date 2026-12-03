[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../README.md)

# Module `krrood.probabilistic_models.graph`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py) (222 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

Provides generic rustworkx-backed graph containers `Graph[NodeType]` and `DirectedAcyclicGraph[NodeType]` where graph nodes are the domain objects themselves indexed via an internal `indices` dictionary (excluded from JSON serialization via `JSONMetadata`). `DirectedAcyclicGraph` adds edge insertion, predecessor/successor/ancestor/descendant queries, acyclicity and cycle detection, and Koller-Friedman d-separation (`is_directionally_separated`) shared by `BayesianNetwork` and `causal_structure`.

> **Module docstring:** Graphs whose nodes are the objects they hold, as Bayesian networks and causal graphs
have them.

## Contents

- **Classes:** [`Graph`](#class-graph) (7 methods), [`DirectedAcyclicGraph`](#class-directedacyclicgraph) (12 methods)

## Classes

### Class `Graph`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L21-L91`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L21-L91) | **Bases:** `Generic[NodeType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

A graph whose nodes are the objects it holds, each held once.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graph` | `rx.PyDiGraph` | `field(default_factory=lambda: rx.PyDiGraph(multigraph=False), kw_only=True, metadata=JSONMetadata(serialize=False).as_dict())` | The graph, whose node data are the nodes. |
| `indices` | `dict[NodeType, int]` | `field(default_factory=dict, repr=False, kw_only=True, metadata=JSONMetadata(serialize=False).as_dict())` | The index of every node in `graph`. |

#### `Graph.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L45-L46`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L45-L46) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the total number of nodes currently stored in the underlying `rustworkx.PyDiGraph` (`len(self.graph)`).

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Graph.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L48-L49`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L48-L49) (2 LOC)

```python
def __iter__(self) -> Iterator[NodeType]
```

**Explanation:** Returns an iterator yielding the domain node objects stored in `self.graph.nodes()` in insertion order.

**Returns:** `Iterator[NodeType]`

**Implementation Details:**
- Key calls: `iter`, `self.graph.nodes`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Graph.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L51-L62`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L51-L62) (12 LOC)

```python
def __eq__(self, other: object) -> bool
```

**Explanation:** Checks value/structural equality against another object.

**Parameters:**
- `other`: `object` — Another object.

**Returns:** `bool` — Whether it is a graph of the same nodes, in the same order, and the same edges.

**Implementation Details:**
- Key calls: `isinstance`, `self.nodes`, `other.nodes`, `list`, `self.graph.weighted_edge_list`, `other.graph.weighted_edge_list`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.bayesian_network.bayesian_network.BayesianNetwork.__eq__`

#### `Graph.index_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L64-L69`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L64-L69) (6 LOC)

```python
def index_of(self, node: NodeType) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `NodeType` — A node of the graph.

**Returns:** `int` — Its index in `graph`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 1, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:415 (MemberGraph.without_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:514 (EdgeMarkedGraph.add_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:601 (EdgeMarkedGraph.edges_at)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:112 (DirectedAcyclicGraph.add_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:135 (DirectedAcyclicGraph.successors)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:142 (DirectedAcyclicGraph.predecessors)` (+5 more)
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:151 (number_of_regions_by_depth)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:140 (TestReadingTheColumnsOfTheLeaf.test_samples_land_in_the_columns_of_their_own_variables)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:206 (test_the_parameters_are_laid_out_by_the_variables_of_the_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:347 (test_expectation_next_to_another_leaf)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:346 (test_expectation_next_to_another_leaf)` (+2 more)

#### `Graph.add_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L71-L78`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L71-L78) (8 LOC)

```python
def add_node(self, node: NodeType) -> None
```

**Explanation:** Add a node, unless the graph already has it.

**Parameters:**
- `node`: `NodeType` — The node.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.graph.add_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.bayesian_network.bayesian_network.BayesianNetwork.add_node`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:85 (Graph.add_nodes_from)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:110 (DirectedAcyclicGraph.add_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:111 (DirectedAcyclicGraph.add_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:212 (RegionGraph.create_random_region_graph)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:129 (test_a_region_graph_with_two_roots_raises)`

#### `Graph.add_nodes_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L80-L85`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L80-L85) (6 LOC)

```python
def add_nodes_from(self, nodes: Iterable[NodeType]) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `nodes`: `Iterable[NodeType]` — The nodes to add, as `add_node` adds each.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 2, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:147 (AncestralGraph.directed_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:380 (AncestralGraph.directed_graph_with_hidden_causes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:494 (EdgeMarkedGraph.add_nodes_and_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:647 (CausalGraph.unshielded_colliders)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:704 (CausalGraph._member_graphs)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:177 (test_circuit_of_a_network_with_a_conditional_circuit)`, `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:21 (graph_of)`, `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:65 (test_d_separation_agrees_with_networkx_on_random_graphs)`

#### `Graph.nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L87-L91`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L87-L91) (5 LOC)

```python
def nodes(self) -> list[NodeType]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[NodeType]` — The nodes, in the order they were added.

**Implementation Details:**
- Key calls: `self.graph.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (23 sites) (cross-pkg: 0, intra-pkg: 23, dynamic: 27, tests: 58)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:673 (ProbabilisticBackend._eligible_references)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:99 (BayesianNetwork.leaves)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:112 (BayesianNetwork.is_valid)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:149 (BayesianNetwork.root)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:165 (BayesianNetwork.__repr__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:116 (AncestralGraph.possible_descendants_of_node)` (+17 more)
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:111 (test_structure)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:113 (test_structure)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:102 (TrueGraph.maximal_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:116 (simple_possibly_directed_paths)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:141 (test_possibly_causal_paths_equal_every_qualifying_sequence_of_nodes)` (+53 more)

### Class `DirectedAcyclicGraph`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L98-L222`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L98-L222) | **Bases:** `Graph[NodeType]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 12 prod, 0 test

A graph whose edges each lead from a parent to a child, with no directed cycle.

#### `DirectedAcyclicGraph.add_edge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L103-L112`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L103-L112) (10 LOC)

```python
def add_edge(self, parent: NodeType, child: NodeType) -> None
```

**Explanation:** Add an edge, and its nodes if the graph lacks them.

**Parameters:**
- `parent`: `NodeType` — The node the edge leaves.
- `child`: `NodeType` — The node it enters.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.graph.add_edge`, `self.index_of`, `self.add_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 16, tests: 12)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:387 (AncestralGraph.directed_graph_with_hidden_causes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:386 (AncestralGraph.directed_graph_with_hidden_causes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:383 (AncestralGraph.directed_graph_with_hidden_causes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:119 (DirectedAcyclicGraph.add_edges_from)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:245 (RegionGraph.random_split)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:250 (RegionGraph.random_split)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:106 (minimal_network)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:147 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:148 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:149 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:178 (test_circuit_of_a_network_with_a_conditional_circuit)` (+7 more)

#### `DirectedAcyclicGraph.add_edges_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L114-L119`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L114-L119) (6 LOC)

```python
def add_edges_from(self, edges: Iterable[tuple[NodeType, NodeType]]) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `edges`: `Iterable[tuple[NodeType, NodeType]]` — The edges to add, as `add_edge` adds each.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:148 (AncestralGraph.directed_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:648 (CausalGraph.unshielded_colliders)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:705 (CausalGraph._member_graphs)`
- Test references: `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:22 (graph_of)`

#### `DirectedAcyclicGraph.edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L121-L128`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L121-L128) (8 LOC)

```python
def edges(self) -> list[tuple[NodeType, NodeType]]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[tuple[NodeType, NodeType]]` — The edges, each as its parent and its child.

**Implementation Details:**
- Key calls: `self.graph.edge_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 10, tests: 32)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:112 (BayesianNetwork.is_valid)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:165 (BayesianNetwork.__repr__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:717 (CausalGraph._member_graphs)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:112 (test_structure)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:236 (test_visibility_agrees_with_causal_learn_on_every_directed_edge)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:294 (test_the_representative_turns_circles_into_tails_without_new_colliders)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:317 (test_the_representative_of_a_nondirected_triangle_is_a_directed_acyclic_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:315 (test_the_representative_of_a_nondirected_triangle_is_a_directed_acyclic_graph)` (+27 more)

#### `DirectedAcyclicGraph.successors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L130-L135`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L130-L135) (6 LOC)

```python
def successors(self, node: NodeType) -> list[NodeType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `NodeType` — A node.

**Returns:** `list[NodeType]` — Its children.

**Implementation Details:**
- Key calls: `self.graph.successors`, `self.index_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 4, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:99 (BayesianNetwork.leaves)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:217 (DirectedAcyclicGraph.is_directionally_separated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:214 (DirectedAcyclicGraph.is_directionally_separated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:298 (RegionGraph.to_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:320 (RegionGraph.to_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:184 (test_a_region_of_one_variable_is_a_leaf)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:199 (test_a_region_is_split_into_at_most_one_part_per_variable)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:300 (test_every_partition_of_a_deep_region_graph_over_few_variables_has_children)`

#### `DirectedAcyclicGraph.predecessors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L137-L142`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L137-L142) (6 LOC)

```python
def predecessors(self, node: NodeType) -> list[NodeType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `NodeType` — A node.

**Returns:** `list[NodeType]` — Its parents.

**Implementation Details:**
- Key calls: `self.graph.predecessors`, `self.index_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 7, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:69 (Node.parent)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:663 (CausalGraph.colliders_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:220 (DirectedAcyclicGraph.is_directionally_separated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:213 (DirectedAcyclicGraph.is_directionally_separated)`

#### `DirectedAcyclicGraph.descendants`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L144-L152`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L144-L152) (9 LOC)

```python
def descendants(self, node: NodeType) -> set[NodeType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `NodeType` — A node.

**Returns:** `set[NodeType]` — The nodes a directed path leads to from it.

**Implementation Details:**
- Key calls: `rx.descendants`, `self.index_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 3, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:400 (AncestralGraph.without_causal_first_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:136 (AdjustmentCheck.causal_path_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:147 (AdjustmentCheck.forbidden_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:81 (test_ancestors_and_descendants_follow_directed_paths)`

#### `DirectedAcyclicGraph.ancestors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L154-L161`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L154-L161) (8 LOC)

```python
def ancestors(self, node: NodeType) -> set[NodeType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `NodeType` — A node.

**Returns:** `set[NodeType]` — The nodes a directed path leads from to it.

**Implementation Details:**
- Key calls: `rx.ancestors`, `self.index_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 3, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:171 (AncestralGraph.is_ancestral)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:170 (AncestralGraph.is_ancestral)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:295 (AncestralGraph.weakened_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:290 (AncestralGraph.weakened_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:401 (AncestralGraph.without_causal_first_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:137 (AdjustmentCheck.causal_path_nodes)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:116 (TrueGraph.maximal_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:115 (TrueGraph.maximal_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:106 (TrueGraph.maximal_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:80 (test_ancestors_and_descendants_follow_directed_paths)`

#### `DirectedAcyclicGraph.in_degree`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L163-L168`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L163-L168) (6 LOC)

```python
def in_degree(self, node: NodeType) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `NodeType` — A node.

**Returns:** `int` — How many parents it has.

**Implementation Details:**
- Key calls: `self.graph.in_degree`, `self.index_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 4, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:149 (BayesianNetwork.root)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:258 (RegionGraph.root)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:308 (RegionGraph.to_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:93 (test_a_long_undirected_chain_has_one_member_graph_per_source)`

#### `DirectedAcyclicGraph.has_edge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L170-L176`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L170-L176) (7 LOC)

```python
def has_edge(self, parent: NodeType, child: NodeType) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent`: `NodeType` — A node.
- `child`: `NodeType` — Another node.

**Returns:** `bool` — Whether an edge leads from the first to the second.

**Implementation Details:**
- Key calls: `self.graph.has_edge`, `self.index_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:161 (AdjustmentCheck.proper_backdoor_graph)`

#### `DirectedAcyclicGraph.is_acyclic`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L179-L183`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L179-L183) (5 LOC)

```python
@property
def is_acyclic(self) -> bool
```

**Explanation:** Read-only property returning `rx.is_directed_acyclic_graph(self.graph)`.

**Returns:** `bool` — Whether no directed path leads from a node back to itself.

**Implementation Details:**
- Key calls: `rx.is_directed_acyclic_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:167 (AncestralGraph.is_ancestral)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:709 (CausalGraph._member_graphs)`
- Test references: `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:87 (test_a_cycle_is_found)`

#### `DirectedAcyclicGraph.cycle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L185-L189`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L185-L189) (5 LOC)

```python
def cycle(self) -> list[NodeType]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[NodeType]` — The nodes of one directed cycle, in its order; none if there is none.

**Implementation Details:**
- Key calls: `rx.digraph_find_cycle`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:710 (CausalGraph._member_graphs)`
- Test references: `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:88 (test_a_cycle_is_found)`

#### `DirectedAcyclicGraph.is_directionally_separated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:L191-L222`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py#L191-L222) (32 LOC)

```python
def is_directionally_separated(self, first: set[NodeType], second: set[NodeType], given: set[NodeType]) -> bool
```

**Explanation:** Implements Koller & Friedman (2009) Algorithm 3.1 (Bayes-Ball / active-trail reachability) to decide whether conditioning set `given` d-separates node sets `first` and `second` in a DAG. It first computes `opens_colliders` as `given` union all ancestors of `given`, then traverses `(node, from_a_child)` states to propagate up/down through unconditioned chains/forks and activate v-structures only at nodes in `opens_colliders`, returning `True` iff no node in `second` is reached.

**Parameters:**
- `first`: `set[NodeType]` — Nodes.
- `second`: `set[NodeType]` — Other nodes, none of them in the first.
- `given`: `set[NodeType]` — The nodes conditioned on, none of them in the first or second.

**Returns:** `bool` — Whether the given nodes d-separate the first from the second: every path between them is blocked (Koller and Friedman, 2009, algorithm 3.1).

**Implementation Details:**
- Key calls: `set`, `to_visit.pop`, `visited.add`, `reached.add`, `to_visit.extend`, `self.predecessors`, `self.successors`, `set(given).union`, `self.ancestors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:176 (AdjustmentCheck.failure_reason)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:577 (GeneralizedAdjustmentCriterion.failure_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:107 (TrueGraph.maximal_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:466 (test_m_separation_blocks_at_given_non_colliders_and_unopened_colliders)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:486 (test_m_separation_ends_on_a_diamond_beside_a_separate_edge)`, `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:51 (test_d_separation_of_three_nodes)`, `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:69 (test_d_separation_agrees_with_networkx_on_random_graphs)`
