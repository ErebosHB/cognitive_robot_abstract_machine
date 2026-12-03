[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.bayesian_network.bayesian_network`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py) (344 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 5 classes, 0 top-level functions, 26 total functions/methods (20 active, 3 test-only, 3 unreferenced)

## Overview

Implements rooted, tree-shaped `BayesianNetwork` models built on `DirectedAcyclicGraph[Node]` with `Root`, `ConditionalProbabilityTable`, and `ConditionalProbabilisticCircuit` nodes. Because direct inference on Bayesian networks is intractable, `BayesianNetwork.as_probabilistic_circuit` compiles nodes in topological order into a tractable rustworkx `ProbabilisticCircuit` composed of `SumUnit`, `ProductUnit`, Dirac-delta leaves, and mounted conditional subcircuits, followed by unreachable-node pruning and simplification.

> **Module docstring:** Bayesian networks whose nodes are conditional probability tables or conditional
circuits.

## Contents

- **Classes:** [`Node`](#class-node) (5 methods), [`BayesianNetwork`](#class-bayesiannetwork) (9 methods), [`Root`](#class-root) (3 methods), [`ConditionalProbabilityTable`](#class-conditionalprobabilitytable) (5 methods), [`ConditionalProbabilisticCircuit`](#class-conditionalprobabilisticcircuit) (4 methods)

## Classes

### Class `Node`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L28-L83`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L28-L83) | **Decorators:** `@dataclass` | **Class references:** 10 prod, 0 test

A node in the bayesian network These distributions do not inherit from probabilistic
models, since inference in Bayesian Networks is intractable.

