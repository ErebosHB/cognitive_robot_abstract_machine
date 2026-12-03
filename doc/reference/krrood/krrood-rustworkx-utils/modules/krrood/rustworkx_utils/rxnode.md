[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rustworkx-utils`)](../../../README.md)

# Module `krrood.rustworkx_utils.rxnode`

- **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py) (150 lines)
- **Package / Subpackage:** `krrood/krrood-rustworkx-utils`
- **Definitions:** 1 classes, 0 top-level functions, 16 total functions/methods (11 active, 1 test-only, 4 unreferenced)

## Overview

Defines `RWXNode`, a dataclass node wrapper over `rustworkx.PyDAG` that stores itself as the 1:1 node payload (`graph.add_node(self)`) and exposes ergonomic tree/DAG navigation (`parent`, `parents`, `children`, `ancestors`, `descendants`, `leaves`, `root`), mutation helpers (`add_parent`, `remove_parent`, `remove_child`, `remove_node`, `remove`), visual styling metadata (`color`, `wrap_subtree`, `enclosed`, `faded`, `border_color`), and static PDF rendering via `visualize()`. Heavily used by `krrood-eql` query trees and `krrood-probabilistic-models`.

## Contents

- **Classes:** [`RWXNode`](#class-rwxnode) (16 methods)

## Classes

### Class `RWXNode`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L15-L150`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L15-L150) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 7 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* |  |
| `graph` | `rx.PyDAG` | *(required)* |  |
| `weight` | `str` | `field(default='')` |  |
| `data` | `Any \| None` | `field(default=None)` |  |
| `_primary_parent_id` | `int \| None` | `None` |  |
| `color` | `ColorLegend` | `field(default_factory=ColorLegend)` |  |
| `wrap_subtree` | `bool` | `field(default=False)` |  |
| `wrap_facecolor` | `str \| None` | `field(default=None)` |  |
| `wrap_edgecolor` | `str \| None` | `field(default=None)` |  |
| `wrap_alpha` | `float` | `field(default=0.08)` |  |
| `enclosed` | `bool` | `field(default=False)` |  |
| `enclosed_name` | `ClassVar[str]` | `'enclosed'` |  |
| `faded` | `bool` | `field(default=False)` |  |
| `border_color` | `str \| None` | `field(default=None)` |  |

#### `RWXNode.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L33-L35`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L33-L35) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that immediately inserts `self` as a node payload into `self.graph` (`self.graph.add_node(self)`) and stores the assigned integer rustworkx node index in `self.id`, establishing a 1:1 mapping between `RWXNode` instances and graph vertices.

**Implementation Details:**
- Mutates state: `self.id`
- Key calls: `self.graph.add_node`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RWXNode.add_parent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L38-L48`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L38-L48) (11 LOC)

```python
def add_parent(self, *, parent: RWXNode, edge_weight=None)
```

**Explanation:** Adds a directed edge `parent -> self` in `self.graph` without altering `self._primary_parent_id`, tagging the edge with `edge_weight` (defaulting to `self.weight`). Silently ignores self-loops (`parent is self`) and duplicate edges (`graph.has_edge`), while allowing `rustworkx.PyDAG` to raise `DAGWouldCycle` if a cycle would be introduced.

**Parameters:**
- `parent`: `RWXNode`
- `edge_weight` = `None`

**Implementation Details:**
- Key calls: `self.graph.add_edge`, `self.graph.has_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:86 (RWXNode.parent)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_graph_visualizer.py:21 (test_create_and_visualize_graph)`

#### `RWXNode.remove`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L50-L51`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L50-L51) (2 LOC)

```python
def remove(self)
```

**Explanation:** Removes this node (`self.id`) and its incident edges directly from `self.graph`. Currently `UNREFERENCED` outside this module in favor of `remove_node`.

