[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.causal_structure.learning`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py) (1001 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 12 classes, 0 top-level functions, 30 total functions/methods (30 active, 0 test-only, 0 unreferenced)

## Overview

Wraps `causal-learn` structure discovery algorithms (`PeterClarkStructureLearner`, `GreedyEquivalenceSearchStructureLearner`, `FastCausalInferenceStructureLearner`) behind `CausalStructureLearner` and `DiscretizedTableStructureLearner`, and adds `RelationalCausalStructureLearner` for multi-table `RelationalProbabilisticCircuit` models. Supports domain causal knowledge constraints, deterministic copy exclusion/restoration, per-scope ancestral learning, and writing learned edges back into a `ClassDiagram` as `CausalRelation` entries.

> **Module docstring:** Learning a causal graph from the rows a model is fitted on, with the Peter-Clark
algorithm, greedy equivalence search or fast causal inference of causal-learn
:cite:p:`zheng2024causal`, from a flat table or from the tables a relational circuit is
fitted on.

## Contents

- **Classes:** [`ConditionalIndependenceTest`](#class-conditionalindependencetest) (0 methods), [`GraphScore`](#class-graphscore) (0 methods), [`AdjacencyMatrixMark`](#class-adjacencymatrixmark) (1 methods), [`KnowledgeKind`](#class-knowledgekind) (1 methods), [`CausalStructureLearner`](#class-causalstructurelearner) (2 methods), [`DiscretizedTableStructureLearner`](#class-discretizedtablestructurelearner) (5 methods), [`PeterClarkStructureLearner`](#class-peterclarkstructurelearner) (1 methods), [`GreedyEquivalenceSearchStructureLearner`](#class-greedyequivalencesearchstructurelearner) (2 methods), [`FastCausalInferenceStructureLearner`](#class-fastcausalinferencestructurelearner) (4 methods), [`PartOfCollection`](#class-partofcollection) (1 methods), [`LearnedCausalStructure`](#class-learnedcausalstructure) (4 methods), [`RelationalCausalStructureLearner`](#class-relationalcausalstructurelearner) (9 methods)

## Classes

### Class `ConditionalIndependenceTest`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L83-L97`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L83-L97) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The conditional independence tests the Peter-Clark algorithm can run on discretized
columns, by the name causal-learn gives them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraphScore`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L100-L109`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L100-L109) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The scores greedy equivalence search can rate a graph of discretized columns by, by
the name causal-learn gives them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AdjacencyMatrixMark`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L112-L138`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L112-L138) | **Bases:** `IntEnum` | **Class references:** 2 prod, 2 test

How causal-learn's adjacency matrix marks the end of an edge at a node: entry ``[i,
j]` is the mark the edge between nodes `i` and `j` shows at `i``.

#### `AdjacencyMatrixMark.mark`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L134-L138`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L134-L138) (5 LOC)

```python
@property
def mark(self) -> EdgeMark
```

**Explanation:** Read-only property returning `EdgeMark[self.name]`.

**Returns:** `EdgeMark` — The same mark on a `GraphEdge`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 555)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:317 (DiscretizedTableStructureLearner.read_adjacency_matrix)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:316 (DiscretizedTableStructureLearner.read_adjacency_matrix)`
- Test references: `test/coraplex_test/test_costmaps.py:102 (test_a_merged_map_samples_on_the_terms_of_the_map_it_was_merged_into)`, `test/coraplex_test/test_costmaps.py:660 (test_a_candidate_faces_the_maps_origin_from_every_side)`, `test/coraplex_test/test_costmaps.py:805 (test_a_map_asked_for_no_candidates_says_so)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1665 (test_a_tool_center_point_goal_approaches_at_the_speed_asked_for)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1695 (test_a_tool_center_point_goal_turns_at_the_speed_asked_for)` (+550 more)

### Class `KnowledgeKind`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L141-L177`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L141-L177) | **Bases:** `StrEnum` | **Class references:** 5 prod, 6 test

The kinds of knowledge about a structure that are given before it is learned.

#### `KnowledgeKind.correction_under_latent_confounding`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L162-L177`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L162-L177) (16 LOC)

```python
@property
def correction_under_latent_confounding(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — What to do instead when a learner that allows hidden confounders is given this knowledge.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/exceptions.py:226 (UnsupportedKnowledgeUnderLatentConfounding.suggest_correction)`

### Class `CausalStructureLearner`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L180-L204`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L180-L204) | **Bases:** `ABC` | **Class references:** 4 prod, 4 test

Learns a causal graph from the rows of one table.

#### `CausalStructureLearner.graph_class`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L186-L190`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L186-L190) (5 LOC)

```python
@classproperty
def graph_class(cls) -> type[EdgeMarkedGraph]
```

