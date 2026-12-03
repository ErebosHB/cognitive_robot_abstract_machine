[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.causal_structure.ancestral_graph`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py) (414 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 22 total functions/methods (22 active, 0 test-only, 0 unreferenced)

## Overview

Implements `AncestralGraph` and `HiddenCommonCause` for maximal ancestral graphs (MAGs) and partial ancestral graphs (PAGs) that allow latent confounding via bidirected (`<->`) and circle-marked (`o->`, `o-o`) edges. Provides chordal-component orientation via maximum cardinality search, edge visibility tests (`is_visible`), arrow weakening for contradicted directions, and back-door graph construction (`without_causal_first_edges`) for generalized causal identification.

> **Module docstring:** An ancestral graph over the variables of a fitted model, which allows hidden variables
that cause two or more of them: a maximal ancestral graph, or the partial ancestral
graph standing for every maximal ancestral graph the data cannot tell apart.

## Contents

- **Classes:** [`HiddenCommonCause`](#class-hiddencommoncause) (0 methods), [`AncestralGraph`](#class-ancestralgraph) (22 methods)

## Classes

### Class `HiddenCommonCause`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L27-L35`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L27-L35) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

A hidden variable that causes the two ends of a bidirected edge and nothing else.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `edge` | `GraphEdge` | *(required)* | The bidirected edge it stands for. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AncestralGraph`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L39-L414`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L39-L414) | **Bases:** `EdgeMarkedGraph` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 6 prod, 29 test

A maximal ancestral graph, or a partial ancestral graph standing for several.

The mark at a node is a tail if the node causes the other end, an arrow if it does
not, and a circle if the maximal ancestral graphs disagree.

> **Note:**
    A directed edge says its parent causes its child, not that no hidden variable
    causes both. Only a visible edge, see `is_visible`, rules that out.

#### `AncestralGraph.is_closed_under_union`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L52-L57`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L52-L57) (6 LOC)

```python
@classproperty
def is_closed_under_union(cls) -> bool
```

**Explanation:** Class-level property returning `False`.

**Returns:** `bool` — False, unlike `EdgeMarkedGraph.is_closed_under_union`: the edges of ancestral graphs over overlapping variables may not form one.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.probabilistic_models.causal_structure.graph.EdgeMarkedGraph.is_closed_under_union`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:585 (LearnedCausalStructure.selector_covering)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:599 (LearnedCausalStructure.selector_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:711 (RelationalCausalStructureLearner.learn)`

#### `AncestralGraph.possible_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L61-L71`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L61-L71) (11 LOC)

```python
def possible_children(self, *, node: GraphNode) -> list[GraphNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `GraphNode` — A node of the graph.

**Returns:** `list[GraphNode]` — The nodes joined to it by an edge that shows no arrow at it, the nodes a possibly directed path may step to from it.

**Implementation Details:**
- Key calls: `edge.other_end`, `self.edges_at`, `edge.mark_at`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:86 (AncestralGraph.possibly_directed_paths)`

#### `AncestralGraph.possibly_directed_paths`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L73-L90`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L73-L90) (18 LOC)