For inference, convert the bayesian network to a probabilistic circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bayesian_network` | `BayesianNetwork \| None` | `field(kw_only=True, repr=False, default=None)` | The bayesian network this node is part of. |
| `index` | `int \| None` | `field(kw_only=True, default=None, repr=False)` | The index of the node in the graph of its circuit. |
| `product_units` | `dict[Any, ProductUnit]` | `field(init=False, default_factory=dict, repr=False)` | A dictionary from states of the variable to product units.  Only needed during conversion to probabilistic circuits. |

#### `Node.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L57-L59`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L57-L59) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook on Bayesian network `Node` that automatically registers the newly constructed node with its owning `BayesianNetwork` whenever `self.bayesian_network` is provided. Calling `self.bayesian_network.add_node(self)` assigns `self.index` in the underlying rustworkx graph and records the node-to-index mapping.

**Implementation Details:**
- Key calls: `self.bayesian_network.add_node`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Node.__hash__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L61-L65`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L61-L65) (5 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a stable hash for a Bayesian network `Node` so nodes can be stored in dictionaries and `DirectedAcyclicGraph.indices`. When the node is attached to a `BayesianNetwork` with an assigned graph `index`, it hashes `(self.index, id(self.bayesian_network))`; otherwise it falls back to `id(self)`.

**Implementation Details:**
- Key calls: `hash`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:204 (Root)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:244 (ConditionalProbabilityTable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:319 (ConditionalProbabilisticCircuit)`

#### `Node.parent`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L68-L69`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L68-L69) (2 LOC)

```python
@property
def parent(self) -> Node
```

**Explanation:** Property returning the single parent `Node` of this node within its owning `BayesianNetwork`. Because `BayesianNetwork` models here are restricted to rooted trees, it queries `self.bayesian_network.predecessors(self)` and returns the first predecessor `[0]`.

**Returns:** `Node`

**Implementation Details:**
- Key calls: `self.bayesian_network.predecessors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.bayesian_network.bayesian_network.ConditionalProbabilisticCircuit.parent`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:255 (ConditionalProbabilityTable.__repr__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:264 (ConditionalProbabilityTable.to_tabulate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:266 (ConditionalProbabilityTable.to_tabulate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:296 (ConditionalProbabilityTable.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:323 (ConditionalProbabilisticCircuit.parent)`

#### `Node.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L72-L73`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L72-L73) (2 LOC)

```python
@property
def variables(self) -> tuple[Variable, ...]
```

**Explanation:** Abstract-like base property on `Node` declaring the contract for returning the tuple of `Variable` objects governed by a Bayesian network node. It raises `NotImplementedError` on the base class and is overridden by `Root`, `ConditionalProbabilityTable`, and `ConditionalProbabilisticCircuit`.

**Returns:** `tuple[Variable, ...]`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.bayesian_network.bayesian_network.Root.variables`, `krrood.probabilistic_models.bayesian_network.bayesian_network.ConditionalProbabilityTable.variables`, `krrood.probabilistic_models.bayesian_network.bayesian_network.ConditionalProbabilisticCircuit.variables`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:190 (BayesianNetwork.plot)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:328 (ConditionalProbabilisticCircuit.variables)`

#### `Node.as_probabilistic_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L75-L83`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L75-L83) (9 LOC)

```python
def as_probabilistic_circuit(self, result: ProbabilisticCircuit)
```

**Explanation:** Add this node to the probabilistic circuit.

This also creates all the edges implied by this node.

**Parameters:**
- `result`: `ProbabilisticCircuit` — The probabilistic circuit to add the nodes to.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overridden by: `krrood.probabilistic_models.bayesian_network.bayesian_network.Root.as_probabilistic_circuit`, `krrood.probabilistic_models.bayesian_network.bayesian_network.ConditionalProbabilityTable.as_probabilistic_circuit`, `krrood.probabilistic_models.bayesian_network.bayesian_network.ConditionalProbabilisticCircuit.as_probabilistic_circuit`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:177 (BayesianNetwork.as_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:120 (test_circuit_of_a_network_multiplies_along_the_edges)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:234 (test_as_probabilistic_circuit_keeps_every_probability)`

### Class `BayesianNetwork`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L87-L192`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L87-L192) | **Bases:** `DirectedAcyclicGraph[Node]` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 6 test

Class for Bayesian Networks that are rooted, tree shaped and have univariate inner
nodes.

This class does not inherit from ProbabilisticModel since it cannot perform
inference. Bayesian Networks can be converted to a probabilistic circuit which can
perform inference.

#### `BayesianNetwork.leaves`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L98-L99`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L98-L99) (2 LOC)

```python
@property
def leaves(self) -> list[Node]
```

**Explanation:** Property returning all leaf `Node` instances in the `BayesianNetwork`, defined as nodes whose `self.successors(node)` list is empty. Currently unreferenced in production code, it provides structural inspection of terminal nodes in tree-shaped Bayesian networks.

**Returns:** `list[Node]`

**Implementation Details:**
- Key calls: `self.nodes`, `len`, `self.successors`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BayesianNetwork.is_valid`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L101-L114`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L101-L114) (14 LOC)

```python
def is_valid(self) -> bool
```

**Explanation:** Check if this graph is:

- acyclic
- connected

**Returns:** `bool` — True if the graph is valid, False otherwise.

**Implementation Details:**
- Key calls: `rx.is_connected`, `len`, `self.edges`, `self.nodes`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (22 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 22)
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:55 (test_synthetic_fit_is_valid)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:391 (test_backdoor_adjustment_of_a_shared_cause_subcircuit_is_valid)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:96 (test_deep_copy_is_a_valid_independent_circuit)`, `test/krrood_test/test_eql/test_causal/test_relational_circuit_registry_causal.py:99 (test_registered_causal_circuit_supports_backdoor_adjustment)`, `test/krrood_test/test_feature_extraction/test_feature_extraction.py:127 (test_feature_extraction_with_aggregations)` (+17 more)

#### `BayesianNetwork.add_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L116-L128`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L116-L128) (13 LOC)

```python
def add_node(self, node: Node) -> None
```

**Explanation (Inherited from `krrood.probabilistic_models.graph.Graph.add_node`):** Add a node, unless the graph already has it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `Node` — The node.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.graph.add_node`, `NotImplementedError`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.graph.Graph.add_node`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:59 (Node.__post_init__)`

#### `BayesianNetwork.in_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L130-L138`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L130-L138) (9 LOC)

```python
def in_edges(self, node: Node) -> list[tuple[Node, Node, float | None]]
```

**Explanation:** Returns all incoming edges targeting `node` as a list of `(parent_node, node, edge_data)` triples. It queries `self.graph.in_edges(node.index)` on the underlying rustworkx graph and resolves each `parent_index` back to its `Node` payload via `self.graph.get_node_data(parent_index)`.

**Parameters:**
- `node`: `Node`

**Returns:** `list[tuple[Node, Node, float | None]]`

**Implementation Details:**
- Key calls: `self.graph.get_node_data`, `self.graph.in_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:353 (WrappedClass.roles)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:667 (ClassDiagram.get_common_role_taker_associations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:777 (ClassDiagram.get_in_edges)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:479 (SymbolGraph.get_incoming_relations)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:602 (EdgeMarkedGraph.edges_at)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1265 (ProbabilisticCircuit.in_edges)` (+1 more)

#### `BayesianNetwork.root`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L141-L159`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L141-L159) (19 LOC)

```python
@property
def root(self) -> Root
```

**Explanation:** The root of the circuit is the node with in-degree 0.

This is the output node, that will perform the final computation.

**Returns:** `Root` — The root of the circuit.

**Implementation Details:**
- Key calls: `len`, `isinstance`, `ValueError`, `self.nodes`, `self.in_degree`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 4, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:113 (BayesianNetwork.is_valid)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:179 (BayesianNetwork.as_probabilistic_circuit)`

#### `BayesianNetwork.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L161-L162`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L161-L162) (2 LOC)

```python
def __eq__(self, other: Self)
```

**Explanation:** No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Parameters:**
- `other`: `Self` — Another object.

**Returns:** Whether it is a graph of the same nodes, in the same order, and the same edges.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.graph.Graph.__eq__`

#### `BayesianNetwork.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L164-L165`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L164-L165) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns a concise diagnostic string summarizing the `BayesianNetwork` class name along with its current node count (`len(self.nodes())`) and edge count (`len(self.edges())`).

**Implementation Details:**
- Key calls: `len`, `self.nodes`, `self.edges`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BayesianNetwork.as_probabilistic_circuit`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L167-L182`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L167-L182) (16 LOC)

```python
def as_probabilistic_circuit(self) -> ProbabilisticCircuit
```

**Explanation:** Convert the bayesian network to a probabilistic circuit.

**Returns:** `ProbabilisticCircuit` — The probabilistic circuit.

**Implementation Details:**
- Key calls: `result.simplify`, `result.remove_unreachable_nodes`, `rx.topological_sort`, `node.as_probabilistic_circuit`, `ProbabilisticCircuit`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:120 (test_circuit_of_a_network_multiplies_along_the_edges)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:151 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:180 (test_circuit_of_a_network_with_a_conditional_circuit)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:234 (test_as_probabilistic_circuit_keeps_every_probability)`

#### `BayesianNetwork.plot`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L184-L192`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L184-L192) (9 LOC)

```python
def plot(self)
```

**Explanation:** Renders the `BayesianNetwork` directed graph using `rustworkx.visualization.mpl_draw` and displays it via `matplotlib.pyplot.show()`. Each node is labeled by joining its `node.variables` names with commas; the `rustworkx.visualization` import is deferred inside the method and the helper is currently unreferenced in production.

**Implementation Details:**
- Key calls: `plt.show`, `rustworkx.visualization.mpl_draw`, `', '.join`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `Root`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L196-L230`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L196-L230) | **Bases:** `Node` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distribution` | `SymbolicDistribution` | *(required)* |  |
| `root` | `SumUnit \| None` | `field(init=False, repr=False, default=None)` | The root of the circuit that is generated by the as_probabilistic_circuit method. |

#### `Root.variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L207-L208`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L207-L208) (2 LOC)

```python
@property
def variable(self) -> Symbolic
```

**Explanation:** Property returning the single `Symbolic` random variable represented by the `Root` node's prior `distribution`. Used by child `ConditionalProbabilityTable` and `ConditionalProbabilisticCircuit` nodes to resolve parent variable names and domains.

**Returns:** `Symbolic`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:220 (Root.as_probabilistic_circuit)`

#### `Root.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L211-L212`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L211-L212) (2 LOC)

```python
@property
def variables(self) -> tuple[Variable, ...]
```

**Explanation:** Property returning the tuple of variables governed by the `Root` node by delegating directly to `self.distribution.variables`. Implements the `Node.variables` interface for tree roots.

**Returns:** `tuple[Variable, ...]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.bayesian_network.bayesian_network.Node.variables`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:190 (BayesianNetwork.plot)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:328 (ConditionalProbabilisticCircuit.variables)`

#### `Root.as_probabilistic_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L214-L230`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L214-L230) (17 LOC)

```python
def as_probabilistic_circuit(self, result: ProbabilisticCircuit)
```

**Explanation (Inherited from `krrood.probabilistic_models.bayesian_network.bayesian_network.Node.as_probabilistic_circuit`):** Add this node to the probabilistic circuit.

This also creates all the edges implied by this node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `result`: `ProbabilisticCircuit` — The probabilistic circuit to add the nodes to.

**Implementation Details:**
- Mutates state: `self.root`
- Key calls: `self.distribution.probabilities.items`, `ProductUnit`, `leaf`, `make_dirac`, `self.root.add_subcircuit`, `np.log`, `prod.add_subcircuit`, `SumUnit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.bayesian_network.bayesian_network.Node.as_probabilistic_circuit`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:177 (BayesianNetwork.as_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:120 (test_circuit_of_a_network_multiplies_along_the_edges)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:234 (test_as_probabilistic_circuit_keeps_every_probability)`

### Class `ConditionalProbabilityTable`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L234-L306`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L234-L306) | **Bases:** `Node` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

Conditional probability distribution for Bayesian Network nodes given their parents.

The parent in this case must be exactly one node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conditional_probability_distributions` | `dict[Any, SymbolicDistribution]` | `field(default_factory=dict)` |  |

#### `ConditionalProbabilityTable.variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L247-L248`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L247-L248) (2 LOC)

```python
@property
def variable(self) -> Symbolic
```

**Explanation:** Property returning the `Symbolic` variable governed by this `ConditionalProbabilityTable` by reading `.variable` from the first entry of `self.conditional_probability_distributions.values()`. Assumes the conditional table is non-empty and all parent-conditioned entries share the same child variable.

**Returns:** `Symbolic`

**Implementation Details:**
- Key calls: `list`, `self.conditional_probability_distributions.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 4, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:252 (ConditionalProbabilityTable.variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:255 (ConditionalProbabilityTable.__repr__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:264 (ConditionalProbabilityTable.to_tabulate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:267 (ConditionalProbabilityTable.to_tabulate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:288 (ConditionalProbabilityTable.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:284 (ConditionalProbabilityTable.as_probabilistic_circuit)` (+1 more)

#### `ConditionalProbabilityTable.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L251-L252`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L251-L252) (2 LOC)

```python
@property
def variables(self) -> tuple[Variable, ...]
```

**Explanation:** Property returning a 1-tuple `(self.variable,)` containing the single symbolic variable represented by this conditional probability table. Implements `Node.variables` for inner univariate CPT nodes.

**Returns:** `tuple[Variable, ...]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.bayesian_network.bayesian_network.Node.variables`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:190 (BayesianNetwork.plot)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:328 (ConditionalProbabilisticCircuit.variables)`

#### `ConditionalProbabilityTable.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L254-L255`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L254-L255) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats the conditional probability table in standard conditional notation `P(<variable>|<parent>)` using `self.variable.name` and `self.parent.variable.name`. Also reused as the probability column header inside `to_tabulate`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ConditionalProbabilityTable.to_tabulate`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L257-L281`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L257-L281) (25 LOC)

```python
def to_tabulate(self) -> list[list[str]]
```

**Explanation:** Formats the conditional probability table into a 2D list of strings suitable for rendering with `tabulate`. It builds a header row `[parent_name, variable_name, repr(self)]` and resolves parent and child domain element hashes through `domain.hash_map` for every `(parent_hash, distribution)` and `(own_hash, probability)` pair.

**Contract (Docstring):** Tabulate the truncated probability table.

**Returns:** `list[list[str]]` — A table with the truncated probability table that can be printed using tabulate.

**Implementation Details:**
- Key calls: `self.conditional_probability_distributions.items`, `distribution.probabilities.items`, `table.append`, `str`, `repr`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:119 (test_table_has_a_header_and_a_row_per_assignment)`

#### `ConditionalProbabilityTable.as_probabilistic_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L283-L306`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L283-L306) (24 LOC)

```python
def as_probabilistic_circuit(self, result: ProbabilisticCircuit)
```

**Explanation (Inherited from `krrood.probabilistic_models.bayesian_network.bayesian_network.Node.as_probabilistic_circuit`):** Add this node to the probabilistic circuit.

This also creates all the edges implied by this node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `result`: `ProbabilisticCircuit` — The probabilistic circuit to add the nodes to.

**Implementation Details:**
- Key calls: `self.conditional_probability_distributions.items`, `SumUnit`, `parent.product_units[key].add_subcircuit`, `conditional_distribution.probabilities.items`, `sum_unit.add_subcircuit`, `np.log`, `ProductUnit`, `leaf`, `make_dirac`, `prod.add_subcircuit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.bayesian_network.bayesian_network.Node.as_probabilistic_circuit`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:177 (BayesianNetwork.as_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:120 (test_circuit_of_a_network_multiplies_along_the_edges)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:234 (test_as_probabilistic_circuit_keeps_every_probability)`

### Class `ConditionalProbabilisticCircuit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L310-L344`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L310-L344) | **Bases:** `Node` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

Conditional probability distribution represented as Circuit for Bayesian Network
nodes given their parents.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conditional_probability_distributions` | `dict[int, ProbabilisticCircuit]` | `field(default_factory=dict)` |  |

#### `ConditionalProbabilisticCircuit.parent`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L322-L323`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L322-L323) (2 LOC)

```python
@property
def parent(self) -> ConditionalProbabilityTable
```

**Explanation:** Typed property override returning the parent node as a `ConditionalProbabilityTable` by delegating to `super().parent`. Used during `as_probabilistic_circuit` compilation to mount each conditional circuit onto the corresponding parent state's `ProductUnit`.

**Returns:** `ConditionalProbabilityTable`

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.bayesian_network.bayesian_network.Node.parent`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:332 (ConditionalProbabilisticCircuit.__repr__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:335 (ConditionalProbabilisticCircuit.as_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:114 (test_structure)`

#### `ConditionalProbabilisticCircuit.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L326-L329`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L326-L329) (4 LOC)

```python
@property
def variables(self) -> tuple[Variable, ...]
```

**Explanation:** Property returning the tuple of `Variable` objects covered by this conditional circuit node by taking `tuple(list(self.conditional_probability_distributions.values())[0].variables)`. Assumes at least one parent-conditioned `ProbabilisticCircuit` is populated and all branches share the same scope.

**Returns:** `tuple[Variable, ...]`

**Implementation Details:**
- Key calls: `tuple`, `list`, `self.conditional_probability_distributions.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.bayesian_network.bayesian_network.Node.variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:332 (ConditionalProbabilisticCircuit.__repr__)`

#### `ConditionalProbabilisticCircuit.__repr__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L331-L332`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L331-L332) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats the conditional circuit node as `P(<var1, var2, ...> | <parent_var>)` by joining `self.variables` names and appending `self.parent.variable.name`.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ConditionalProbabilisticCircuit.as_probabilistic_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L334-L344`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py#L334-L344) (11 LOC)

```python
def as_probabilistic_circuit(self, result: ProbabilisticCircuit)
```

**Explanation (Inherited from `krrood.probabilistic_models.bayesian_network.bayesian_network.Node.as_probabilistic_circuit`):** Add this node to the probabilistic circuit.

This also creates all the edges implied by this node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `result`: `ProbabilisticCircuit` — The probabilistic circuit to add the nodes to.

**Implementation Details:**
- Key calls: `self.conditional_probability_distributions.items`, `result.mount`, `parent.product_units[key].add_subcircuit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.bayesian_network.bayesian_network.Node.as_probabilistic_circuit`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:177 (BayesianNetwork.as_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:120 (test_circuit_of_a_network_multiplies_along_the_edges)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:234 (test_as_probabilistic_circuit_keeps_every_probability)`