**Explanation:** Class-level property returning `CausalGraph`.

**Returns:** `type[EdgeMarkedGraph]` — The kind of graph the learner learns.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Overridden by: `krrood.probabilistic_models.causal_structure.learning.DiscretizedTableStructureLearner.graph_class`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:711 (RelationalCausalStructureLearner.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:802 (RelationalCausalStructureLearner.learn_per_scope)`

#### `CausalStructureLearner.learn`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L193-L204`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L193-L204) (12 LOC)

```python
@abstractmethod
def learn(self, rows: pd.DataFrame, nodes: list[GraphNode], domain_knowledge: DomainCausalKnowledge) -> EdgeMarkedGraph
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `rows`: `pd.DataFrame` — The table, one column per node, named by the node.
- `nodes`: `list[GraphNode]` — The nodes to learn the graph over.
- `domain_knowledge`: `DomainCausalKnowledge` — What is known about the structure in advance.

**Returns:** `EdgeMarkedGraph` — The learned graph over the nodes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.causal_structure.learning.DiscretizedTableStructureLearner.learn`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:719 (RelationalCausalStructureLearner.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:773 (RelationalCausalStructureLearner.learn_per_scope)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:786 (RelationalCausalStructureLearner.learn_per_scope)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:955 (RelationalCausalStructureLearner.learn_part_edges)`

### Class `DiscretizedTableStructureLearner`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L208-L320`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L208-L320) | **Bases:** `CausalStructureLearner`, `Generic[MarkedGraphType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 9 test

Learns a causal graph from the table's columns discretized into a few levels each.

A subclass binds the kind of graph it learns.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `discretizer` | `Discretizer` | `field(default_factory=Discretizer)` | How the columns are turned into levels before learning. |

#### `DiscretizedTableStructureLearner.graph_class`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L218-L222`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L218-L222) (5 LOC)

```python
@classproperty
def graph_class(cls) -> type[EdgeMarkedGraph]
```

**Explanation:** Class-level property returning `cls.get_type_of_generic_parameter(parameter=MarkedGraphType)`.

**Returns:** `type[EdgeMarkedGraph]` — The kind of graph the learner learns, as the subclass binds it.

**Implementation Details:**
- Key calls: `cls.get_type_of_generic_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 1)
- Overrides: `krrood.probabilistic_models.causal_structure.learning.CausalStructureLearner.graph_class`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:250 (DiscretizedTableStructureLearner.learn)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_fast_causal_inference.py:128 (test_the_learner_learns_ancestral_graphs)`

#### `DiscretizedTableStructureLearner.learn`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L229-L263`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L229-L263) (35 LOC)

```python
def learn(self, rows: pd.DataFrame, nodes: list[GraphNode], domain_knowledge: DomainCausalKnowledge) -> MarkedGraphType
```

**Explanation:** Learns a causal graph from a flat pandas `DataFrame` (`rows`) over `nodes` subject to `domain_knowledge`. It validates all knowledge names, excludes deterministic copy variables and zero-variance constant columns from statistical testing, fits and applies `self.discretizer` to produce an integer matrix for `self.learn_edges`, and re-attaches each `DeterministicCopy` as a directed edge `source -> copy` in the constructed `self.graph_class`.

**Contract (Docstring):** Deterministic copies and columns that never vary are left out of the learning; a
copy is restored as a child of its source, and a constant column stays without
edges.

**Parameters:**
- `rows`: `pd.DataFrame` — The table, one column per node, named by the node.
- `nodes`: `list[GraphNode]` — The nodes to learn the graph over.
- `domain_knowledge`: `DomainCausalKnowledge` — What is known about the structure in advance.

**Returns:** `MarkedGraphType` — The learned graph over the nodes.

**Implementation Details:**
- Key calls: `self.graph_class.from_edges`, `self.learn_edges`, `levels.to_numpy`, `self.to_causal_learn_knowledge`, `domain_knowledge.restricted_to`, `GraphEdge.directed_edge`, `self.discretizer.fit_transform`, `rows[node.name].nunique`, `domain_knowledge.check_names`, `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.learning.CausalStructureLearner.learn) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.causal_structure.learning.CausalStructureLearner.learn`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_fast_causal_inference.py:53 (learned_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_learning.py:62 (graph_of)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:190 (learned_structure)`

#### `DiscretizedTableStructureLearner.learn_edges`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L266-L278`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L266-L278) (13 LOC)

