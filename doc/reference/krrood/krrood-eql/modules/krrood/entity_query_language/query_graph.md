[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.query_graph`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py) (348 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 1 top-level functions, 8 total functions/methods (7 active, 1 test-only, 0 unreferenced)

## Overview

Builds and renders visual DAG diagrams of EQL expressions and evaluation traces (`QueryGraph`, `QueryNode`, `ColorLegend`) via optional `rustworkx_utils.GraphVisualizer`. Colors nodes by AST category and runs a BFS fade-propagation pass (`_propagate_faded_subtrees`) to visually dim unsatisfied condition branches.

## Contents

- **Top-Level Functions:** [`_is_faded_gate`](#_is_faded_gate)
- **Classes:** [`QueryGraph`](#class-querygraph) (6 methods), [`ColorLegend`](#class-colorlegend) (1 methods), [`QueryNode`](#class-querynode) (0 methods)

## Top-Level Functions

### `_is_faded_gate`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L46-L59`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L46-L59) (14 LOC)

```python
def _is_faded_gate(node, satisfied_condition_ids: OrderedSet[UUID]) -> bool
```

**Explanation:** Return True if *node* is an unsatisfied condition participant.

Such nodes act as "gates" that the BFS in
`QueryGraph._propagate_faded_subtrees` refuses to traverse through.

**Parameters:**
- `node`
- `satisfied_condition_ids`: `OrderedSet[UUID]`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `is_condition_participant`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:132 (QueryGraph._propagate_faded_subtrees)`

## Classes

### Class `QueryGraph`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L63-L278`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L63-L278) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 11 test

Represents a query graph for visualizing and introspecting query structures.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `SymbolicExpression` | *(required)* | An expression representing the query. |
| `satisfied_condition_ids` | `OrderedSet[UUID] \| None` | `None` | Optional frozenset of satisfied condition UUIDs for coloring condition nodes.  When provided, unsatisfied condition nodes are colored grey, while satisfied condition nodes keep their type-based color. |
| `graph` | `rx.PyDAG` | `field(init=False, default_factory=rx.PyDAG)` | The graph representation of the query, used for visualization and introspection. |
| `expression_node_map` | `dict[SymbolicExpression, QueryNode]` | `field(init=False, default_factory=dict)` | A mapping from symbolic expressions to their corresponding nodes in the graph. |

#### `QueryGraph.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L93-L102`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L93-L102) (10 LOC)

```python
def __post_init__(self)
```

**Explanation:** Constructs the visualizable `QueryGraph` representation of an EQL expression immediately upon dataclass initialization. Verifies that optional `rustworkx_utils.GraphVisualizer` is available (raising `ModuleNotFoundError` with install instructions if absent), calls `self.query.build()` if `self.query` is a `Query`, populates graph nodes via `self.construct_graph()`, and fades unsatisfied branches via `self._propagate_faded_subtrees()` whenever `satisfied_condition_ids` is supplied.

**Implementation Details:**
- Key calls: `self._propagate_faded_subtrees`, `self.construct_graph`, `isinstance`, `self.query.build`, `ModuleNotFoundError`
- Raises: `ModuleNotFoundError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QueryGraph._propagate_faded_subtrees`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L104-L146`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L104-L146) (43 LOC)

```python
def _propagate_faded_subtrees(self)
```

**Explanation:** Computes which nodes in the visualization graph should be rendered as faded because every path from `self.query._root_` passes through an unsatisfied condition node. Runs a BFS from `root_node` refusing to traverse past `_is_faded_gate` nodes unless `skip_gate` is enabled (which flips to `True` upon crossing a satisfied `QuantifiedConditional` like `Exists`/`ForAll` whose inner condition IDs are not in the outer set), then sets `node.faded = True` and `_UNSATISFIED_BORDER_COLOR` on every unreached node.

**Contract (Docstring):** Mark unsatisfied condition nodes and their exclusive descendants as faded.

A node is faded when every path from the root to that node passes through
at least one unsatisfied condition node.  We compute this by BFS from the
root, refusing to traverse *through* unsatisfied condition nodes, then
marking every node the BFS did **not** reach as faded.

Exception: descendants of a *satisfied* QuantifiedConditional (Exists/ForAll)
are always reachable even though their internal condition IDs are not tracked
in the outer satisfied_condition_ids set.  The BFS carries a skip_gate flag
for exactly this case.

**Implementation Details:**
- Key calls: `self.expression_node_map.values`, `queue.pop`, `_is_faded_gate`, `reachable.add`, `isinstance`, `queue.append`, `set`, `self.expression_node_map.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:102 (QueryGraph.__post_init__)`

#### `QueryGraph.visualize`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L148-L185`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L148-L185) (38 LOC)

```python
def visualize(self, *, figure_size=(35, 30), node_size=7000, font_size=25, spacing_x: float=4, spacing_y: float=4, curve_scale: float=0.5, layout: str='tidy', edge_style: str='orthogonal', label_max_chars_per_line: int | None=13, filename: str='query_graph.pdf')
```

**Explanation:** Renders the constructed `QueryGraph` starting from `self.expression_node_map[self.query._root_]` via `rustworkx_utils.GraphVisualizer`, forwarding figure dimensions, node/font sizes, layout (`'tidy'`), orthogonal edge styling, label wrapping, and target `filename` (defaulting to `'query_graph.pdf'`).

**Contract (Docstring):** Visualizes the graph using the specified layout and style options.

Provides a graphical visualization of the graph with customizable options for
size, layout, spacing, and labeling. Requires the rustworkx_utils library for
execution.