```python
def possibly_directed_paths(self, *, start: GraphNode) -> list[list[GraphNode]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `start`: `GraphNode` — A node of the graph.

**Returns:** `list[list[GraphNode]]` — Every possibly directed path from the node, the node alone included: every path on which no edge between two of its nodes shows an arrow at the earlier one.

**Implementation Details:**
- Key calls: `to_extend.pop`, `paths.append`, `to_extend.extend`, `self.possible_children`, `self.points_back_to_none_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:114 (AncestralGraph.possible_descendants_of_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:349 (AncestralGraph.possibly_causal_paths)`

#### `AncestralGraph.points_back_to_none_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L92-L105`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L92-L105) (14 LOC)

```python
def points_back_to_none_of(self, *, earlier: list[GraphNode], node: GraphNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `earlier`: `list[GraphNode]` — Nodes of a path.
- `node`: `GraphNode` — A node to extend the path by.

**Returns:** `bool` — Whether no edge between the node and one of them shows an arrow at that one.

**Implementation Details:**
- Key calls: `any`, `self.edge_between`, `edge.mark_at`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:88 (AncestralGraph.possibly_directed_paths)`

#### `AncestralGraph.possible_descendants_of_node`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L108-L117`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L108-L117) (10 LOC)

```python
@cached_property
def possible_descendants_of_node(self) -> dict[GraphNode, set[GraphNode]]
```

**Explanation:** Cached property returning `{node: {path[-1] for path in self.possibly_directed_paths(start=node)} - {node} for node in self.nodes()}`.

**Returns:** `dict[GraphNode, set[GraphNode]]` — For every node, the nodes other than itself that a possibly directed path from it reaches.

**Implementation Details:**
- Key calls: `self.possibly_directed_paths`, `self.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:125 (AncestralGraph.possible_descendants)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:134 (AncestralGraph.possible_ancestors)`

#### `AncestralGraph.possible_descendants`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L119-L125`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L119-L125) (7 LOC)

```python
def possible_descendants(self, *, node: GraphNode) -> set[GraphNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `GraphNode` — A node of the graph.

**Returns:** `set[GraphNode]` — The nodes, other than itself, a possibly directed path from it reaches.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:364 (AncestralGraph.forbidden_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:75 (test_possible_ancestors_follow_every_mark_but_an_arrow_at_the_earlier_node)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:88 (test_an_edge_into_the_cause_is_no_step_of_a_possibly_directed_path)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:102 (test_a_path_whose_later_node_points_into_an_earlier_one_is_not_possibly_directed)`

#### `AncestralGraph.possible_ancestors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L127-L136`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L127-L136) (10 LOC)

```python
def possible_ancestors(self, *, node: GraphNode) -> set[GraphNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `GraphNode` — A node of the graph.

**Returns:** `set[GraphNode]` — The nodes, other than itself, from which a possibly directed path reaches it.

**Implementation Details:**
- Key calls: `self.possible_descendants_of_node.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 7)
- Overrides: `krrood.probabilistic_models.causal_structure.graph.EdgeMarkedGraph.possible_ancestors`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:408 (ProbabilisticBackend.possible_causes)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:76 (test_possible_ancestors_follow_every_mark_but_an_arrow_at_the_earlier_node)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:74 (test_possible_ancestors_follow_every_mark_but_an_arrow_at_the_earlier_node)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:87 (test_an_edge_into_the_cause_is_no_step_of_a_possibly_directed_path)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:188 (test_a_cause_of_the_effect_only_through_a_hidden_confounder_is_no_possible_cause)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:370 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)` (+2 more)

#### `AncestralGraph.directed_part`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L141-L151`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L141-L151) (11 LOC)

```python
@cached_property
def directed_part(self) -> DirectedAcyclicGraph[GraphNode]
```

**Explanation:** Cached property returning `directed`.

**Returns:** `DirectedAcyclicGraph[GraphNode]` — The graph's directed edges, over all of its nodes, each from its parent to its child.

**Implementation Details:**
- Key calls: `directed.add_edges_from`, `self.edges`, `directed.add_nodes_from`, `self.nodes`, `DirectedAcyclicGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:167 (AncestralGraph.is_ancestral)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:171 (AncestralGraph.is_ancestral)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:170 (AncestralGraph.is_ancestral)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:401 (AncestralGraph.without_causal_first_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:400 (AncestralGraph.without_causal_first_edges)`

#### `AncestralGraph.has_selection_bias_edge`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L154-L159`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L154-L159) (6 LOC)

```python
@cached_property
def has_selection_bias_edge(self) -> bool
```

**Explanation:** Cached property returning `any((edge.implies_selection_bias for edge in self.edges()))`.

**Returns:** `bool` — Whether an edge says the rows were selected by a variable both its ends cause, which the graph's reading does not support.

**Implementation Details:**
- Key calls: `any`, `self.edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:185 (AncestralGraph.representative_maximal_ancestral_graph)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:250 (test_an_edge_with_a_tail_and_no_arrow_is_a_selection_bias_edge)`

#### `AncestralGraph.is_ancestral`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L162-L174`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L162-L174) (13 LOC)

```python
@cached_property
def is_ancestral(self) -> bool
```