```python
@abstractmethod
def learn_edges(self, *, levels: npt.NDArray[np.integer], nodes: list[GraphNode], domain_knowledge: CausalLearnKnowledge) -> list[GraphEdge]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `levels`: `npt.NDArray[np.integer]` — The discretized columns, one per node, in the order of the nodes.
- `nodes`: `list[GraphNode]` — The nodes to learn the edges between.
- `domain_knowledge`: `CausalLearnKnowledge` — What is known about them in advance.

**Returns:** `list[GraphEdge]` — The learned edges between them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.causal_structure.learning.PeterClarkStructureLearner.learn_edges`, `krrood.probabilistic_models.causal_structure.learning.GreedyEquivalenceSearchStructureLearner.learn_edges`, `krrood.probabilistic_models.causal_structure.learning.FastCausalInferenceStructureLearner.learn_edges`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:252 (DiscretizedTableStructureLearner.learn)`

#### `DiscretizedTableStructureLearner.to_causal_learn_knowledge`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L281-L301`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L281-L301) (21 LOC)

```python
@staticmethod
def to_causal_learn_knowledge(*, domain_knowledge: DomainCausalKnowledge) -> CausalLearnKnowledge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `domain_knowledge`: `DomainCausalKnowledge` — Domain knowledge about the learned variables.

**Returns:** `CausalLearnKnowledge` — The same knowledge as causal-learn takes it.

**Implementation Details:**
- Key calls: `translated.add_forbidden_by_node`, `CausalLearnNode`, `translated.add_required_by_node`, `enumerate`, `translated.add_node_to_tier`, `CausalLearnKnowledge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.causal_structure.learning.FastCausalInferenceStructureLearner.to_causal_learn_knowledge`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:255 (DiscretizedTableStructureLearner.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:505 (FastCausalInferenceStructureLearner.to_causal_learn_knowledge)`

#### `DiscretizedTableStructureLearner.read_adjacency_matrix`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L304-L320`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L304-L320) (17 LOC)

```python
@staticmethod
def read_adjacency_matrix(graph: npt.NDArray[np.integer], nodes: list[GraphNode]) -> list[GraphEdge]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graph`: `npt.NDArray[np.integer]` — causal-learn's adjacency matrix over the nodes.
- `nodes`: `list[GraphNode]` — Its nodes, in its order.

**Returns:** `list[GraphEdge]` — Its edges.

**Implementation Details:**
- Key calls: `GraphEdge`, `AdjacencyMatrixMark`, `np.argwhere`, `np.triu`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:357 (PeterClarkStructureLearner.learn_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:403 (GreedyEquivalenceSearchStructureLearner.learn_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:477 (FastCausalInferenceStructureLearner.learn_edges)`

### Class `PeterClarkStructureLearner`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L324-L357`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L324-L357) | **Bases:** `DiscretizedTableStructureLearner[CausalGraph]` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

The Peter-Clark algorithm in its order-independent form.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `significance_level` | `float` | `0.05` | The level below which a test's p-value rejects independence. |
| `independence_test` | `ConditionalIndependenceTest` | `ConditionalIndependenceTest.G_SQUARED` | The conditional independence test. |

#### `PeterClarkStructureLearner.learn_edges`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L341-L357`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L341-L357) (17 LOC)

```python
def learn_edges(self, *, levels: npt.NDArray[np.integer], nodes: list[GraphNode], domain_knowledge: CausalLearnKnowledge) -> list[GraphEdge]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `levels`: `npt.NDArray[np.integer]` — The discretized columns, one per node, in the order of the nodes.
- `nodes`: `list[GraphNode]` — The nodes to learn the edges between.
- `domain_knowledge`: `CausalLearnKnowledge` — What is known about them in advance.

**Returns:** `list[GraphEdge]` — The learned edges between them.

**Implementation Details:**
- Key calls: `self.read_adjacency_matrix`, `peter_clark`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.learning.DiscretizedTableStructureLearner.learn_edges) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.causal_structure.learning.DiscretizedTableStructureLearner.learn_edges`

### Class `GreedyEquivalenceSearchStructureLearner`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L361-L403`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L361-L403) | **Bases:** `DiscretizedTableStructureLearner[CausalGraph]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 3 test

Greedy equivalence search :cite:p:`chickering2002optimal`, which moves between
equivalence classes while that raises their score.

> **Note:**
    The domain causal knowledge does not restrict the search. It orients the edges
    the search leaves undirected, followed by the orientations they imply
    :cite:p:`meek1995causal`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `score` | `GraphScore` | `GraphScore.BAYESIAN_DIRICHLET_EQUIVALENT_UNIFORM` | The score of a graph. |

#### `GreedyEquivalenceSearchStructureLearner.minimum_variable_count`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L380-L384`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L380-L384) (5 LOC)

```python
@classproperty
def minimum_variable_count(cls) -> int
```

**Explanation:** Class-level property returning `3`.

**Returns:** `int` — The fewest variables causal-learn's score is defined for.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:398 (GreedyEquivalenceSearchStructureLearner.learn_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:397 (GreedyEquivalenceSearchStructureLearner.learn_edges)`

#### `GreedyEquivalenceSearchStructureLearner.learn_edges`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L386-L403`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L386-L403) (18 LOC)

```python
def learn_edges(self, *, levels: npt.NDArray[np.integer], nodes: list[GraphNode], domain_knowledge: CausalLearnKnowledge) -> list[GraphEdge]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `levels`: `npt.NDArray[np.integer]` — The discretized columns, one per node, in the order of the nodes.
- `nodes`: `list[GraphNode]` — The nodes to learn the edges between.
- `domain_knowledge`: `CausalLearnKnowledge` — What is known about them in advance.

**Returns:** `list[GraphEdge]` — The learned edges between them.

**Implementation Details:**
- Key calls: `self.read_adjacency_matrix`, `meek`, `orient_by_background_knowledge`, `greedy_equivalence_search`, `CausalLearnGraph`, `len`, `TooFewVariablesToScore`
- Raises: `TooFewVariablesToScore` (If there are fewer than `minimum_variable_count` nodes.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.learning.DiscretizedTableStructureLearner.learn_edges) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.causal_structure.learning.DiscretizedTableStructureLearner.learn_edges`

### Class `FastCausalInferenceStructureLearner`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L407-L507`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L407-L507) | **Bases:** `DiscretizedTableStructureLearner[AncestralGraph]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 7 test

Fast causal inference :cite:p:`spirtes2000causation`, which learns a partial
ancestral graph and so allows hidden variables that cause two or more of the table's
columns.

> **Note:**
    Tiers and forbidden edges are rejected: causal-learn turns each into a tail as
    well as an arrow, which claims a cause the data does not show once a hidden
    variable may cause both ends. Required edges are kept.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `significance_level` | `float` | `0.05` | The level below which a test's p-value rejects independence. |
| `independence_test` | `ConditionalIndependenceTest` | `ConditionalIndependenceTest.G_SQUARED` | The conditional independence test. |
| `maximum_conditioning_set_size` | `int \| None` | `None` | How many variables a test may condition on; `None` for no limit. |
| `maximum_discriminating_path_length` | `int \| None` | `None` | How long a discriminating path may be that orients an edge; `None` for no limit. |

#### `FastCausalInferenceStructureLearner.no_limit`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L444-L448`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L444-L448) (5 LOC)

```python
@classproperty
def no_limit(cls) -> int
```

**Explanation:** Class-level property returning `-1`.

**Returns:** `int` — The value causal-learn reads as no limit on a size or a length.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:488 (FastCausalInferenceStructureLearner.limit_of)`

#### `FastCausalInferenceStructureLearner.learn_edges`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L450-L481`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L450-L481) (32 LOC)

