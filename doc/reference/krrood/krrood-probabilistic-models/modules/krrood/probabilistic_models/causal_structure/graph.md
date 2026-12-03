[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.causal_structure.graph`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py) (746 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 10 classes, 0 top-level functions, 48 total functions/methods (44 active, 4 test-only, 0 unreferenced)

## Overview

Implements the core causal graph data structures: `EdgeMark`, `NodeLevel`, `GraphNode`, `GraphEdge`, `MemberGraph` (a directed acyclic graph supporting d-separation), `EdgeMarkedGraph`, and `CausalGraph` (CPDAGs/PDAGs with JSON serialization and equivalence-class enumeration via `_member_graphs`). Forms the structural foundation for causal discovery and adjustment-set identification across flat and relational probabilistic models.

> **Module docstring:** A causal graph over the variables of a fitted model: which variables cause which, as far
as the data settles it, and the directed acyclic graphs it stands for.

## Contents

- **Classes:** [`EdgeMark`](#class-edgemark) (2 methods), [`NodeLevel`](#class-nodelevel) (0 methods), [`GraphNode`](#class-graphnode) (6 methods), [`GraphEdge`](#class-graphedge) (16 methods), [`ColliderPatternInCausalGraph`](#class-colliderpatternincausalgraph) (0 methods), [`MemberGraph`](#class-membergraph) (2 methods), [`NodeReference`](#class-nodereference) (1 methods), [`CausalGraphJSONKey`](#class-causalgraphjsonkey) (0 methods), [`EdgeMarkedGraph`](#class-edgemarkedgraph) (14 methods), [`CausalGraph`](#class-causalgraph) (7 methods)

## Classes

### Class `EdgeMark`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L38-L83`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L38-L83) | **Bases:** `StrEnum` | **Class references:** 33 prod, 50 test

What an edge shows at one of its ends.

#### `EdgeMark.symbol_at_start`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L60-L70`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L60-L70) (11 LOC)

```python
@property
def symbol_at_start(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — How the mark is drawn at the left end of an edge, as in `o->`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:363 (GraphEdge.__str__)`

#### `EdgeMark.symbol_at_end`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L73-L83`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L73-L83) (11 LOC)

```python
@property
def symbol_at_end(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — How the mark is drawn at the right end of an edge, as in `o->`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:364 (GraphEdge.__str__)`

### Class `NodeLevel`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L86-L104`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L86-L104) | **Bases:** `StrEnum` | **Class references:** 9 prod, 23 test

What a node of a relational model's graph stands for.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraphNode`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L108-L186`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L108-L186) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 50 prod, 28 test