**Explanation:** Computes and returns the `is_ancestral` value via `any, self.directed_part.ancestors, self.edges`.

**Returns:** `bool` — Whether the directed edges form no cycle and no bidirected edge joins a node to one of its ancestors.

**Implementation Details:**
- Key calls: `any`, `self.directed_part.ancestors`, `self.edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:196 (AncestralGraph.representative_maximal_ancestral_graph)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:260 (test_a_directed_cycle_is_not_ancestral)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:271 (test_a_bidirected_edge_between_an_ancestor_and_its_descendant_is_not_ancestral)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:316 (test_the_representative_of_a_nondirected_triangle_is_a_directed_acyclic_graph)`

#### `AncestralGraph.representative_maximal_ancestral_graph`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L177-L198`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L177-L198) (22 LOC)

```python
@cached_property
def representative_maximal_ancestral_graph(self) -> AncestralGraph | None
```

**Explanation:** Computes and returns the `representative_maximal_ancestral_graph` value via `AncestralGraph.from_edges, self.nodes, self.definite_edge_of, self.edges`.

**Returns:** `AncestralGraph | None` — One maximal ancestral graph the graph stands for: each `o→` becomes `→`, and the `o–o` edges are oriented without unshielded colliders, from the earlier node to the later in a maximum cardinality search. `None` if the graph has a selection bias edge, its `o–o` edges do not form a chordal graph, or the result is not ancestral.

**Implementation Details:**
- Key calls: `AncestralGraph.from_edges`, `self.nodes`, `self.definite_edge_of`, `self.edges`, `enumerate`, `self.maximum_cardinality_order`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 6)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:530 (GeneralizedAdjustmentCriterion.precondition_failure)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:555 (GeneralizedAdjustmentCriterion.back_door_graph)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:284 (test_a_maximal_ancestral_graph_is_its_own_representative)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:294 (test_the_representative_turns_circles_into_tails_without_new_colliders)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:312 (test_the_representative_of_a_nondirected_triangle_is_a_directed_acyclic_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:332 (test_a_nondirected_cycle_without_a_chord_has_no_representative)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:386 (test_weakening_the_contradicted_arrows_leaves_a_representative)` (+1 more)

#### `AncestralGraph.definite_edge_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L201-L219`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L201-L219) (19 LOC)

```python
@staticmethod
def definite_edge_of(*, edge: GraphEdge, position: dict[GraphNode, int]) -> GraphEdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `edge`: `GraphEdge` — An edge of the graph.
- `position`: `dict[GraphNode, int]` — The position of every end of an `o–o` edge in the order it is oriented by.

**Returns:** `GraphEdge` — The edge with its circles replaced as `representative_maximal_ancestral_graph` replaces them.

**Implementation Details:**
- Key calls: `sorted`, `GraphEdge.directed_edge`, `edge.other_end`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:193 (AncestralGraph.representative_maximal_ancestral_graph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:260 (AncestralGraph.directed_and_partially_directed_part)`

#### `AncestralGraph.maximum_cardinality_order`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L222-L246`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L222-L246) (25 LOC)

```python
@staticmethod
def maximum_cardinality_order(*, edges: list[GraphEdge]) -> list[GraphNode] | None
```

**Explanation:** Runs maximum cardinality search over `edges` treated as an undirected graph to test chordality and compute a simplicial elimination ordering. At each step it picks the unvisited node with the most already-picked neighbors (breaking ties lexicographically via `sorted`), checks whether those earlier neighbors form a clique using `itertools.combinations`, and returns `None` immediately if any pair is non-adjacent (non-chordal) or the ordered `list[GraphNode]` otherwise.

**Parameters:**
- `edges`: `list[GraphEdge]` — Edges read as undirected.

**Returns:** `list[GraphNode] | None` — Their nodes in the order of a maximum cardinality search, which picks next the node with the most neighbours already picked, the first by name on a tie; `None` if the edges do not form a chordal graph.

**Implementation Details:**
- Key calls: `len`, `max`, `sorted`, `set`, `any`, `itertools.combinations`, `order.append`, `neighbours.setdefault(edge.first, set()).add`, `neighbours.setdefault`, `neighbours.setdefault(edge.second, set()).add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:188 (AncestralGraph.representative_maximal_ancestral_graph)`

#### `AncestralGraph.directed_and_partially_directed_part`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L251-L264`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L251-L264) (14 LOC)

```python
@cached_property
def directed_and_partially_directed_part(self) -> DirectedAcyclicGraph[GraphNode]
```

**Explanation:** Cached property returning `AncestralGraph.from_edges(nodes=self.nodes(), edges=[self.definite_edge_of(edge=edge, position={}) for edge in self.edges() if edge.is_directed or edge.is_partially_directed]).dire`.

**Returns:** `DirectedAcyclicGraph[GraphNode]` — The graph's directed edges and its `o→` edges read as `→`, over all of its nodes, as `representative_maximal_ancestral_graph` reads them.

**Implementation Details:**
- Key calls: `AncestralGraph.from_edges`, `self.nodes`, `self.definite_edge_of`, `self.edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:284 (AncestralGraph.weakened_edge)`

#### `AncestralGraph.weaken_contradicted_arrows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L266-L275`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L266-L275) (10 LOC)

```python
def weaken_contradicted_arrows(self) -> AncestralGraph
```

**Explanation:** Implementation defined in source.

**Returns:** `AncestralGraph` — The graph with a circle in place of every arrow of a bidirected edge at a node from which a path in `directed_and_partially_directed_part` leads to the edge's other end.

**Implementation Details:**
- Key calls: `AncestralGraph.from_edges`, `self.nodes`, `self.edges`, `self.weakened_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:476 (FastCausalInferenceStructureLearner.learn_edges)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:349 (test_an_arrow_at_an_ancestor_of_the_other_end_becomes_a_circle)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:369 (test_a_path_through_a_partially_directed_edge_contradicts_an_arrow)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:386 (test_weakening_the_contradicted_arrows_leaves_a_representative)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:397 (test_a_graph_without_contradicted_arrows_is_kept)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_fast_causal_inference.py:150 (test_an_arrow_the_learned_directed_paths_contradict_is_learned_as_a_circle)`

#### `AncestralGraph.weakened_edge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L277-L298`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L277-L298) (22 LOC)

```python
def weakened_edge(self, *, edge: GraphEdge) -> GraphEdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `edge`: `GraphEdge` — An edge of the graph.

**Returns:** `GraphEdge` — The edge as `weaken_contradicted_arrows` keeps it.

**Implementation Details:**
- Key calls: `GraphEdge`, `reading.ancestors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:272 (AncestralGraph.weaken_contradicted_arrows)`

#### `AncestralGraph.is_visible`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L302-L328`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L302-L328) (27 LOC)