**Implementation Details:**
- Key calls: `self.graph.remove_node`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RWXNode.remove_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L53-L54`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L53-L54) (2 LOC)

```python
def remove_node(self, *, node: RWXNode)
```

**Explanation:** Removes the specified `node` (by `node.id`) from `self.graph`. Used across `krrood` subpackages and tests (`inferred_prod=7, test=10`) to prune nodes from query or probabilistic DAGs.

**Parameters:**
- `node`: `RWXNode`

**Implementation Details:**
- Key calls: `self.graph.remove_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 10)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:333 (SymbolGraph.remove_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1244 (ProbabilisticCircuit.remove_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1581 (ProbabilisticCircuit._condition_leaves_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2205 (ProbabilisticCircuit.replace_discrete_distribution_with_deterministic_sum)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:51 (RWXNode.remove)`, `robokudo/src/robokudo/scripts/query_test_client.py:355 (main)` (+1 more)
- Test references: `test/cramph_test/test_statechart/test_node_ownership.py:266 (test_a_refused_removal_leaves_the_statechart_usable)`, `test/cramph_test/test_statechart/test_node_ownership.py:377 (test_a_framework_follows_the_owner_removing_a_child_and_its_parent)`, `test/cramph_test/test_statechart/test_node_ownership.py:376 (test_a_framework_follows_the_owner_removing_a_child_and_its_parent)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:416 (TestHeartbeatWhileNodeIsBusy.test_a_client_keeps_announcing_itself_while_its_node_is_busy)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:280 (ControllerManagerMimics.stop)` (+5 more)

#### `RWXNode.remove_child`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L56-L57`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L56-L57) (2 LOC)

```python
def remove_child(self, *, child: RWXNode)
```

**Explanation:** Detaches `child` from `self` by delegating to `child.remove_parent(parent=self)`. Currently `UNREFERENCED`.

**Parameters:**
- `child`: `RWXNode`

**Implementation Details:**
- Key calls: `child.remove_parent`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RWXNode.remove_parent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L59-L60`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L59-L60) (2 LOC)

```python
def remove_parent(self, *, parent: RWXNode)
```

**Explanation:** Deletes the directed edge from `parent.id` to `self.id` in `self.graph`.

**Parameters:**
- `parent`: `RWXNode`

**Implementation Details:**
- Key calls: `self.graph.remove_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:57 (RWXNode.remove_child)`

#### `RWXNode.ancestors`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L63-L65`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L63-L65) (3 LOC)

```python
@property
def ancestors(self) -> list[RWXNode]
```

**Explanation:** Property returning all transitive ancestor `RWXNode` instances of `self` by calling `rustworkx.ancestors(self.graph, self.id)` and resolving each node index via `self.graph[n_id]`. Currently `UNREFERENCED`.

**Returns:** `list[RWXNode]`

**Implementation Details:**
- Key calls: `rx.ancestors`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RWXNode.parents`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L68-L70`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L68-L70) (3 LOC)

```python
@property
def parents(self) -> list[RWXNode]
```

**Explanation:** Property returning the immediate parent `RWXNode` instances of `self` via `self.graph.predecessors(self.id)`. Heavily used across `krrood` DAG consumers (`inferred_prod=15, test=12`) to inspect multi-parent DAG relationships.

**Returns:** `list[RWXNode]`

**Implementation Details:**
- Key calls: `self.graph.predecessors`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 15, tests: 12)
- Polymorphic/dynamic production references: `cognitive_robot_abstract_machine/orm_generation.py:95 (run_generator)`, `cognitive_robot_abstract_machine/orm_interfaces.py:36 (<module>)`, `coraplex/scripts/generate_orm.py:37 (<module>)`, `cramph/scripts/generate_orm.py:35 (<module>)`, `giskardpy/scripts/generate_orm.py:43 (<module>)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:204 (CoreBoundary.from_enclosed_python_source_file)` (+9 more)
- Test references: `test/cognitive_robot_abstract_machine_test/dataset/generate_orm.py:150 (main)`, `test/cramployer_test/dataset/paths.py:19 (FixturePath)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:63 (test_chow_liu_tree_joins_the_most_dependent_pairs)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:86 (test_chow_liu_tree_of_a_chain_is_the_chain_rooted_at_the_first_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:601 (split_batch_expectation_maximization)` (+7 more)

#### `RWXNode.parent`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L73-L76`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L73-L76) (4 LOC)

```python
@property
def parent(self) -> RWXNode | None
```

**Explanation:** Property returning the primary parent `RWXNode` referenced by `self._primary_parent_id`, or `None` when the node has no primary parent (e.g., the DAG root).

**Returns:** `RWXNode | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 3)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:109 (RWXNode.root)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:108 (RWXNode.root)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_graph_visualizer.py:16 (test_create_and_visualize_graph)`, `test/krrood_test/test_rustworkx_utils/test_graph_visualizer.py:17 (test_create_and_visualize_graph)`, `test/krrood_test/test_rustworkx_utils/test_graph_visualizer.py:18 (test_create_and_visualize_graph)`

#### `RWXNode.parent[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L79-L87`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L79-L87) (9 LOC)

```python
@parent.setter
def parent(self, value: RWXNode | None)
```