```python
def learn_edges(self, *, levels: npt.NDArray[np.integer], nodes: list[GraphNode], domain_knowledge: CausalLearnKnowledge) -> list[GraphEdge]
```

**Explanation:** Runs the `causal-learn` Fast Causal Inference (FCI) algorithm on discretized integer `levels` to recover a Partial Ancestral Graph permitting latent confounders. It suppresses stdout, passes `independence_test`, `significance_level`, depth/path limits, and `domain_knowledge` to `fast_causal_inference`, parses the returned adjacency matrix into an `AncestralGraph`, and calls `weaken_contradicted_arrows()` so arrows contradicted by learned directed paths are converted to circle marks.

**Contract (Docstring):** Unlike `DiscretizedTableStructureLearner.learn_edges`, an arrow that the
learned edges' own directed paths contradict is learned as a circle, see
`AncestralGraph.weaken_contradicted_arrows`.

**Parameters:**
- `levels`: `npt.NDArray[np.integer]` — The discretized columns, one per node, in the order of the nodes.
- `nodes`: `list[GraphNode]` — The nodes to learn the edges between.
- `domain_knowledge`: `CausalLearnKnowledge` — What is known about them in advance.

**Returns:** `list[GraphEdge]` — The learned edges between them.

**Implementation Details:**
- Key calls: `AncestralGraph.from_edges(nodes=nodes, edges=self.read_adjacency_matrix(graph.graph, nodes)).weaken_contradicted_arrows(`, `AncestralGraph.from_edges(nodes=nodes, edges=self.read_adjacency_matrix(graph.graph, nodes)).weaken_contradicted_arrows`, `AncestralGraph.from_edges`, `self.read_adjacency_matrix`, `contextlib.redirect_stdout`, `io.StringIO`, `fast_causal_inference`, `self.limit_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.learning.DiscretizedTableStructureLearner.learn_edges) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.causal_structure.learning.DiscretizedTableStructureLearner.learn_edges`

#### `FastCausalInferenceStructureLearner.limit_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L483-L488`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L483-L488) (6 LOC)

