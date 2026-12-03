[Master Index](../../../../README.md) / [Package Guide (`cramph`)](../../../README.md)

# Module `cramph.plotters.interactive_graph`

- **Source:** [`cramph/src/cramph/plotters/interactive_graph.py`](../../../../../../cramph/src/cramph/plotters/interactive_graph.py) (121 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Wraps `krrood.rustworkx_utils` interactive graph visualizers (`StatechartGraphVisualizer`) to render a live parent-child `rustworkx.PyDiGraph` of a `Statechart`. Supports `PLOTLY`, `CYTOSCAPE`, `VIS_NETWORK`, and `THREE` backends, labeling nodes by `unique_name`, coloring them dynamically by `life_cycle_state.color`, and populating on-click detail panels with current life-cycle, observation, and run tick metadata.

> **Module docstring:** An interactive visualization of a statechart as a graph.

## Contents

- **Classes:** [`StatechartGraphVisualizer`](#class-statechartgraphvisualizer) (4 methods)

## Classes

### Class `StatechartGraphVisualizer`

**Source:** [`cramph/src/cramph/plotters/interactive_graph.py:L41-L121`](../../../../../../cramph/src/cramph/plotters/interactive_graph.py#L41-L121) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

An interactive drawing of the nodes of a statechart and their children.

Nodes are labelled by their unique name, coloured by their life cycle state and
reveal their state and run ticks when clicked, all updated while the statechart
ticks.

> **Note:** The drawn nodes are those the statechart holds when the visualizer is
    created; create another one to see nodes added afterwards.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart` | *(required)* | The statechart to draw. |

#### `StatechartGraphVisualizer.visualizer_classes`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/interactive_graph.py:L59-L70`](../../../../../../cramph/src/cramph/plotters/interactive_graph.py#L59-L70) (12 LOC)

```python
@classproperty
def visualizer_classes(cls) -> dict[GraphVisualizerBackend, type[GraphVisualizerBase]]
```

**Explanation:** Class-level property returning `{GraphVisualizerBackend.PLOTLY: InteractiveGraphVisualizer, GraphVisualizerBackend.CYTOSCAPE: CytoscapeGraphVisualizer, GraphVisualizerBackend.VIS_NETWORK: VisNetworkGraphVisualize`.

**Returns:** `dict[GraphVisualizerBackend, type[GraphVisualizerBase]]` — The visualizer to use for each rendering backend.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/interactive_graph.py:80 (StatechartGraphVisualizer.create_visualizer)`

#### `StatechartGraphVisualizer.create_visualizer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/interactive_graph.py:L72-L87`](../../../../../../cramph/src/cramph/plotters/interactive_graph.py#L72-L87) (16 LOC)

```python
def create_visualizer(self, *, backend: GraphVisualizerBackend, layout: GraphLayout) -> GraphVisualizerBase
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `backend`: `GraphVisualizerBackend` — The rendering technology to use.
- `layout`: `GraphLayout` — The algorithm used to place the nodes.

**Returns:** `GraphVisualizerBase` — A visualizer of the statechart, before it is started.

**Implementation Details:**
- Key calls: `self.visualizer_classes[backend]`, `self._parent_child_graph`, `node.life_cycle_state.color.to_hex`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `cramph/src/cramph/statechart.py:1081 (Statechart.visualize)`
- Test references: `test/cramph_test/test_statechart/test_statechart_introspection.py:87 (test_the_drawing_connects_each_node_to_the_nodes_it_runs)`, `test/cramph_test/test_statechart/test_statechart_introspection.py:105 (test_a_node_is_drawn_labelled_by_its_unique_name)`, `test/cramph_test/test_statechart/test_statechart_introspection.py:123 (test_a_node_is_drawn_in_the_color_of_its_current_state)`

#### `StatechartGraphVisualizer._parent_child_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/interactive_graph.py:L89-L106`](../../../../../../cramph/src/cramph/plotters/interactive_graph.py#L89-L106) (18 LOC)

```python
def _parent_child_graph(self) -> rx.PyDiGraph[StatechartNode]
```

**Explanation:** Unlike `cramph.statechart.Statechart.rx_graph`, whose edges are
transition condition dependencies, this graph's edges lead from each node to its
children.

**Returns:** `rx.PyDiGraph[StatechartNode]` — A graph of every node, each at its own `StatechartNode.index`.

**Implementation Details:**
- Key calls: `graph.add_edges_from_no_data`, `graph.add_nodes_from`, `rx.PyDiGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/interactive_graph.py:81 (StatechartGraphVisualizer.create_visualizer)`

#### `StatechartGraphVisualizer._node_details`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/interactive_graph.py:L109-L121`](../../../../../../cramph/src/cramph/plotters/interactive_graph.py#L109-L121) (13 LOC)

```python
@called_positionally
def _node_details(self, node: StatechartNode) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to describe.

**Returns:** `list[str]` — The state of the node and the ticks of its current run as detail lines.

**Implementation Details:**
- Key calls: `self.statechart.state_history.get_current_run_ticks_of_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/interactive_graph.py:83 (StatechartGraphVisualizer.create_visualizer)`
