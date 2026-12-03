[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.causal_structure.domain_causal_knowledge`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py) (157 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines structured prior causal knowledge (`DomainCausalKnowledge`, `KnownEdge`, `DeterministicCopy`) capturing temporal tiers, required/forbidden directed edges, and deterministic copy relationships before structure learning. Includes strict node-name validation (`check_names`), tier-aware edge orientation (`orient_edge`), and subset projection (`restricted_to`) for per-table relational learning.

> **Module docstring:** What is known about a domain's causal structure before any data is seen: which variables
come before which, which edges must or must not be there, and which variables only copy
another.

## Contents

- **Classes:** [`KnownEdge`](#class-knownedge) (0 methods), [`DeterministicCopy`](#class-deterministiccopy) (0 methods), [`DomainCausalKnowledge`](#class-domaincausalknowledge) (3 methods)

## Classes

### Class `KnownEdge`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:L19-L32`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py#L19-L32) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 3 test

A directed edge known before any data is seen.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent` | `str` | *(required)* | The name of the cause. |
| `child` | `str` | *(required)* | The name of what it causes. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DeterministicCopy`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:L36-L53`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py#L36-L53) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 5 test

A variable that is a deterministic function of another, such as a band read off a
distance.

Testing it for independence breaks the assumptions the tests rely on, so it is left
out of the tests and restored as a child of its source.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `copy` | `str` | *(required)* | The name of the variable that copies. |
| `source` | `str` | *(required)* | The name of the variable it copies. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DomainCausalKnowledge`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:L60-L157`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py#L60-L157) | **Decorators:** `@dataclass` | **Class references:** 13 prod, 25 test

Domain knowledge about a causal structure that no data supplies.

Every entry names a variable by the name the learned graph gives it, which is the
name a query's parameters give it; a name the learner does not know raises instead
of being ignored.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tiers` | `list[list[str]]` | `field(default_factory=list)` | The variables in temporal order, earliest first: a variable is never caused by one in a later tier. |
| `required_edges` | `list[KnownEdge]` | `field(default_factory=list)` | The edges that must be in the graph. |
| `forbidden_edges` | `list[KnownEdge]` | `field(default_factory=list)` | The edges that must not be in the graph. |
| `deterministic_copies` | `list[DeterministicCopy]` | `field(default_factory=list)` | The variables that only copy another. |

#### `DomainCausalKnowledge.check_names`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:L90-L110`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py#L90-L110) (21 LOC)

```python
def check_names(self, known_names: list[str]) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `known_names`: `list[str]` — The names of the variables the graph is learned over.

**Returns:** `None`

**Implementation Details:**
- Key calls: `UnknownGraphNode`, `sorted`, `set`, `itertools.chain.from_iterable`
- Raises: `UnknownGraphNode` (If the knowledge names a variable not among them.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:241 (DiscretizedTableStructureLearner.learn)`

#### `DomainCausalKnowledge.orient_edge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:L112-L128`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py#L112-L128) (17 LOC)

```python
def orient_edge(self, cause: GraphNode, adjacent: GraphNode) -> GraphEdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cause`: `GraphNode` — The node taken to be the cause.
- `adjacent`: `GraphNode` — A node known to be adjacent to it.

**Returns:** `GraphEdge` — The edge from the cause to the adjacent node, reversed if the tiers place the adjacent node before the cause.

**Implementation Details:**
- Key calls: `GraphEdge.directed_edge`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:991 (RelationalCausalStructureLearner.learn_example_to_part_edges)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_learning.py:201 (test_edge_is_reversed_only_where_the_tiers_say_so)`

#### `DomainCausalKnowledge.restricted_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py:L130-L157`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/domain_causal_knowledge.py#L130-L157) (28 LOC)

```python
def restricted_to(self, names: list[str]) -> DomainCausalKnowledge
```

**Explanation:** Projects domain causal knowledge onto a subset of variable `names` (such as a single table or scope during relational causal discovery). It filters `tiers` (dropping empty tiers), `required_edges`, `forbidden_edges`, and `deterministic_copies` so only entries whose endpoints all belong to `names` are retained in the returned `DomainCausalKnowledge`.

**Parameters:**
- `names`: `list[str]` — The names of the variables one table is learned over.

**Returns:** `DomainCausalKnowledge` — The knowledge about those variables alone.

**Implementation Details:**
- Key calls: `DomainCausalKnowledge`, `any`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:256 (DiscretizedTableStructureLearner.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:722 (RelationalCausalStructureLearner.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:776 (RelationalCausalStructureLearner.learn_per_scope)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:793 (RelationalCausalStructureLearner.learn_per_scope)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:958 (RelationalCausalStructureLearner.learn_part_edges)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:124 (test_restricted_and_normalized)`