**Parameters:**
- `figure_size` = `(35, 30)`
- `node_size` = `7000`
- `font_size` = `25`
- `spacing_x`: `float` = `4`
- `spacing_y`: `float` = `4`
- `curve_scale`: `float` = `0.5`
- `layout`: `str` = `'tidy'`
- `edge_style`: `str` = `'orthogonal'`
- `label_max_chars_per_line`: `int | None` = `13`
- `filename`: `str` = `'query_graph.pdf'`

**Returns:** The rendered visualization object.

**Implementation Details:**
- Key calls: `visualizer.render`, `GraphVisualizer`
- Raises: `Exception` (`ModuleNotFoundError` If rustworkx_utils is not installed.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/krrood_test/test_eql/test_core/test_queries.py:1177 (visualize_query_graph)`, `test/krrood_test/test_eql/test_explanation.py:977 (test_explanation_condition_graph_and_visualize)`, `test/krrood_test/test_eql/test_explanation.py:985 (test_explanation_condition_graph_and_visualize)`, `test/krrood_test/test_eql/test_explanation.py:1026 (test_nested_rule_explanation)`, `test/krrood_test/test_eql/test_rendering.py:55 (test_render_rx_graph_as_igraph_simple)` (+2 more)

#### `QueryGraph.get_expression_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L188-L217`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L188-L217) (30 LOC)

```python
@staticmethod
def get_expression_name(*, expression: Any) -> str
```

**Explanation:** Static pattern-matching formatter returning compact node labels for query-graph visualization: `.attr` for `Attribute`, `[key]` for `Index`, `(pos,k=v)` recursively formatted for `Call`, `(var1,var2)` for `Query`, `expression._name_` for generic `SymbolicExpression` nodes, and `repr(expression)` as fallback.

**Contract (Docstring):** Retrieves the name of a symbolic expression for visualization purposes.

**Parameters:**
- `expression`: `Any` — The symbolic expression to get the name for.

**Returns:** `str` — The name of the expression.

**Implementation Details:**
- Key calls: `expression._name_.split`, `QueryGraph.get_expression_name`, `expression._arguments_.keyword.items`, `','.join`, `repr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:240 (QueryGraph.construct_graph)`

#### `QueryGraph.construct_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L219-L256`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L219-L256) (38 LOC)

```python
def construct_graph(self, *, expression: SymbolicExpression | None=None) -> QueryNode
```

**Explanation:** Recursively builds `QueryNode` vertices and parent-child edges in `self.graph` starting from `expression` (defaulting to `self.query._root_`), memoizing nodes in `self.expression_node_map` to handle DAG sharing without cycles. Assigns color legends via `ColorLegend.from_expression`, records `is_satisfied` from `self.satisfied_condition_ids`, marks `Query` nodes with `wrap_subtree = True`, and delegates child wiring to `_add_children_to_graph`.

**Contract (Docstring):** Construct the graph representation of the query, used for visualization and
introspection.

**Parameters:**
- `expression`: `SymbolicExpression | None` = `None` — The expression to add, defaulting to the query's root.

**Returns:** `QueryNode`

**Implementation Details:**
- Key calls: `self._add_children_to_graph`, `isinstance`, `QueryNode`, `self.get_expression_name`, `ColorLegend.from_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:100 (QueryGraph.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:275 (QueryGraph._add_children_to_graph)`

#### `QueryGraph._add_children_to_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L258-L278`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L258-L278) (21 LOC)

```python
def _add_children_to_graph(self, *, parent_node: QueryNode)
```

**Explanation:** Adds child nodes to the graph recursively.

**Parameters:**
- `parent_node`: `QueryNode` — The parent node of the children to add.

**Implementation Details:**
- Key calls: `self.construct_graph`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:254 (QueryGraph.construct_graph)`

### Class `ColorLegend`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L282-L329`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L282-L329) | **Bases:** `RXUtilsColorLegend` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

Represents a color legend entry for visualizing query graph nodes.

Maps each expression type to a color.

#### `ColorLegend.from_expression`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L290-L329`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L290-L329) (40 LOC)

```python
@classmethod
def from_expression(cls, *, expression: SymbolicExpression, satisfied_condition_ids: OrderedSet[UUID] | None=None) -> ColorLegend
```

**Explanation:** Factory classmethod mapping each EQL AST node type via structural `match` to a `(name, color)` visual legend category (cyan `#17becf` for `Filter`/`GroupedBy`, orange-red `#F54927` for `Aggregator`, red `#d62728` for `Query`, cornflowerblue for `Variable`, sage `#8FC7B8` for `MappedVariable`, orange `#ff7f0e` for `Comparator`, yellow `#eded18` for `ConclusionSelector`, green `#2ca02c` for `LogicalOperator`, light cyan `#8cf2ff` for `Conclusion`, gray for `Literal`/`Concatenation`).

**Parameters:**
- `expression`: `SymbolicExpression`
- `satisfied_condition_ids`: `OrderedSet[UUID] | None` = `None`

**Returns:** `ColorLegend`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:242 (QueryGraph.construct_graph)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:873 (test_query_graph_satisfaction_colors)`, `test/krrood_test/test_eql/test_explanation.py:952 (test_query_graph_satisfaction_colors_all_satisfied)`

### Class `QueryNode`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L333-L348`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py#L333-L348) | **Bases:** `RXUtilsNode` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A node in the query graph.

Overrides the default enclosed name to "Selected Variable".

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `enclosed_name` | `ClassVar[str]` | `'Selected Variable'` |  |
| `is_satisfied` | `bool` | `field(default=False)` | True if this node's expression is a condition participant whose evaluation result was True.  Grounded directly on satisfied_condition_ids, not derived from the faded propagation pass. |

*No methods defined directly on this class (pure data/enum/marker class).*