```python
def is_visible(self, *, edge: GraphEdge) -> bool
```

**Explanation:** Tests whether a directed edge `X -> W` in an `AncestralGraph` is visible (i.e., guaranteed free of latent confounding between `X` and `W`). Using a depth-first search backward from `X` along edges having an `EdgeMark.ARROW` at the current node, it returns `True` if it reaches a node non-adjacent to `W`, traversing only bidirected edges whose other endpoints are also parents of `W` (collider paths), and returns `False` if no such witnessing node exists.

**Parameters:**
- `edge`: `GraphEdge` — A directed edge `X → W` of the graph.

**Returns:** `bool` — Whether the graph rules out a hidden variable causing both ends: some node not adjacent to `W` has an edge into `X`, or a path into `X` whose inner nodes are colliders and parents of `W`. Circles never count.

**Implementation Details:**
- Key calls: `to_visit.pop`, `self.edges_at`, `other_edge.other_end`, `other_edge.mark_at`, `self.adjacent`, `self.is_parent_of`, `visited.add`, `to_visit.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:536 (GeneralizedAdjustmentCriterion.precondition_failure)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:159 (test_an_edge_out_of_a_node_with_a_non_adjacent_parent_is_visible)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:170 (test_a_directed_edge_whose_every_other_parent_is_adjacent_is_not_visible)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:186 (test_a_collider_path_of_parents_of_the_child_makes_an_edge_visible)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:202 (test_a_collider_path_through_a_node_that_is_no_parent_of_the_child_does_not)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:238 (test_visibility_agrees_with_causal_learn_on_every_directed_edge)`