**Explanation:** Assigns or detaches the node's primary parent. Setting `None` removes the edge from `self._primary_parent_id` and clears `_primary_parent_id`; setting an `RWXNode` creates the directed edge via `self.add_parent(parent=value)` and updates `self._primary_parent_id = value.id` without detaching existing non-primary parent edges.

**Parameters:**
- `value`: `RWXNode | None`

**Implementation Details:**
- Mutates state: `self._primary_parent_id`
- Key calls: `self.add_parent`, `self.graph.remove_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 3)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:109 (RWXNode.root)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:108 (RWXNode.root)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_graph_visualizer.py:16 (test_create_and_visualize_graph)`, `test/krrood_test/test_rustworkx_utils/test_graph_visualizer.py:17 (test_create_and_visualize_graph)`, `test/krrood_test/test_rustworkx_utils/test_graph_visualizer.py:18 (test_create_and_visualize_graph)`

#### `RWXNode.children`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L90-L92`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L90-L92) (3 LOC)

```python
@property
def children(self) -> list[RWXNode]
```

**Explanation:** Property returning the immediate child `RWXNode` instances via `self.graph.successors(self.id)`.

**Returns:** `list[RWXNode]`

**Implementation Details:**
- Key calls: `self.graph.successors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:139 (QueryGraph._propagate_faded_subtrees)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:521 (GraphVisualizer._draw_wrap_boxes.collect)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:517 (GraphVisualizer._draw_wrap_boxes.collect)`

#### `RWXNode.descendants`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L95-L97`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L95-L97) (3 LOC)

```python
@property
def descendants(self) -> list[RWXNode]
```

**Explanation:** Property returning all transitive descendant `RWXNode` instances by calling `rustworkx.descendants(self.graph, self.id)` and indexing into `self.graph`. Used by `GraphVisualizer._build_rooted_subgraph` and `RWXNode.leaves`.

**Returns:** `list[RWXNode]`

**Implementation Details:**
- Key calls: `rx.descendants`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:102 (RWXNode.leaves)`

#### `RWXNode.leaves`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L100-L103`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L100-L103) (4 LOC)

```python
@property
def leaves(self) -> list[RWXNode]
```

**Explanation:** Property returning every node in `[self] + self.descendants` whose `out_degree` in `self.graph` is `0`. Currently `UNREFERENCED`.

**Returns:** `list[RWXNode]`

**Implementation Details:**
- Key calls: `self.graph.out_degree`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RWXNode.root`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L106-L110`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L106-L110) (5 LOC)

```python
@property
def root(self) -> RWXNode
```

**Explanation:** Property walking upward along `n.parent` until `n.parent is None` to return the primary-tree root `RWXNode`. Used by `GraphVisualizer._build_rooted_subgraph` and `krrood-eql` query trees.

**Returns:** `RWXNode`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:98 (GraphVisualizer._build_rooted_subgraph)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:507 (GraphVisualizer._draw_wrap_boxes)`

#### `RWXNode.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L112-L113`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L112-L113) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Returns `self.name` as the human-readable string representation of the node.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RWXNode.visualize`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L115-L150`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py#L115-L150) (36 LOC)

```python
def visualize(self, *, figsize=(35, 30), node_size=7000, font_size=25, spacing_x: float=4, spacing_y: float=4, curve_scale: float=0.5, layout: str='tidy', edge_style: str='orthogonal', label_max_chars_per_line: int | None=13, filename: str='pdf_graph.pdf', title: str='Directed Query Graph (Top to Bottom)')
```

**Explanation:** Convenience façade that instantiates a `GraphVisualizer` with `node=self` and the supplied figure, typography, spacing, layout, edge-style, wrapping, filename, and title arguments, then calls `visualizer.render()`. Currently exercised in tests (`TEST_ONLY`) to export DAG diagrams to PDF.

**Contract (Docstring):** Render a rooted, top-to-bottom directed graph.

Delegates to a dedicated visualizer class to keep this method small and
reusable.

**Parameters:**
- `figsize` = `(35, 30)`
- `node_size` = `7000`
- `font_size` = `25`
- `spacing_x`: `float` = `4`
- `spacing_y`: `float` = `4`
- `curve_scale`: `float` = `0.5`
- `layout`: `str` = `'tidy'`
- `edge_style`: `str` = `'orthogonal'`
- `label_max_chars_per_line`: `int | None` = `13`
- `filename`: `str` = `'pdf_graph.pdf'`
- `title`: `str` = `'Directed Query Graph (Top to Bottom)'`

**Implementation Details:**
- Key calls: `visualizer.render`, `GraphVisualizer`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_rustworkx_utils/test_graph_visualizer.py:28 (test_create_and_visualize_graph)`