```python
def limit_of(self, *, maximum: int | None) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `maximum`: `int | None` — A limit, or `None` for none.

**Returns:** `int` — The limit as causal-learn takes it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:468 (FastCausalInferenceStructureLearner.learn_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:467 (FastCausalInferenceStructureLearner.learn_edges)`

#### `FastCausalInferenceStructureLearner.to_causal_learn_knowledge`

- **Kind:** `staticmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L491-L507`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L491-L507) (17 LOC)

```python
@staticmethod
def to_causal_learn_knowledge(*, domain_knowledge: DomainCausalKnowledge) -> CausalLearnKnowledge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `domain_knowledge`: `DomainCausalKnowledge` — Domain knowledge about the learned variables.

**Returns:** `CausalLearnKnowledge` — The same knowledge as causal-learn takes it.

**Implementation Details:**
- Key calls: `DiscretizedTableStructureLearner.to_causal_learn_knowledge`, `UnsupportedKnowledgeUnderLatentConfounding`, `any`
- Raises: `UnsupportedKnowledgeUnderLatentConfounding` (If the knowledge has tiers or forbidden edges.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.learning.DiscretizedTableStructureLearner.to_causal_learn_knowledge) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.causal_structure.learning.DiscretizedTableStructureLearner.to_causal_learn_knowledge`

### Class `PartOfCollection`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L514-L533`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L514-L533) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

One part of a collection, as a query's variable names it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collection` | `str` | *(required)* | The name of the collection. |
| `index` | `int` | *(required)* | The position of the part in it. |

#### `PartOfCollection.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L529-L533`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L529-L533) (5 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Returns a human-readable string representation of the instance.

**Returns:** `str` — The part as `collection[index]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `LearnedCausalStructure`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L537-L630`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L537-L630) | **Decorators:** `@dataclass` | **Class references:** 10 prod, 9 test

The causal structure learned for one class, ready to choose the variables a causal
query about the class adjusts for.

Its edges are the causal relations of the class in a class diagram, read as they are
when asked.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relations` | `CausalRelationsOfClass` | *(required)* | The causal relations of the class. |
| `nodes` | `list[GraphNode]` | *(required)* | A node for each variable of the class's model. |
| `training_rows` | `pd.DataFrame` | *(required)* | The model's training rows, one column per example-level node, named as the graph's nodes are, which rank the valid adjustment sets by their support. |
| `graph_class` | `type[EdgeMarkedGraph]` | `CausalGraph` | The kind of graph the causal relations are read as; one not closed under union is learned once per scope, for the class table and for each collection. |

#### `LearnedCausalStructure.selector`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L569-L574`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L569-L574) (6 LOC)

```python
@property
def selector(self) -> AdjustmentSelector
```

**Explanation:** Read-only property returning `self.selector_of(scope=None)`.

**Returns:** `AdjustmentSelector` — What chooses an adjustment set from the class's causal relations, of the class table's graph for a graph learned once per scope.

**Implementation Details:**
- Key calls: `self.selector_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 10)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:586 (LearnedCausalStructure.selector_covering)`
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:584 (test_the_class_scope_graph_holds_no_part_attribute)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:144 (test_learned_graph_variables_match_query_variables)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:173 (test_statistics_are_aggregation_nodes)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:195 (test_every_learned_edge_is_a_causal_relation_of_the_class)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:214 (test_relearning_replaces_the_causal_relations_of_the_class)` (+5 more)

#### `LearnedCausalStructure.selector_covering`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L576-L587`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L576-L587) (12 LOC)

```python
def selector_covering(self, *, variable_names: list[str]) -> AdjustmentSelector
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_names`: `list[str]` — The names of a query's cause, effect and declared confounders.

**Returns:** `AdjustmentSelector` — What chooses an adjustment set among them: `selector`, or for a graph learned once per scope, that of the collection whose part they reach.