A node of a causal graph, standing for one variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Variable` | *(required)* | The variable, named as a query's parameters name it. |
| `level` | `NodeLevel` | *(required)* | What the variable stands for. |
| `collection` | `str \| None` | `None` | The name of the collection whose parts the variable is an attribute of, for a `NodeLevel.PART_ATTRIBUTE` node. |

#### `GraphNode.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L130-L134`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L130-L134) (5 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `self.variable.name`.

**Returns:** `str` — The name of the node's variable.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 45, tests: 48)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:125 (DomainCausalKnowledge.orient_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:124 (DomainCausalKnowledge.orient_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:123 (DomainCausalKnowledge.orient_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/exceptions.py:104 (NotAnEndOfTheEdge.error_message)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/exceptions.py:273 (InvalidAdjustmentSet.error_message)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:140 (GraphNode.__lt__)` (+5 more)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:102 (TrueGraph.maximal_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:155 (mark_of_endpoint)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:61 (names_of)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:214 (causal_learn_graph_of)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:222 (causal_learn_graph_of)` (+43 more)

#### `GraphNode.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L136-L140`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L136-L140) (5 LOC)

```python
def __lt__(self, other: GraphNode) -> bool
```

**Explanation:** Order nodes by name, wherever an order is needed.

**Parameters:**
- `other`: `GraphNode`

**Returns:** `bool` — Returns `self.name < other.name`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphNode.variable_of_part`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L142-L156`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L142-L156) (15 LOC)

```python
def variable_of_part(self, index: int) -> Variable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `index`: `int` — The position of one part in the collection.

**Returns:** `Variable` — The variable of that part's copy of the attribute, named `Class.collection[index].attribute` after the node's `Class.collection.attribute`.

**Implementation Details:**
- Key calls: `replace`, `NotAPartAttribute`
- Raises: `NotAPartAttribute` (If the node is not an attribute of a collection's parts.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:443 (NodeReference.variable)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:376 (test_variable_of_part_names_the_indexed_copy)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:384 (test_part_index_of_reads_the_position_back_from_the_copy)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:415 (test_reference_of_a_copy_names_the_node_and_the_part)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:418 (test_reference_of_a_copy_names_the_node_and_the_part)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:153 (test_learned_graph_variables_match_query_variables)`

#### `GraphNode.part_index_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L158-L170`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L158-L170) (13 LOC)

```python
def part_index_of(self, variable_name: str) -> int | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_name`: `str` — The name of a query's variable.

**Returns:** `int | None` — The position of the part whose copy of the attribute the variable is, the inverse of `variable_of_part`; `None` if it is no such copy.

**Implementation Details:**
- Key calls: `index.isdigit`, `int`, `len`, `variable_name.startswith`, `variable_name.endswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:542 (EdgeMarkedGraph.reference_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:620 (LearnedCausalStructure.scope_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:384 (test_part_index_of_reads_the_position_back_from_the_copy)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:397 (test_part_index_of_is_none_for_a_variable_that_is_no_copy)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:405 (test_part_index_of_is_none_for_a_node_of_no_part)`

#### `GraphNode._part_variable_name_start`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L173-L178`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L173-L178) (6 LOC)

```python
@property
def _part_variable_name_start(self) -> str
```

**Explanation:** Read-only property returning `self.name.split(f'.{self.collection}.', 1)[0] + f'.{self.collection}['`.

**Returns:** `str` — What a part's copy of the attribute is named before the part's position, `Class.collection[`.

**Implementation Details:**
- Key calls: `self.name.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:155 (GraphNode.variable_of_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:166 (GraphNode.part_index_of)`

#### `GraphNode._part_variable_name_end`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L181-L186`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L181-L186) (6 LOC)

```python
@property
def _part_variable_name_end(self) -> str
```

**Explanation:** Read-only property returning `'].' + self.name.split(f'.{self.collection}.', 1)[1]`.

**Returns:** `str` — What a part's copy of the attribute is named after the part's position, `].attribute`.

**Implementation Details:**
- Key calls: `self.name.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:155 (GraphNode.variable_of_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:166 (GraphNode.part_index_of)`

### Class `GraphEdge`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L190-L365`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L190-L365) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 43 prod, 50 test

An edge between two nodes, with what it shows at each end.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `first` | `GraphNode` | *(required)* | The node at one end. |
| `second` | `GraphNode` | *(required)* | The node at the other end. |
| `mark_at_first` | `EdgeMark` | *(required)* | What the edge shows at `first`. |
| `mark_at_second` | `EdgeMark` | *(required)* | What the edge shows at `second`. |

#### `GraphEdge.directed_edge`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L216-L222`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L216-L222) (7 LOC)

```python
@classmethod
def directed_edge(cls, parent: GraphNode, child: GraphNode) -> GraphEdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent`: `GraphNode` — The cause.
- `child`: `GraphNode` — What it causes.

**Returns:** `GraphEdge` — The edge `parent → child`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 37)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:215 (AncestralGraph.definite_edge_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:218 (AncestralGraph.definite_edge_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:127 (DomainCausalKnowledge.orient_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:128 (DomainCausalKnowledge.orient_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:260 (DiscretizedTableStructureLearner.learn)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:89 (TrueGraph.causal_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:252 (declared_confounder_of_covariates)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:251 (declared_confounder_of_covariates)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:250 (declared_confounder_of_covariates)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:249 (declared_confounder_of_covariates)` (+32 more)

#### `GraphEdge.undirected_edge`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L225-L231`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L225-L231) (7 LOC)

```python
@classmethod
def undirected_edge(cls, first: GraphNode, second: GraphNode) -> GraphEdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `first`: `GraphNode` — The node at one end.
- `second`: `GraphNode` — The node at the other end.

**Returns:** `GraphEdge` — The edge `first — second`, whose direction the data leaves open.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/graphs.py:48 (graph_of)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:95 (EveryPairJoinedLearner.learn)`

#### `GraphEdge.bidirected_edge`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L234-L241`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L234-L241) (8 LOC)

```python
@classmethod
def bidirected_edge(cls, *, first: GraphNode, second: GraphNode) -> GraphEdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `first`: `GraphNode` — The node at one end.
- `second`: `GraphNode` — The node at the other end.

**Returns:** `GraphEdge` — The edge `first ↔ second`: neither causes the other, and a hidden variable causes both.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:253 (declared_confounder_of_covariates)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:241 (test_the_edge_constructors_put_their_marks_at_the_named_ends)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:323 (test_an_edge_is_drawn_with_its_marks_between_its_nodes)`

#### `GraphEdge.partially_directed_edge`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L244-L252`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L244-L252) (9 LOC)

```python
@classmethod
def partially_directed_edge(cls, *, circle_end: GraphNode, arrow_end: GraphNode) -> GraphEdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `circle_end`: `GraphNode` — The node that may or may not cause the other.
- `arrow_end`: `GraphNode` — The node that does not cause the other.

**Returns:** `GraphEdge` — The edge `circle_end o→ arrow_end`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:352 (test_an_arrow_at_an_ancestor_of_the_other_end_becomes_a_circle)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:368 (test_a_path_through_a_partially_directed_edge_contradicts_an_arrow)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_fast_causal_inference.py:118 (test_pure_hidden_confounding_is_learned_with_circles_at_both_causes)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_fast_causal_inference.py:117 (test_pure_hidden_confounding_is_learned_with_circles_at_both_causes)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:242 (test_the_edge_constructors_put_their_marks_at_the_named_ends)` (+2 more)

#### `GraphEdge.nondirected_edge`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L255-L261`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L255-L261) (7 LOC)

```python
@classmethod
def nondirected_edge(cls, *, first: GraphNode, second: GraphNode) -> GraphEdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `first`: `GraphNode` — The node at one end.
- `second`: `GraphNode` — The node at the other end.

**Returns:** `GraphEdge` — The edge `first o–o second`, about which the data settles nothing.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:173 (test_a_graph_without_a_representative_leaves_the_effect_unidentified)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:172 (test_a_graph_without_a_representative_leaves_the_effect_unidentified)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:171 (test_a_graph_without_a_representative_leaves_the_effect_unidentified)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:170 (test_a_graph_without_a_representative_leaves_the_effect_unidentified)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:243 (test_the_edge_constructors_put_their_marks_at_the_named_ends)`

#### `GraphEdge.is_directed`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L264-L271`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L264-L271) (8 LOC)

```python
@property
def is_directed(self) -> bool
```

**Explanation:** Read-only property returning `{self.mark_at_first, self.mark_at_second} == {EdgeMark.TAIL, EdgeMark.ARROW}`.

**Returns:** `bool` — Whether the edge shows a tail at one end and an arrow at the other.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 6, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:337 (AncestralGraph.is_parent_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:320 (GraphEdge.parent)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:330 (GraphEdge.child)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:237 (test_visibility_agrees_with_causal_learn_on_every_directed_edge)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:315 (test_the_representative_of_a_nondirected_triangle_is_a_directed_acyclic_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:222 (test_an_edge_belongs_to_the_kinds_its_marks_give)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_learning.py:85 (test_collider_is_oriented_without_tiers)`

#### `GraphEdge.is_undirected`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L274-L278`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L274-L278) (5 LOC)

```python
@property
def is_undirected(self) -> bool
```

**Explanation:** Read-only property returning `self.mark_at_first is self.mark_at_second is EdgeMark.TAIL`.

**Returns:** `bool` — Whether the edge shows a tail at both ends.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:680 (CausalGraph.member_graphs)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:736 (CausalGraph.undirected_edges_in_connected_order)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:223 (test_an_edge_belongs_to_the_kinds_its_marks_give)`

#### `GraphEdge.is_bidirected`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L281-L285`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L281-L285) (5 LOC)

```python
@property
def is_bidirected(self) -> bool
```

**Explanation:** Read-only property returning `self.mark_at_first is self.mark_at_second is EdgeMark.ARROW`.

**Returns:** `bool` — Whether the edge shows an arrow at both ends.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:282 (AncestralGraph.weakened_edge)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:224 (test_an_edge_belongs_to_the_kinds_its_marks_give)`

#### `GraphEdge.is_partially_directed`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L288-L295`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L288-L295) (8 LOC)

```python
@property
def is_partially_directed(self) -> bool
```

**Explanation:** Read-only property returning `{self.mark_at_first, self.mark_at_second} == {EdgeMark.CIRCLE, EdgeMark.ARROW}`.

**Returns:** `bool` — Whether the edge shows a circle at one end and an arrow at the other.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:211 (AncestralGraph.definite_edge_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:225 (test_an_edge_belongs_to_the_kinds_its_marks_give)`

#### `GraphEdge.is_nondirected`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L298-L302`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L298-L302) (5 LOC)

```python
@property
def is_nondirected(self) -> bool
```

**Explanation:** Read-only property returning `self.mark_at_first is self.mark_at_second is EdgeMark.CIRCLE`.

**Returns:** `bool` — Whether the edge shows a circle at both ends.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:216 (AncestralGraph.definite_edge_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:226 (test_an_edge_belongs_to_the_kinds_its_marks_give)`

#### `GraphEdge.implies_selection_bias`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L305-L312`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L305-L312) (8 LOC)

```python
@property
def implies_selection_bias(self) -> bool
```

**Explanation:** Read-only property returning `EdgeMark.TAIL in marks and EdgeMark.ARROW not in marks`.

**Returns:** `bool` — Whether, read as an edge of an ancestral graph, the edge says the rows were selected by a variable both ends cause: a tail at one end and no arrow at the other.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:159 (AncestralGraph.has_selection_bias_edge)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:227 (test_an_edge_belongs_to_the_kinds_its_marks_give)`

#### `GraphEdge.parent`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L315-L322`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L315-L322) (8 LOC)

```python
@property
def parent(self) -> GraphNode
```

**Explanation:** Read-only property returning `self.first if self.mark_at_first is EdgeMark.TAIL else self.second`.

**Returns:** `GraphNode` — The node at the tail of a directed edge.

**Implementation Details:**
- Key calls: `NotADirectedEdge`
- Raises: `NotADirectedEdge` (If the edge is not directed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 10, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:309 (AncestralGraph.is_visible)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:337 (AncestralGraph.is_parent_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:270 (test_an_edge_that_is_not_directed_has_no_parent_or_child)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:282 (test_a_directed_edge_written_backwards_names_its_parent_and_child)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_learning.py:83 (test_collider_is_oriented_without_tiers)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_learning.py:166 (test_continuous_columns_are_tested_after_discretization)`

#### `GraphEdge.child`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L325-L332`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L325-L332) (8 LOC)

```python
@property
def child(self) -> GraphNode
```

**Explanation:** Read-only property returning `self.second if self.mark_at_first is EdgeMark.TAIL else self.first`.

**Returns:** `GraphNode` — The node at the arrow of a directed edge.

**Implementation Details:**
- Key calls: `NotADirectedEdge`
- Raises: `NotADirectedEdge` (If the edge is not directed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 107, tests: 150)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:309 (AncestralGraph.is_visible)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:1053 (ChoosesTheGivenChild.choose_child)`, `test/cramph_test/test_statechart/test_failure_handling.py:516 (test_a_node_that_cannot_fail_is_rejected)`, `test/cramph_test/test_statechart/test_settling_within_a_tick.py:534 (TestLifeCycleCallbacks.test_a_child_reset_by_its_parent_starts_again_only_on_the_next_tick)`, `test/cramph_test/test_statechart/test_statechart.py:482 (_BuildCountingCompositeNode.expand)`, `test/cramph_test/test_statechart/test_statechart.py:483 (_BuildCountingCompositeNode.expand)` (+145 more)

#### `GraphEdge.mark_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L334-L344`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L334-L344) (11 LOC)

```python
def mark_at(self, *, node: GraphNode) -> EdgeMark
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `GraphNode` — One end of the edge.

**Returns:** `EdgeMark` — What the edge shows at that end.

**Implementation Details:**
- Key calls: `NotAnEndOfTheEdge`
- Raises: `NotAnEndOfTheEdge` (If the node is neither end.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 7)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:70 (AncestralGraph.possible_children)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:103 (AncestralGraph.points_back_to_none_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:315 (AncestralGraph.is_visible)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:289 (agrees_with)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:288 (agrees_with)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:127 (simple_possibly_directed_paths)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:116 (test_a_possibly_causal_edge_that_may_hide_a_confounder_leaves_it_unidentified)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:295 (test_an_edge_reads_its_mark_and_its_other_end_from_either_end)` (+2 more)

#### `GraphEdge.other_end`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L346-L356`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L346-L356) (11 LOC)

```python
def other_end(self, *, node: GraphNode) -> GraphNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `GraphNode` — One end of the edge.

**Returns:** `GraphNode` — The node at the other end.

**Implementation Details:**
- Key calls: `NotAnEndOfTheEdge`
- Raises: `NotAnEndOfTheEdge` (If the node is neither end.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:215 (AncestralGraph.definite_edge_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:297 (test_an_edge_reads_its_mark_and_its_other_end_from_either_end)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:296 (test_an_edge_reads_its_mark_and_its_other_end_from_either_end)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:311 (test_an_edge_asked_about_a_node_at_neither_end_raises)`

#### `GraphEdge.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L358-L365`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L358-L365) (8 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Returns a human-readable string representation of the instance.

**Returns:** `str` — The edge drawn between its nodes' names, such as `V o-> X`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ColliderPatternInCausalGraph`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L372-L390`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L372-L390) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 3 prod, 2 test

Two nodes that both cause a third: `first_parent → child ← second_parent`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `first_parent` | `GraphNode` | *(required)* | The parent whose name sorts first. |
| `child` | `GraphNode` | *(required)* | The node both parents cause. |
| `second_parent` | `GraphNode` | *(required)* | The other parent. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MemberGraph`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L394-L416`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L394-L416) | **Bases:** `DirectedAcyclicGraph[GraphNode]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 8 prod, 3 test

One of the directed acyclic graphs a causal graph stands for, over its nodes.

#### `MemberGraph.copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L399-L404`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L399-L404) (6 LOC)

```python
def copy(self) -> MemberGraph
```

**Explanation:** Implementation defined in source.

**Returns:** `MemberGraph` — A graph with the same nodes and edges, changed independently of this one.

**Implementation Details:**
- Key calls: `MemberGraph`, `self.graph.copy`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:413 (MemberGraph.without_edges)`

#### `MemberGraph.without_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L406-L416`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L406-L416) (11 LOC)

```python
def without_edges(self, edges: Iterable[tuple[GraphNode, GraphNode]]) -> MemberGraph
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `edges`: `Iterable[tuple[GraphNode, GraphNode]]` — Edges of the graph, each as its parent and its child.

**Returns:** `MemberGraph` — A copy of the graph without them.

**Implementation Details:**
- Key calls: `result.graph.remove_edge`, `self.index_of`, `self.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:158 (AdjustmentCheck.proper_backdoor_graph)`
- Test references: `test/krrood_probabilistic_models_test/test_directed_acyclic_graph.py:94 (test_removing_edges_leaves_the_original_graph_unchanged)`

### Class `NodeReference`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L420-L443`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L420-L443) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 7 prod, 0 test

A graph node as a query's variable refers to it: a part attribute's template node
together with the position of the part the variable is a copy for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `GraphNode` | *(required)* | The node. |
| `part_index` | `int \| None` | `None` | The position of the part, for a part attribute's node; `None` otherwise. |

#### `NodeReference.variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L437-L443`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L437-L443) (7 LOC)

```python
@property
def variable(self) -> Variable
```

**Explanation:** Computes and returns the `variable` value via `self.node.variable_of_part`.

**Returns:** `Variable` — The variable the reference stands for.

**Implementation Details:**
- Key calls: `self.node.variable_of_part`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (21 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 21, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:390 (ProbabilisticBackend.possible_causes)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:422 (ProbabilisticBackend._selector_for)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:423 (ProbabilisticBackend._selector_for)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:449 (ProbabilisticBackend.adjustment_candidates)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:450 (ProbabilisticBackend.adjustment_candidates)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:504 (ProbabilisticBackend.adjustment_candidates)` (+15 more)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:418 (test_reference_of_a_copy_names_the_node_and_the_part)`

### Class `CausalGraphJSONKey`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L449-L462`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L449-L462) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The keys of an edge-marked graph's JSON dict.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EdgeMarkedGraph`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L466-L612`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L466-L612) | **Bases:** `Graph[GraphNode]`, `SubclassJSONSerializer`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 19 prod, 2 test

A graph over the variables of a model whose edges show at each end what the data
settles about that end; a subclass says what the marks mean.

#### `EdgeMarkedGraph.from_edges`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L473-L484`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L473-L484) (12 LOC)

```python
@classmethod
def from_edges(cls, *, nodes: Iterable[GraphNode], edges: Iterable[GraphEdge]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `nodes`: `Iterable[GraphNode]` — The nodes, one per variable.
- `edges`: `Iterable[GraphEdge]` — The edges between them, at most one between two nodes.

**Returns:** `Self` — The graph.

**Implementation Details:**
- Key calls: `graph.add_nodes_and_edges`, `cls`
- Raises: `UnknownGraphNode` (If an edge joins a node that is not among the nodes.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 2, tests: 13)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:195 (AncestralGraph.representative_maximal_ancestral_graph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:257 (AncestralGraph.directed_and_partially_directed_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:275 (AncestralGraph.weaken_contradicted_arrows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:403 (AncestralGraph.without_causal_first_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:476 (FastCausalInferenceStructureLearner.learn_edges)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:86 (TrueGraph.causal_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:119 (TrueGraph.maximal_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:136 (TrueGraph.partial_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:246 (declared_confounder_of_covariates)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:264 (bare_confounded)` (+8 more)

#### `EdgeMarkedGraph.add_nodes_and_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L486-L496`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L486-L496) (11 LOC)

```python
def add_nodes_and_edges(self, *, nodes: Iterable[GraphNode], edges: Iterable[GraphEdge]) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `nodes`: `Iterable[GraphNode]` — Nodes to add.
- `edges`: `Iterable[GraphEdge]` — Edges to add between the graph's nodes and those.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_edge`, `self.add_nodes_from`
- Raises: `UnknownGraphNode` (If an edge joins a node the graph then lacks.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:483 (EdgeMarkedGraph.from_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:571 (EdgeMarkedGraph._from_json)`

#### `EdgeMarkedGraph.is_closed_under_union`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L499-L504`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L499-L504) (6 LOC)

```python
@classproperty
def is_closed_under_union(cls) -> bool
```

**Explanation:** Class-level property returning `True`.

**Returns:** `bool` — Whether the edges of graphs of this kind, learned from tables over overlapping variables, together form a graph of this kind again.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overridden by: `krrood.probabilistic_models.causal_structure.ancestral_graph.AncestralGraph.is_closed_under_union`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:585 (LearnedCausalStructure.selector_covering)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:599 (LearnedCausalStructure.selector_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:711 (RelationalCausalStructureLearner.learn)`

#### `EdgeMarkedGraph.add_edge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L506-L514`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L506-L514) (9 LOC)

```python
def add_edge(self, edge: GraphEdge) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `edge`: `GraphEdge` — An edge between two of the graph's nodes.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.graph.add_edge`, `self.index_of`, `UnknownGraphNode`
- Raises: `UnknownGraphNode` (If the graph lacks one of them.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 16, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:496 (EdgeMarkedGraph.add_nodes_and_edges)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:224 (causal_learn_graph_of)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:121 (test_an_edge_to_a_node_the_graph_lacks_raises)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:34 (chain_graph)`, `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:34 (chain_graph)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:26 (body_graph)` (+2 more)

#### `EdgeMarkedGraph.edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L516-L520`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L516-L520) (5 LOC)

```python
def edges(self) -> list[GraphEdge]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[GraphEdge]` — The edges, in the order they were added.

**Implementation Details:**
- Key calls: `self.graph.edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (20 sites) (cross-pkg: 0, intra-pkg: 20, dynamic: 9, tests: 40)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:149 (AncestralGraph.directed_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:159 (AncestralGraph.has_selection_bias_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:172 (AncestralGraph.is_ancestral)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:187 (AncestralGraph.representative_maximal_ancestral_graph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:193 (AncestralGraph.representative_maximal_ancestral_graph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:261 (AncestralGraph.directed_and_partially_directed_part)` (+14 more)
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:112 (test_structure)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:281 (agrees_with)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:283 (agrees_with)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:217 (causal_learn_graph_of)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:236 (test_visibility_agrees_with_causal_learn_on_every_directed_edge)` (+35 more)

#### `EdgeMarkedGraph.node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L522-L531`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L522-L531) (10 LOC)

```python
def node(self, name: str) -> GraphNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — The name of a node's variable.

**Returns:** `GraphNode` — The node.

**Implementation Details:**
- Key calls: `UnknownGraphNode`, `self.nodes`
- Raises: `UnknownGraphNode` (If the graph has no such node.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 76)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py:135 (generate_object_graph)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:76 (test_possible_ancestors_follow_every_mark_but_an_arrow_at_the_earlier_node)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:75 (test_possible_ancestors_follow_every_mark_but_an_arrow_at_the_earlier_node)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:74 (test_possible_ancestors_follow_every_mark_but_an_arrow_at_the_earlier_node)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:88 (test_an_edge_into_the_cause_is_no_step_of_a_possibly_directed_path)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:87 (test_an_edge_into_the_cause_is_no_step_of_a_possibly_directed_path)` (+71 more)

#### `EdgeMarkedGraph.reference_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L533-L545`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L533-L545) (13 LOC)

```python
def reference_of(self, variable_name: str) -> NodeReference | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_name`: `str` — The name of a query's variable.

**Returns:** `NodeReference | None` — The node the variable stands for, with the part's position for one part's copy of a part attribute; `None` if the graph has no node for it.

**Implementation Details:**
- Key calls: `self.nodes`, `NodeReference`, `node.part_index_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:667 (ProbabilisticBackend._eligible_references)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:688 (ProbabilisticBackend._reference_in)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:415 (test_reference_of_a_copy_names_the_node_and_the_part)`

#### `EdgeMarkedGraph.node_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L548-L552`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L548-L552) (5 LOC)

```python
@property
def node_names(self) -> list[str]
```

**Explanation:** Read-only property returning `[node.name for node in self.nodes()]`.

**Returns:** `list[str]` — The names of the nodes, in the graph's order.

**Implementation Details:**
- Key calls: `self.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:513 (EdgeMarkedGraph.add_edge)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:531 (EdgeMarkedGraph.node)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:94 (test_a_long_undirected_chain_has_one_member_graph_per_source)`

#### `EdgeMarkedGraph.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L554-L562`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L554-L562) (9 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Extends `DataclassJSONSerializer.to_json` with the nodes and the edges.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Key calls: `DataclassJSONSerializer.to_json`, `to_json`, `self.nodes`, `self.edges`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `EdgeMarkedGraph._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L565-L575`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L565-L575) (11 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs`: `Any` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The graph `DataclassJSONSerializer.from_json` reads, over the nodes and the edges in *data*.

**Implementation Details:**
- Key calls: `graph.add_nodes_and_edges`, `from_json`, `DataclassJSONSerializer.from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `EdgeMarkedGraph.edge_between`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L577-L586`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L577-L586) (10 LOC)

```python
def edge_between(self, first: GraphNode, second: GraphNode) -> GraphEdge | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `first`: `GraphNode` — A node.
- `second`: `GraphNode` — Another node.

**Returns:** `GraphEdge | None` — The edge between them, or `None` if they are not adjacent.

**Implementation Details:**
- Key calls: `self.edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:102 (AncestralGraph.points_back_to_none_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:336 (AncestralGraph.is_parent_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:594 (EdgeMarkedGraph.adjacent)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:284 (agrees_with)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:126 (simple_possibly_directed_paths)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_fast_causal_inference.py:190 (test_a_required_edge_is_learned_directed)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:130 (test_the_edge_between_two_nodes_is_found_from_either_end)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:129 (test_the_edge_between_two_nodes_is_found_from_either_end)`

#### `EdgeMarkedGraph.adjacent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L588-L594`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L588-L594) (7 LOC)

```python
def adjacent(self, *, first: GraphNode, second: GraphNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `first`: `GraphNode` — A node.
- `second`: `GraphNode` — Another node.

**Returns:** `bool` — Whether an edge joins them.

**Implementation Details:**
- Key calls: `self.edge_between`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:317 (AncestralGraph.is_visible)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:665 (CausalGraph.colliders_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:122 (simple_possibly_directed_paths)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:141 (test_nodes_without_an_edge_are_not_adjacent)`

#### `EdgeMarkedGraph.edges_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L596-L604`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L596-L604) (9 LOC)

```python
def edges_at(self, *, node: GraphNode) -> list[GraphEdge]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `GraphNode` — A node of the graph.

**Returns:** `list[GraphEdge]` — The edges with the node at one end.

**Implementation Details:**
- Key calls: `self.graph.in_edges`, `self.graph.out_edges`, `self.index_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:69 (AncestralGraph.possible_children)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/ancestral_graph.py:313 (AncestralGraph.is_visible)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_fast_causal_inference.py:210 (test_a_deterministic_copy_is_restored_as_a_directed_leaf)`

#### `EdgeMarkedGraph.possible_ancestors`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L607-L612`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L607-L612) (6 LOC)

```python
@abstractmethod
def possible_ancestors(self, *, node: GraphNode) -> set[GraphNode]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `node`: `GraphNode` — A node of the graph.

**Returns:** `set[GraphNode]` — The nodes, other than itself, that may cause it as far as the graph settles.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 7)
- Overridden by: `krrood.probabilistic_models.causal_structure.ancestral_graph.AncestralGraph.possible_ancestors`, `krrood.probabilistic_models.causal_structure.graph.CausalGraph.possible_ancestors`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:408 (ProbabilisticBackend.possible_causes)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:76 (test_possible_ancestors_follow_every_mark_but_an_arrow_at_the_earlier_node)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:74 (test_possible_ancestors_follow_every_mark_but_an_arrow_at_the_earlier_node)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:87 (test_an_edge_into_the_cause_is_no_step_of_a_possibly_directed_path)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:188 (test_a_cause_of_the_effect_only_through_a_hidden_confounder_is_no_possible_cause)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:370 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)` (+2 more)

### Class `CausalGraph`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L619-L746`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L619-L746) | **Bases:** `EdgeMarkedGraph` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 9 prod, 37 test

A causal graph: a directed acyclic graph, or the equivalence class of those the data
cannot tell apart, whose undirected edges any of them may orient either way.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `maximum_member_graphs` | `int` | `1000` | How many directed acyclic graphs the graph may stand for and still have them listed. |

#### `CausalGraph.possible_ancestors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L631-L639`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L631-L639) (9 LOC)

```python
def possible_ancestors(self, *, node: GraphNode) -> set[GraphNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `GraphNode` — A node of the graph.

**Returns:** `set[GraphNode]` — The nodes with a directed path to it in at least one member graph.

**Implementation Details:**
- Key calls: `self.member_graphs`, `member.ancestors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 7)
- Overrides: `krrood.probabilistic_models.causal_structure.graph.EdgeMarkedGraph.possible_ancestors`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:408 (ProbabilisticBackend.possible_causes)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:76 (test_possible_ancestors_follow_every_mark_but_an_arrow_at_the_earlier_node)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:74 (test_possible_ancestors_follow_every_mark_but_an_arrow_at_the_earlier_node)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_ancestral_graph.py:87 (test_an_edge_into_the_cause_is_no_step_of_a_possibly_directed_path)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:188 (test_a_cause_of_the_effect_only_through_a_hidden_confounder_is_no_possible_cause)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:370 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)` (+2 more)

#### `CausalGraph.unshielded_colliders`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L641-L651`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L641-L651) (11 LOC)

```python
def unshielded_colliders(self) -> set[ColliderPatternInCausalGraph]
```

**Explanation:** Implementation defined in source.

**Returns:** `set[ColliderPatternInCausalGraph]` — Every collider among the directed edges whose two parents are not adjacent.

**Implementation Details:**
- Key calls: `self.colliders_of`, `directed.add_edges_from`, `self.edges`, `directed.add_nodes_from`, `self.nodes`, `MemberGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:712 (CausalGraph._member_graphs)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:81 (test_unshielded_colliders_name_both_parents_in_name_order)`

#### `CausalGraph.colliders_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L653-L666`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L653-L666) (14 LOC)

```python
def colliders_of(self, directed: MemberGraph) -> set[ColliderPatternInCausalGraph]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `directed`: `MemberGraph` — Directed edges over the graph's nodes.

**Returns:** `set[ColliderPatternInCausalGraph]` — Every collider among the directed edges whose two parents are not `adjacent` in this graph.

**Implementation Details:**
- Key calls: `ColliderPatternInCausalGraph`, `directed.nodes`, `itertools.combinations`, `sorted`, `directed.predecessors`, `self.adjacent`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:651 (CausalGraph.unshielded_colliders)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:727 (CausalGraph._member_graphs)`

#### `CausalGraph.member_graphs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L668-L682`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L668-L682) (15 LOC)

```python
def member_graphs(self) -> list[MemberGraph]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[MemberGraph]` — Every directed acyclic graph the graph stands for: each orientation of the undirected edges that is acyclic and has exactly the graph's unshielded colliders.

**Implementation Details:**
- Key calls: `InconsistentGraph`, `len`, `self.edges`
- Raises: `CyclicGraph` (If the graph has no undirected edges and a directed cycle.); `EquivalenceClassTooLarge` (If the graph stands for more than `maximum_member_graphs` directed acyclic graphs.); `InconsistentGraph` (If no orientation qualifies.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:637 (CausalGraph.possible_ancestors)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:100 (TrueGraph.maximal_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:326 (test_every_identified_set_is_valid_in_the_true_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:70 (test_member_graphs_keep_v_structures)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:91 (test_a_long_undirected_chain_has_one_member_graph_per_source)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:102 (test_more_member_graphs_than_listed_raises)` (+2 more)

#### `CausalGraph.has_member_graphs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L685-L694`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L685-L694) (10 LOC)

```python
@property
def has_member_graphs(self) -> bool
```

**Explanation:** Read-only property returning `bool(self._member_graphs)`.

**Returns:** `bool` — Whether some orientation of the undirected edges qualifies as a member graph, as `member_graphs` describes them. A graph learned from a finite sample may have none.

**Implementation Details:**
- Key calls: `bool`
- Raises: `CyclicGraph` (If the graph has no undirected edges and a directed cycle.); `EquivalenceClassTooLarge` (If the graph stands for more than `maximum_member_graphs` directed acyclic graphs.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:678 (CausalGraph.member_graphs)`

#### `CausalGraph._member_graphs`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L697-L729`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L697-L729) (33 LOC)

```python
@cached_property
def _member_graphs(self) -> list[MemberGraph]
```

**Explanation:** Cached property that enumerates all Markov-equivalent directed acyclic `MemberGraph` instances represented by a partially directed `CausalGraph` (CPDAG/PDAG). Starting from the already-directed subgraph, it validates acyclicity (raising `CyclicGraph` if cyclic) and performs depth-first backtracking over `undirected_edges_in_connected_order()`, orienting each edge both ways while enforcing acyclicity, preserving the exact set of `unshielded_colliders()`, and raising `EquivalenceClassTooLarge` if the count hits `self.maximum_member_graphs`.

**Returns:** `list[MemberGraph]` — The member graphs, as `member_graphs` describes them, listed once; none if no orientation qualifies.

**Implementation Details:**
- Key calls: `partial_orientations.pop`, `len`, `partial.edges`, `directed.edges`, `EquivalenceClassTooLarge`, `members.append`, `partial.copy`, `extended.add_edge`, `self.colliders_of`, `partial_orientations.append` (+9 more)
- Raises: `CyclicGraph`; `EquivalenceClassTooLarge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:682 (CausalGraph.member_graphs)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:694 (CausalGraph.has_member_graphs)`

#### `CausalGraph.undirected_edges_in_connected_order`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L731-L746`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py#L731-L746) (16 LOC)

```python
def undirected_edges_in_connected_order(self) -> list[GraphEdge]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[GraphEdge]` — The undirected edges, each sharing a node with an earlier one where any of the rest does.

**Implementation Details:**
- Key calls: `next`, `remaining.remove`, `ordered.append`, `set`, `self.edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:702 (CausalGraph._member_graphs)`
