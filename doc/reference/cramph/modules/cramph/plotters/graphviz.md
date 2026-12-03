[Master Index](../../../../README.md) / [Package Guide (`cramph`)](../../../README.md)

# Module `cramph.plotters.graphviz`

- **Source:** [`cramph/src/cramph/plotters/graphviz.py`](../../../../../../cramph/src/cramph/plotters/graphviz.py) (644 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 2 classes, 1 top-level functions, 25 total functions/methods (25 active, 0 test-only, 0 unreferenced)

## Overview

Generates Graphviz (`pydot`) structural and live-state diagrams of a `Statechart` (`StatechartGraphviz`, `ConditionDependency`, `format_condition_text`). Renders each visible node as an HTML-table box displaying its `unique_name`, color-coded observation and life-cycle badges, optional collapsed-descendant counts, and syntax-colored/active-vs-disabled transition condition rows; nests `CompositeNode` children inside `pydot.Cluster` subgraphs and deduplicates sibling transition dependencies into cluster-clipped arrows (`ltail`/`lhead`).

> **Module docstring:** Drawings of the structure of a statechart: its nodes, how they nest and which nodes
their transition conditions read.

## Contents

- **Top-Level Functions:** [`format_condition_text`](#format_condition_text)
- **Classes:** [`ConditionDependency`](#class-conditiondependency) (1 methods), [`StatechartGraphviz`](#class-statechartgraphviz) (23 methods)

## Top-Level Functions

### `format_condition_text`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L70-L90`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L70-L90) (21 LOC)

```python
def format_condition_text(text: str, color_constants: bool=False) -> str
```

**Explanation:** Rewrites the part of a condition that is not a term for display in an HTML label.

Logical operators start a new line and constants are spelled out.

**Parameters:**
- `text`: `str` — The text to rewrite.
- `color_constants`: `bool` = `False` — Whether boolean constants should be colored with their observation color.

**Returns:** `str` — The text with graphviz line breaks and readable constants.

**Implementation Details:**
- Key calls: `ObservationDrawingStyle.TRUE.color.to_hex`, `ObservationDrawingStyle.FALSE.color.to_hex`, `re.sub`, `text.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:310 (StatechartGraphviz._render_condition)`, `cramph/src/cramph/plotters/graphviz.py:316 (StatechartGraphviz._render_condition)`, `cramph/src/cramph/plotters/graphviz.py:322 (StatechartGraphviz._render_condition)`

## Classes

### Class `ConditionDependency`

**Source:** [`cramph/src/cramph/plotters/graphviz.py:L31-L67`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L31-L67) | **Decorators:** `@dataclass(kw_only=True, unsafe_hash=True)` | **Class references:** 5 prod, 0 test

One node reading another in its transition conditions.

However many conditions read it, the drawing shows the pair once, because an arrow
no longer says which condition it feeds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition_owner` | `StatechartNode` | *(required)* | The node whose conditions read `observed_node`. |
| `observed_node` | `StatechartNode` | *(required)* | The node those conditions read. |
| `conditions` | `list[TransitionCondition]` | `field(default_factory=list, compare=False, hash=False)` | The conditions of `condition_owner` that read `observed_node`. |

#### `ConditionDependency.minimum_rank_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L56-L67`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L56-L67) (12 LOC)

```python
def minimum_rank_distance(self, *, metrics: DrawingMetrics) -> int
```

**Explanation:** A rank distance is a lower bound, so the separate arrows this one replaces
already left graphviz solving for the largest of them.

**Parameters:**
- `metrics`: `DrawingMetrics` — The measurements the drawing is laid out with.

**Returns:** `int` — How many rows below the observed node its owner is drawn at least.

**Implementation Details:**
- Key calls: `max`, `metrics.minimum_rank_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:628 (StatechartGraphviz._add_dependency_edge)`

### Class `StatechartGraphviz`

**Source:** [`cramph/src/cramph/plotters/graphviz.py:L94-L644`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L94-L644) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 7 test

Draws a statechart as a graphviz graph.

Every node becomes a labelled box showing its current observation and life cycle
state, every `cramph.node.CompositeNode`
becomes a cluster around its children, and every dependency between two nodes becomes an arrow colored
by what the node it leaves observes.

> **Note:** The drawing reflects the state the statechart is in when it is drawn.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart` | *(required)* | The statechart to draw, including the state it is currently in. |
| `graph` | `pydot.Graph` | `field(init=False)` | The graph the statechart is drawn into. |
| `compact` | `bool` | `False` | Whether nodes are drawn without their conditions and with tighter spacing. |
| `metrics` | `DrawingMetrics` | `field(default_factory=DrawingMetrics)` | The measurements the drawing is laid out with. |
| `disabled_condition_color` | `Color` | `field(default_factory=lambda: Color.from_hex('#9CA3AF'))` | The color a condition that cannot become true any more is written in. |
| `_cluster_map` | `dict[StatechartNode, pydot.Cluster]` | `field(init=False, default_factory=dict)` | Maps a goal to the cluster its children are drawn in, with `None` mapping to the top level graph. |

#### `StatechartGraphviz.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L141-L162`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L141-L162) (22 LOC)

```python
def __post_init__(self)
```

**Explanation:** Creates the empty graph the statechart is drawn into.

**Implementation Details:**
- Mutates state: `self.graph`
- Key calls: `pydot.Dot`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StatechartGraphviz._format_graph_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L164-L211`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L164-L211) (48 LOC)

```python
def _format_graph_node(self, *, node: StatechartNode) -> str
```

**Explanation:** Constructs the Graphviz HTML `<TABLE>` label for `node`, displaying its bold `unique_name`, a split two-cell badge row showing current `observation_state` and `life_cycle_state` colors/badges, an optional `[+] N nodes hidden` row when `collapse_children` is enabled, and either compact bottom padding (`self.compact=True`) or the full `_build_condition_block` table.

**Parameters:**
- `node`: `StatechartNode` — The node to label.

**Returns:** `str` — The HTML label showing the node's name, its observation and life cycle state and, outside of compact mode, its conditions.

**Implementation Details:**
- Key calls: `self._build_condition_block`, `self._build_hidden_node_count_block`, `life_cycle_state.color.to_hex`, `obs_state.color.to_hex`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:402 (StatechartGraphviz._create_pydot_node)`

#### `StatechartGraphviz._build_hidden_node_count_block`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L213-L226`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L213-L226) (14 LOC)

```python
def _build_hidden_node_count_block(self, *, node: StatechartNode) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node whose descendants are left out of the drawing.

**Returns:** `str` — The label row stating how many of them are hidden.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:201 (StatechartGraphviz._format_graph_node)`

#### `StatechartGraphviz._build_condition_block`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L228-L252`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L228-L252) (25 LOC)

```python
def _build_condition_block(self, *, node: StatechartNode, line_color: str='black') -> str
```

**Explanation:** Iterates over `node.effective_conditions` and concatenates HTML rows via `_build_condition_row`, passing whether each `TransitionKind` can currently trigger from `life_cycle_state` (`can_trigger_from`). Filters `TerminalNode` instances down to `TransitionKind.START` only since terminal nodes never fire other transitions.

**Contract (Docstring):** Builds the label rows listing the transition conditions of a node.

Nodes that terminate the statechart only get their start condition, because the
remaining conditions never fire for them.

**Parameters:**
- `node`: `StatechartNode` — The node whose conditions are listed.
- `line_color`: `str` = `'black'` — The color of the lines separating the rows.

**Returns:** `str` — The condition rows of the label.

**Implementation Details:**
- Key calls: `''.join`, `self._build_condition_row`, `self.condition_prefix`, `condition.kind.can_trigger_from`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:209 (StatechartGraphviz._format_graph_node)`

#### `StatechartGraphviz.condition_prefix`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L255-L260`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L255-L260) (6 LOC)

```python
@staticmethod
def condition_prefix(*, transition_kind: TransitionKind) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `transition_kind`: `TransitionKind` — The transition whose condition a row lists.

**Returns:** `str` — The text a condition row starts with.

**Implementation Details:**
- Key calls: `transition_kind.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:244 (StatechartGraphviz._build_condition_block)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:605 (test_conditions_are_grayed_out_when_not_triggerable)`

#### `StatechartGraphviz._build_condition_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L262-L285`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L262-L285) (24 LOC)

```python
def _build_condition_row(self, *, prefix: str, condition: TransitionCondition, is_active: bool, line_color: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `prefix`: `str` — The label prefix for this condition.
- `condition`: `TransitionCondition` — The condition to render.
- `is_active`: `bool` — Whether this condition can trigger from the current lifecycle state.
- `line_color`: `str` — The color of the line separating rows.

**Returns:** `str` — The HTML table rows for this condition.

**Implementation Details:**
- Key calls: `self.disabled_condition_color.to_hex`, `self._render_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:243 (StatechartGraphviz._build_condition_block)`

#### `StatechartGraphviz._render_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L287-L325`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L287-L325) (39 LOC)

```python
def _render_condition(self, *, condition: TransitionCondition, grayed_out: bool=False) -> str
```

**Explanation:** Formats a `TransitionCondition` into an HTML fragment with live evaluation coloring: when `grayed_out=True`, delegates directly to `format_condition_text(..., color_constants=False)`; otherwise maps each quoted `variable.display_name` to its resolved `ObservationStateValue`, splits the rendered string on a compiled regex of those terms (so node names containing `and`/`or` are not corrupted), colors each term via `_color_term`, and formats intervening operators/constants via `format_condition_text(..., color_constants=True)`.

**Contract (Docstring):** Writes a condition for display, coloring every term in the value that term
takes.

When grayed out, individual term status coloring is omitted so the outer
disabled color applies uniformly.

The value is the term's own, not the observation of the node it names: an
`is_succeeded` term is false until that node succeeded, however decisive that
node's observation already is.

The terms are cut out before the rest is reformatted, so that a node whose name
reads as a logical operator is still recognised as one term.

**Parameters:**
- `condition`: `TransitionCondition` — The condition to write.
- `grayed_out`: `bool` = `False` — Whether to render without term coloring.

**Returns:** `str` — The condition as an HTML label fragment.

**Implementation Details:**
- Key calls: `''.join`, `self._color_term`, `format_condition_text`, `terms.split`, `re.compile`, `'|'.join`, `re.escape`, `variable.resolve`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:277 (StatechartGraphviz._build_condition_row)`

#### `StatechartGraphviz._color_term`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L327-L334`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L327-L334) (8 LOC)

```python
def _color_term(self, *, term: str, value: ObservationStateValue) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `term`: `str` — The term as it is written in the condition, quotes included.
- `value`: `ObservationStateValue` — The value that term takes.

**Returns:** `str` — The term in the color of that value.

**Implementation Details:**
- Key calls: `style.color.to_hex`, `ObservationDrawingStyle.of_observation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:320 (StatechartGraphviz._render_condition)`

#### `StatechartGraphviz._escape_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L336-L341`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L336-L341) (6 LOC)

```python
def _escape_name(self, *, name: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — The node name to escape.

**Returns:** `str` — The name in the quoted form pydot stores it under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:354 (StatechartGraphviz._get_cluster_of_node)`

#### `StatechartGraphviz._get_cluster_of_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L343-L359`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L343-L359) (17 LOC)

```python
def _get_cluster_of_node(self, *, node_name: str, graph: pydot.Graph | pydot.Cluster) -> pydot.Cluster | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_name`: `str` — The name of the node to look for.
- `graph`: `pydot.Graph | pydot.Cluster` — The graph whose direct subgraphs are searched.

**Returns:** `pydot.Cluster | None` — The subgraph holding the node, or `None` if none of them does.

**Implementation Details:**
- Key calls: `graph.get_subgraphs`, `len`, `cluster.get_node`, `self._escape_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:591 (StatechartGraphviz._edge_clusters_kwargs)`, `cramph/src/cramph/plotters/graphviz.py:592 (StatechartGraphviz._edge_clusters_kwargs)`

#### `StatechartGraphviz._add_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L361-L394`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L361-L394) (34 LOC)

```python
def _add_node(self, *, graph: pydot.Graph, node: StatechartNode) -> pydot.Node
```

**Explanation:** Creates a styled `pydot.Node` via `_create_pydot_node` and adds it to `graph`. When `node.plot_specifications.extra_border_styles` is non-empty, wraps the node in one nested `pydot.Cluster` per extra border style (preserving inner-to-outer order) before attaching the outermost cluster subgraph to `graph`.

**Contract (Docstring):** Adds a node to a graph, wrapping it into one nested cluster per extra border
style its plot specification asks for.

**Parameters:**
- `graph`: `pydot.Graph` — The graph the node is added to.
- `node`: `StatechartNode` — The node to draw.

**Returns:** `pydot.Node` — The added node.

**Implementation Details:**
- Key calls: `len`, `graph.add_subgraph`, `enumerate`, `pydot.Cluster`, `c.add_node`, `c.add_subgraph`, `graph.add_node`, `self._create_pydot_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:488 (StatechartGraphviz._add_nodes)`, `cramph/src/cramph/plotters/graphviz.py:481 (StatechartGraphviz._add_nodes)`

#### `StatechartGraphviz._create_pydot_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L396-L415`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L396-L415) (20 LOC)

```python
def _create_pydot_node(self, *, node: StatechartNode) -> pydot.Node
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to draw.

**Returns:** `pydot.Node` — A labelled pydot node shaped and styled by the node's plot specification.

**Implementation Details:**
- Key calls: `pydot.Node`, `str`, `self._format_graph_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:375 (StatechartGraphviz._add_node)`

#### `StatechartGraphviz.to_dot_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L417-L428`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L417-L428) (12 LOC)

```python
def to_dot_graph(self) -> pydot.Graph
```

**Explanation:** Draws every visible node and transition of the statechart.

**Returns:** `pydot.Graph` — The drawn graph.

**Implementation Details:**
- Key calls: `self._add_edges`, `self._add_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:436 (StatechartGraphviz.to_dot_graph_pdf)`, `cramph/src/cramph/plotters/statechart_inspector.py:308 (DotGraphViewer.plot_motion_statechart)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:55 (draw)`

#### `StatechartGraphviz.to_dot_graph_pdf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L430-L438`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L430-L438) (9 LOC)

```python
def to_dot_graph_pdf(self, *, file_name: Path) -> None
```

**Explanation:** Draws the statechart and writes it to a pdf.

**Parameters:**
- `file_name`: `Path` — The path of the pdf to write.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `self.graph.write_pdf`, `self.to_dot_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/statechart.py:1052 (Statechart.draw)`

#### `StatechartGraphviz._is_drawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L440-L453`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L440-L453) (14 LOC)

```python
def _is_drawn(self, *, node: StatechartNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to check.

**Returns:** `bool` — Whether the node appears in the drawing, which it does not if it or one of its ancestors is invisible, or if one of its ancestors collapses its children.

**Implementation Details:**
- Key calls: `all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:471 (StatechartGraphviz._add_nodes)`, `cramph/src/cramph/plotters/graphviz.py:542 (StatechartGraphviz._dependencies_to_draw)`

#### `StatechartGraphviz._add_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L455-L491`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L455-L491) (37 LOC)

```python
def _add_nodes(self, *, parent_cluster: pydot.Graph | pydot.Cluster, nodes: list[StatechartNode])
```

**Explanation:** Recursively populates `parent_cluster` with every visible node in `nodes` (skipping nodes where `_is_drawn` is `False`). For uncollapsed `CompositeNode` instances, opens a `pydot.Cluster` via `_add_cluster`, places the composite node itself inside it, and recurses on `node.children`; otherwise adds the node directly to `parent_cluster`.

**Contract (Docstring):** Draws the given nodes, recursing into the children of every goal that does not
collapse them.

**Parameters:**
- `parent_cluster`: `pydot.Graph | pydot.Cluster` — The graph or cluster the nodes are drawn in.
- `nodes`: `list[StatechartNode]` — The nodes to draw.

**Implementation Details:**
- Recursive implementation.
- Key calls: `enumerate`, `self._is_drawn`, `isinstance`, `self._add_cluster`, `self._add_node`, `self._add_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:424 (StatechartGraphviz.to_dot_graph)`

#### `StatechartGraphviz._add_cluster`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L493-L517`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L493-L517) (25 LOC)

```python
def _add_cluster(self, *, node: StatechartNode, parent_cluster: pydot.Graph | pydot.Cluster)
```

**Explanation:** Creates a `pydot.Cluster` named after `node.unique_name` styled with `NodeDrawingStyle.COMPOSITE.style` and `self.metrics`, attaches it as a subgraph of `parent_cluster`, registers it in `self._cluster_map[node]`, and returns the cluster.

**Contract (Docstring):** Opens the cluster that a goal and its children are drawn in.

**Parameters:**
- `node`: `StatechartNode` — The goal to draw a border around.
- `parent_cluster`: `pydot.Graph | pydot.Cluster` — The graph or cluster the new cluster is nested in.

**Returns:** The new cluster.

**Implementation Details:**
- Key calls: `parent_cluster.add_subgraph`, `pydot.Cluster`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:478 (StatechartGraphviz._add_nodes)`

#### `StatechartGraphviz._add_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L519-L525`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L519-L525) (7 LOC)

```python
def _add_edges(self)
```

**Explanation:** Draws one arrow per dependency, from the node a condition reads to the node that
reads it.

**Implementation Details:**
- Key calls: `self._dependencies_to_draw`, `self._add_dependency_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:427 (StatechartGraphviz.to_dot_graph)`

#### `StatechartGraphviz._dependencies_to_draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L527-L555`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L527-L555) (29 LOC)

```python
def _dependencies_to_draw(self) -> list[ConditionDependency]
```

**Explanation:** Scans all edges in `self.statechart.rx_graph.edge_index_map()`, discards pairs where either endpoint is hidden (`not _is_drawn`) or resides in a different cluster (`not _are_nodes_in_same_cluster`), and merges multiple conditions reading the same `(condition_owner, observed_node)` pair into a single `ConditionDependency` bundling all their `TransitionCondition` objects.

**Returns:** `list[ConditionDependency]` — Every dependency the drawing shows, once per pair of nodes however many of the owner's conditions read it, leaving out those with an endpoint that is not drawn or that sits in another cluster.

**Implementation Details:**
- Key calls: `list`, `dependencies.values`, `self.statechart.rx_graph.edge_index_map().values`, `self.statechart.rx_graph.edge_index_map`, `self.statechart.rx_graph.get_node_data`, `self._is_drawn`, `self._are_nodes_in_same_cluster`, `ConditionDependency`, `dependencies.setdefault`, `dependency.conditions.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:524 (StatechartGraphviz._add_edges)`

#### `StatechartGraphviz._are_nodes_in_same_cluster`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L557-L571`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L557-L571) (15 LOC)

```python
def _are_nodes_in_same_cluster(self, *, condition_owner: StatechartNode, observed_node: StatechartNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition_owner`: `StatechartNode` — The node whose condition reads the other.
- `observed_node`: `StatechartNode` — The node that condition reads.

**Returns:** `bool` — Whether both nodes are drawn in the same cluster.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:546 (StatechartGraphviz._dependencies_to_draw)`

#### `StatechartGraphviz._edge_clusters_kwargs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L573-L597`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L573-L597) (25 LOC)

```python
def _edge_clusters_kwargs(self, *, graph: pydot.Graph | pydot.Cluster, src_name: str, dst_name: str) -> dict[str, object]
```

**Explanation:** Checks whether `src_name` or `dst_name` lives inside a direct child cluster of `graph` via `_get_cluster_of_node` and returns Graphviz `ltail` and/or `lhead` attributes pointing to those cluster names so compound edges clip cleanly at cluster borders instead of piercing into subgraphs.

**Contract (Docstring):** Determines the edge attributes that clip an edge at a cluster border instead of
letting it reach into the cluster.

**Parameters:**
- `graph`: `pydot.Graph | pydot.Cluster` — The graph or cluster the edge is drawn in.
- `src_name`: `str` — The name of the node the edge starts at.
- `dst_name`: `str` — The name of the node the edge ends at.

**Returns:** `dict[str, object]` — The `ltail` and `lhead` attributes for the endpoints that sit in a cluster.

**Implementation Details:**
- Key calls: `src_cluster.get_name`, `dst_cluster.get_name`, `self._get_cluster_of_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:612 (StatechartGraphviz._add_dependency_edge)`

#### `StatechartGraphviz._add_dependency_edge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L599-L632`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L599-L632) (34 LOC)

```python
def _add_dependency_edge(self, *, dependency: ConditionDependency) -> None
```

**Explanation:** Adds a `pydot.Edge` from `dependency.observed_node.unique_name` to `dependency.condition_owner.unique_name` inside the owner's parent cluster, applying cluster clipping from `_edge_clusters_kwargs`, minimum rank separation from `dependency.minimum_rank_distance`, and either active `ObservationDrawingStyle.UNKNOWN` color or `disabled_condition_color` based on `_is_dependency_active`.

**Contract (Docstring):** Draws the arrow of a single dependency.

It carries the observation of the node it leaves and nothing else: which of the
owner's conditions read that node is written in the owner's condition rows.

**Parameters:**
- `dependency`: `ConditionDependency` — The dependency to draw.

**Returns:** `None`

**Implementation Details:**
- Key calls: `graph.add_edge`, `pydot.Edge`, `style.line_width`, `dependency.minimum_rank_distance`, `self._is_dependency_active`, `style.color.to_hex`, `self.disabled_condition_color.to_hex`, `self._edge_clusters_kwargs`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:525 (StatechartGraphviz._add_edges)`

#### `StatechartGraphviz._is_dependency_active`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/graphviz.py:L634-L644`](../../../../../../cramph/src/cramph/plotters/graphviz.py#L634-L644) (11 LOC)

```python
def _is_dependency_active(self, *, dependency: ConditionDependency) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dependency`: `ConditionDependency` — The dependency to check.

**Returns:** `bool` — Whether at least one of the conditions this dependency bundles can currently trigger from its owner's life cycle state.

**Implementation Details:**
- Key calls: `any`, `condition.kind.can_trigger_from`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:618 (StatechartGraphviz._add_dependency_edge)`