**Implementation Details:**
- Key calls: `self.selector_of`, `self.scope_of`
- Raises: `QuerySpansSeveralParts` (If, for a graph learned once per scope, they reach two collections or two parts of one.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:435 (ProbabilisticBackend._selector_for)`
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:595 (test_the_collection_scope_graph_is_the_measured_confounders_graph)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:627 (test_a_query_about_two_parts_is_refused)`

#### `LearnedCausalStructure.selector_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L589-L606`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L589-L606) (18 LOC)

```python
def selector_of(self, *, scope: str | None) -> AdjustmentSelector
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scope`: `str | None` — The collection whose table a graph was learned from, or `None` for the class table.

**Returns:** `AdjustmentSelector` — What chooses an adjustment set from the graph of that scope, over its nodes: every node for a graph that is closed under union, else the class table's nodes and those of the collection's parts.

**Implementation Details:**
- Key calls: `AdjustmentSelector`, `self.relations.causal_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:574 (LearnedCausalStructure.selector)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:587 (LearnedCausalStructure.selector_covering)`

#### `LearnedCausalStructure.scope_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L608-L630`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L608-L630) (23 LOC)

```python
def scope_of(self, *, variable_names: list[str]) -> str | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_names`: `list[str]` — The names of a query's variables.

**Returns:** `str | None` — The collection whose one part the variables reach; `None` if they reach no part.

**Implementation Details:**
- Key calls: `len`, `QuerySpansSeveralParts`, `sorted`, `str`, `PartOfCollection`, `node.part_index_of`
- Raises: `QuerySpansSeveralParts` (If they reach two collections or two parts of one.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:587 (LearnedCausalStructure.selector_covering)`

### Class `RelationalCausalStructureLearner`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L637-L1001`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L637-L1001) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 17 test

Learns a causal graph over a relational circuit's variables: over the instances'
attributes and aggregation statistics from the class table, and over each
exchangeable part's attributes, with the statistics, from that part's table.

A part attribute is one template node for every part of its collection, named
`Class.collection.attribute`. The circuit lets an instance's attributes reach a
part's attributes only through the aggregation statistics, so without an
`example_to_part_check` no edge joins an instance attribute and a part
attribute.

The learned graph is kept in a class diagram, as causal relations of the circuit's
class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_diagram` | `ClassDiagram` | *(required)* | The diagram that keeps the learned relations, holding every class an attribute of the circuit's variables belongs to. |
| `learner` | `CausalStructureLearner` | `field(default_factory=PeterClarkStructureLearner)` | What learns the graph of each table. |
| `example_to_part_check` | `ExampleToPartCheck \| None` | `None` | What finds the instance attributes that depend on a part attribute even given the aggregation statistics and any one other attribute the dependence could run through.  Each such pair is joined by an edge from the instance attribute to the part attribute, as the circuit draws an instance before its parts, unless the domain causal knowledge's tiers place the part attribute first. |
| `part_draw_seed` | `int` | `0` | The seed of the draw of one part per instance, for a learner that learns one graph per scope. |

#### `RelationalCausalStructureLearner.learn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L680-L745`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L680-L745) (66 LOC)

```python
def learn(self, circuit: RelationalProbabilisticCircuit, instances: list[Any], domain_knowledge: DomainCausalKnowledge | None=None) -> LearnedCausalStructure
```

**Explanation:** Top-level orchestrator that learns the causal structure of a fitted `RelationalProbabilisticCircuit` from its training `instances` and optional `domain_knowledge`. It extracts `RelationalTrainingTables`, labels class-level variables as `AGGREGATION_STATISTIC` or `EXAMPLE_ATTRIBUTE`, dispatches to `learn_per_scope` when the graph class (e.g., `AncestralGraph`) is not closed under union, or otherwise learns the class table, each part table (`learn_part_edges`), and cross-level edges (`learn_example_to_part_edges`), recording all learned edges in `self.class_diagram`.

**Parameters:**
- `circuit`: `RelationalProbabilisticCircuit` — A fitted relational circuit.
- `instances`: `list[Any]` — The instances it was fitted on.
- `domain_knowledge`: `DomainCausalKnowledge | None` = `None` — What is known about the structure in advance, naming part attributes by their template node.

**Returns:** `LearnedCausalStructure` — The structure learned from the circuit's training tables.

**Implementation Details:**
- Key calls: `LearnedCausalStructure`, `self.record_in_class_diagram`, `tables.part_tables.items`, `self.part_node_of_column`, `self.create_part_nodes`, `self.learn_part_edges`, `part_node_of_column.values`, `self.learn_example_to_part_edges`, `list`, `example_graph.edges` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 15)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:177 (TrialModel.causal_structure)`
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:498 (structure_of_pours)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:658 (test_an_example_to_part_check_is_refused_with_a_learner_per_scope)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:436 (test_derived_count_survives_the_relational_trim)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:144 (test_learned_graph_variables_match_query_variables)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:173 (test_statistics_are_aggregation_nodes)` (+10 more)

#### `RelationalCausalStructureLearner.learn_per_scope`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L747-L803`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L747-L803) (57 LOC)

```python
def learn_per_scope(self, *, circuit: RelationalProbabilisticCircuit, tables: RelationalTrainingTables, example_nodes: list[GraphNode], domain_knowledge: DomainCausalKnowledge) -> LearnedCausalStructure
```

**Explanation:** Learns scope-separated causal graphs for relational circuits when the underlying learner's graph class is not closed under union (such as FCI producing `AncestralGraph`s). It rejects `example_to_part_check` with `UnsupportedKnowledgeUnderLatentConfounding`, learns the class-level scope (`None`), and for each part collection joins `tables.example_rows` with one randomly sampled part per instance (`one_part_per_example(seed=self.part_draw_seed)`) to learn a separate graph per collection scope before recording them in the class diagram.