#### `AncestralGraph.is_parent_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L330-L337`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L330-L337) (8 LOC)

```python
def is_parent_of(self, *, parent: GraphNode, child: GraphNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent`: `GraphNode` — A node.
- `child`: `GraphNode` — Another node.

**Returns:** `bool` — Whether a directed edge leads from the first to the second.

**Implementation Details:**
- Key calls: `self.edge_between`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:324 (AncestralGraph.is_visible)`

#### `AncestralGraph.possibly_causal_paths`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L339-L351`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L339-L351) (13 LOC)

```python
def possibly_causal_paths(self, *, cause: GraphNode, effect: GraphNode) -> list[list[GraphNode]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cause`: `GraphNode` — A node.
- `effect`: `GraphNode` — Another node.

**Returns:** `list[list[GraphNode]]` — Every possibly directed path from the cause to the effect.

**Implementation Details:**
- Key calls: `self.possibly_directed_paths`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:524 (GeneralizedAdjustmentCriterion.possibly_causal_paths)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:144 (test_possibly_causal_paths_equal_every_qualifying_sequence_of_nodes)`

#### `AncestralGraph.forbidden_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L353-L365`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L353-L365) (13 LOC)

```python
def forbidden_nodes(self, *, possibly_causal_paths: list[list[GraphNode]]) -> set[GraphNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `possibly_causal_paths`: `list[list[GraphNode]]` — Every possibly directed path from a cause to an effect.

**Returns:** `set[GraphNode]` — Every node other than the cause on one of them, and every possible descendant of one.

**Implementation Details:**
- Key calls: `on_paths.union`, `self.possible_descendants`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:545 (GeneralizedAdjustmentCriterion.forbidden_nodes)`

#### `AncestralGraph.directed_graph_with_hidden_causes`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L370-L388`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L370-L388) (19 LOC)

```python
@cached_property
def directed_graph_with_hidden_causes(self) -> DirectedAcyclicGraph[GraphNode | HiddenCommonCause]
```

**Explanation:** Cached property returning `directed`.

**Returns:** `DirectedAcyclicGraph[GraphNode | HiddenCommonCause]` — The graph's directed edges, with a `HiddenCommonCause` of the ends of each bidirected edge in its place. For a graph with only directed and bidirected edges, it d-separates two sets of nodes given a third exactly where the graph m-separates them.

**Implementation Details:**
- Key calls: `self.edges`, `directed.add_edge`, `HiddenCommonCause`, `directed.add_nodes_from`, `self.nodes`, `DirectedAcyclicGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:577 (GeneralizedAdjustmentCriterion.failure_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:466 (test_m_separation_blocks_at_given_non_colliders_and_unopened_colliders)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:486 (test_m_separation_ends_on_a_diamond_beside_a_separate_edge)`

#### `AncestralGraph.without_causal_first_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:L390-L414`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py#L390-L414) (25 LOC)

```python
def without_causal_first_edges(self, *, cause: GraphNode, effect: GraphNode) -> AncestralGraph
```

**Explanation:** Constructs the proper back-door graph with respect to `(cause, effect)` by removing every directed edge leaving `cause` whose child lies on a directed causal path from `cause` to `effect`. It identifies causal-path nodes by intersecting `self.directed_part.descendants(cause)` with `self.directed_part.ancestors(effect) | {effect}` and returns a new `AncestralGraph` retaining all other edges so that d-separation checks isolate non-causal paths.

**Parameters:**
- `cause`: `GraphNode` — A node of a graph with only directed and bidirected edges.
- `effect`: `GraphNode` — Another node.

**Returns:** `AncestralGraph` — The graph without the edges from the cause into a node on a directed path from the cause to the effect, which leaves only the paths that are not causal to connect the two.

**Implementation Details:**
- Key calls: `AncestralGraph.from_edges`, `self.nodes`, `self.edges`, `self.directed_part.descendants`, `self.directed_part.ancestors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:555 (GeneralizedAdjustmentCriterion.back_door_graph)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:500 (test_removing_the_causal_first_edges_leaves_the_other_edges)`