**Parameters:**
- `circuit`: `RelationalProbabilisticCircuit` — A fitted relational circuit.
- `tables`: `RelationalTrainingTables` — Its training tables.
- `example_nodes`: `list[GraphNode]` — The nodes of the class table.
- `domain_knowledge`: `DomainCausalKnowledge` — What is known about the structure in advance.

**Returns:** `LearnedCausalStructure` — The structure of one graph learned from the class table, and one per collection from a table that pairs every instance with one of its parts, drawn at random, as a learner whose graphs are not closed under union needs.

**Implementation Details:**
- Key calls: `LearnedCausalStructure`, `self.record_in_class_diagram`, `tables.part_tables.items`, `self.part_node_of_column`, `self.create_part_nodes`, `list`, `part_node_of_column.values`, `self.learner.learn(rows=self.collection_rows(example_rows=tables.example_rows, table=table.one_part_per_example(seed=sel`, `self.learner.learn`, `self.collection_rows` (+4 more)
- Raises: `UnsupportedKnowledgeUnderLatentConfounding` (If an `example_to_part_check` is given.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:712 (RelationalCausalStructureLearner.learn)`

#### `RelationalCausalStructureLearner.collection_rows`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L806-L829`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L806-L829) (24 LOC)

```python
@staticmethod
def collection_rows(*, example_rows: pd.DataFrame, table: PartTrainingTable, part_node_of_column: dict[str, GraphNode]) -> pd.DataFrame
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `example_rows`: `pd.DataFrame` — The class table.
- `table`: `PartTrainingTable` — A part table with one row per instance.
- `part_node_of_column`: `dict[str, GraphNode]` — The template nodes of the part's attributes, by column.

**Returns:** `pd.DataFrame` — Each instance's row of the class table, followed by its part's attributes, named by their template nodes.

**Implementation Details:**
- Key calls: `pd.concat`, `example_rows.iloc[table.example_positions].reset_index`, `parts.reset_index`, `table.rows.drop(columns=table.aggregation_names).rename`, `table.rows.drop`, `part_node_of_column.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:787 (RelationalCausalStructureLearner.learn_per_scope)`

#### `RelationalCausalStructureLearner.record_in_class_diagram`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L831-L871`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L831-L871) (41 LOC)

```python
def record_in_class_diagram(self, circuit: RelationalProbabilisticCircuit, edges_by_scope: dict[str | None, list[GraphEdge]]) -> CausalRelationsOfClass
```

**Explanation:** Persists learned relational causal edges (`edges_by_scope`) into `self.class_diagram` for the class owned by `circuit`. It builds `CausalEndpoint` objects for both class-level features and every exchangeable part template's features via `create_endpoints`, maps node names to endpoints, and calls `CausalRelationsOfClass.replace_relations` with `CausalRelation` instances carrying endpoint marks and collection scopes.

**Contract (Docstring):** Replace the causal relations of the circuit's class in `class_diagram`
with the learned edges.

**Parameters:**
- `circuit`: `RelationalProbabilisticCircuit` — A fitted relational circuit.
- `edges_by_scope`: `dict[str | None, list[GraphEdge]]` — The learned edges of each scope: `None` for the class table or for a graph not learned per scope, else the collection's name.

**Returns:** `CausalRelationsOfClass` — The causal relations of the class.

**Implementation Details:**
- Key calls: `relations.replace_relations`, `CausalRelation`, `edges_by_scope.items`, `circuit.exchangeable_distribution_templates.items`, `self.create_endpoints`, `relations.owner.get_field`, `CausalRelationsOfClass`, `self.class_diagram.get_wrapped_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:742 (RelationalCausalStructureLearner.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:799 (RelationalCausalStructureLearner.learn_per_scope)`

#### `RelationalCausalStructureLearner.create_endpoints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L873-L897`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L873-L897) (25 LOC)

```python
def create_endpoints(self, extractor: FeatureExtractor, collection: WrappedField | None) -> list[CausalEndpoint]
```

**Explanation:** Converts every feature in a `FeatureExtractor` into a structured `CausalEndpoint` for class-diagram storage, optionally prefixed by a `collection` `WrappedField` for part-level features. Aggregation features (`extractor.aggregation_features`) become `StatisticEndpoint` instances, while regular attribute features become `AttributeEndpoint` instances constructed along `feature._access_path_` via `AttributeEndpoint.along`.

**Parameters:**
- `extractor`: `FeatureExtractor` — The feature extractor of the circuit's class, or of the parts in one of its collections.
- `collection`: `WrappedField | None` — The field of the class holding those parts, or `None` for the class itself.

**Returns:** `list[CausalEndpoint]` — The variable of the class each feature is.

**Implementation Details:**
- Key calls: `StatisticEndpoint`, `AttributeEndpoint`, `AttributeEndpoint.along`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:849 (RelationalCausalStructureLearner.record_in_class_diagram)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:851 (RelationalCausalStructureLearner.record_in_class_diagram)`

#### `RelationalCausalStructureLearner.create_part_nodes`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L900-L921`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L900-L921) (22 LOC)

```python
@staticmethod
def create_part_nodes(circuit: RelationalProbabilisticCircuit, part: str) -> list[GraphNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `circuit`: `RelationalProbabilisticCircuit` — A fitted relational circuit.
- `part`: `str` — One of its exchangeable parts.

**Returns:** `list[GraphNode]` — One template node per attribute of the part.

**Implementation Details:**
- Key calls: `GraphNode`, `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:727 (RelationalCausalStructureLearner.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:782 (RelationalCausalStructureLearner.learn_per_scope)`

#### `RelationalCausalStructureLearner.part_node_of_column`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L924-L933`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L924-L933) (10 LOC)

```python
@staticmethod
def part_node_of_column(part: str, part_nodes: list[GraphNode]) -> dict[str, GraphNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `part`: `str` — An exchangeable part.
- `part_nodes`: `list[GraphNode]` — The template nodes of its attributes.

**Returns:** `dict[str, GraphNode]` — Each template node by the name the part's training table gives its column.

**Implementation Details:**
- Key calls: `node.name.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:726 (RelationalCausalStructureLearner.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:781 (RelationalCausalStructureLearner.learn_per_scope)`

#### `RelationalCausalStructureLearner.learn_part_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L935-L964`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L935-L964) (30 LOC)

```python
def learn_part_edges(self, rows: pd.DataFrame, part_node_of_column: dict[str, GraphNode], example_nodes: list[GraphNode], domain_knowledge: DomainCausalKnowledge) -> list[GraphEdge]
```

**Explanation:** Learns causal edges touching an exchangeable part collection's attributes from that part's training table (`rows`). It filters `example_nodes` down to aggregation statistics present as columns in `rows`, renames part columns to match their template `GraphNode` names, invokes `self.learner.learn` with domain knowledge restricted to those variables, and returns only edges incident to at least one part attribute node.

**Parameters:**
- `rows`: `pd.DataFrame` — The training table of an exchangeable part.
- `part_node_of_column`: `dict[str, GraphNode]` — The template nodes of its attributes, by column.
- `example_nodes`: `list[GraphNode]` — The nodes of the class table.
- `domain_knowledge`: `DomainCausalKnowledge` — What is known about the structure in advance.

**Returns:** `list[GraphEdge]` — The edges learned from the part's table that touch a part attribute.

**Implementation Details:**
- Key calls: `graph.edges`, `self.learner.learn`, `domain_knowledge.restricted_to`, `rows.rename`, `part_node_of_column.items`, `list`, `part_node_of_column.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:729 (RelationalCausalStructureLearner.learn)`

#### `RelationalCausalStructureLearner.learn_example_to_part_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:L966-L1001`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py#L966-L1001) (36 LOC)

```python
def learn_example_to_part_edges(self, part: str, tables: RelationalTrainingTables, part_node_of_column: dict[str, GraphNode], part_edges: list[GraphEdge], example_nodes: list[GraphNode], domain_knowledge: DomainCausalKnowledge) -> list[GraphEdge]
```

**Explanation:** Discovers direct cross-level causal edges between instance-level attributes and part-level attributes whenever `self.example_to_part_check` is configured (returning `[]` otherwise). It builds a `PartAttributeAdjacency` from already-learned `part_edges`, runs `dependences_given_another_attribute` on `tables.example_rows` and `tables.part_tables[part]`, and orients each surviving dependence into a directed `GraphEdge` via `domain_knowledge.orient_edge`.

**Parameters:**
- `part`: `str` — An exchangeable part.
- `tables`: `RelationalTrainingTables` — The circuit's training tables.
- `part_node_of_column`: `dict[str, GraphNode]` — The template nodes of the part's attributes, by column.
- `part_edges`: `list[GraphEdge]` — The edges learned from the part's table.
- `example_nodes`: `list[GraphNode]` — The nodes of the class table.
- `domain_knowledge`: `DomainCausalKnowledge` — What is known about the structure in advance.

**Returns:** `list[GraphEdge]` — An edge for every dependence `example_to_part_check` keeps between an instance attribute and an attribute of the part; none without a check.

**Implementation Details:**
- Key calls: `domain_knowledge.orient_edge`, `self.example_to_part_check.dependences_given_another_attribute`, `PartAttributeAdjacency.from_part_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:733 (RelationalCausalStructureLearner.learn)`
