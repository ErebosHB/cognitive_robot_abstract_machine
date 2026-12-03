[Master Index](../../../../README.md) / [Package Guide (`cramph`)](../../../README.md)

# Module `cramph.plotters.styles`

- **Source:** [`cramph/src/cramph/plotters/styles.py`](../../../../../../cramph/src/cramph/plotters/styles.py) (191 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 5 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Centralizes visual styling constants and layout metrics for `StatechartGraphviz`: `Font` (`SANS_SERIF`, `MONOSPACE`), `NodeDrawingStyle` (`MONITOR`, `TASK`, `COMPOSITE` Graphviz styles/shapes), `BorderStyle` (`ROUNDED`, `DASHED_ROUNDED`), frozen `DrawingMetrics` (line widths, font sizes, rank/node separation, compact scaling, and transition-kind `minimum_rank_distance`), and `ObservationDrawingStyle` (darkened print/stroke colors and stroke-width multipliers for `TRUE`, `FALSE`, and `UNKNOWN`).

## Contents

- **Classes:** [`Font`](#class-font) (0 methods), [`NodeDrawingStyle`](#class-nodedrawingstyle) (1 methods), [`BorderStyle`](#class-borderstyle) (0 methods), [`DrawingMetrics`](#class-drawingmetrics) (1 methods), [`ObservationDrawingStyle`](#class-observationdrawingstyle) (3 methods)

## Classes

### Class `Font`

**Source:** [`cramph/src/cramph/plotters/styles.py:L13-L27`](../../../../../../cramph/src/cramph/plotters/styles.py#L13-L27) | **Bases:** `StrEnum` | **Class references:** 8 prod, 10 test

The font families the drawing writes its text in.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NodeDrawingStyle`

**Source:** [`cramph/src/cramph/plotters/styles.py:L33-L58`](../../../../../../cramph/src/cramph/plotters/styles.py#L33-L58) | **Bases:** `Enum` | **Class references:** 15 prod, 3 test

The graphviz style and shape each kind of node is drawn with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `style` | `str` | *(required)* | The graphviz style of a node of this kind. |
| `shape` | `str` | *(required)* | The graphviz shape of a node of this kind. |

#### `NodeDrawingStyle.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/plotters/styles.py:L52-L58`](../../../../../../cramph/src/cramph/plotters/styles.py#L52-L58) (7 LOC)

```python
def __init__(self, style: str, shape: str) -> None
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `style`: `str` — The graphviz style of a node of this kind.
- `shape`: `str` — The graphviz shape of a node of this kind.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.shape`, `self.style`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `BorderStyle`

**Source:** [`cramph/src/cramph/plotters/styles.py:L61-L67`](../../../../../../cramph/src/cramph/plotters/styles.py#L61-L67) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

The graphviz styles of the extra borders drawn around a node.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DrawingMetrics`

**Source:** [`cramph/src/cramph/plotters/styles.py:L74-L134`](../../../../../../cramph/src/cramph/plotters/styles.py#L74-L134) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 4 prod, 8 test

The measurements the drawing is laid out with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `line_width` | `float` | `4` | The thickness in points of every drawn border and edge. |
| `font_size` | `int` | `15` | The size in points of the text in nodes and goals. |
| `rank_separation` | `float` | `1` | The distance in inches between two consecutive rows of nodes. |
| `node_separation` | `float` | `1` | The distance in inches between two nodes of the same row. |
| `arrow_size` | `float` | `1` | The size of the arrow head of a transition, relative to the graphviz default. |
| `compact_separation_factor` | `float` | `0.5` | The multiple of both separations the drawing keeps in compact mode. |
| `compact_bottom_padding_factor` | `float` | `2.5` | The multiple of `line_width` a node reserves below its badges in compact mode, where no conditions follow them. |
| `side_by_side_rank_distance` | `int` | `0` | How many rows apart a dependency of a pause or a reset condition draws its endpoints at least, so the node read may sit beside the node reading it. |
| `stacked_rank_distance` | `int` | `1` | How many rows apart a dependency of every other transition kind draws its endpoints at least, so the node read is drawn a row above the node reading it. |

#### `DrawingMetrics.minimum_rank_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/styles.py:L127-L134`](../../../../../../cramph/src/cramph/plotters/styles.py#L127-L134) (8 LOC)

```python
def minimum_rank_distance(self, *, transition_kind: TransitionKind) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `transition_kind`: `TransitionKind` — The kind of the condition a dependency feeds.

**Returns:** `int` — How many rows apart that dependency draws its endpoints at least.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:65 (ConditionDependency.minimum_rank_distance)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:273 (test_pause_dependency_may_sit_beside_the_node_reading_it)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:287 (test_start_dependency_is_drawn_a_row_above_the_node_reading_it)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:310 (test_merged_arrow_keeps_the_largest_distance_its_conditions_ask_for)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:309 (test_merged_arrow_keeps_the_largest_distance_its_conditions_ask_for)`

### Class `ObservationDrawingStyle`

**Source:** [`cramph/src/cramph/plotters/styles.py:L140-L191`](../../../../../../cramph/src/cramph/plotters/styles.py#L140-L191) | **Bases:** `Enum` | **Class references:** 5 prod, 11 test

How one trinary value is drawn as a line or as text.

Only true and false are colors; a value with no answer yet is plain black and drawn
thin, so it recedes instead of presenting itself as a third value color.

> **Note:** These are the badge colors of `ObservationStateValue` darkened for
    drawing on the page. A badge color fills a cell behind black text and has to stay
    light, which makes it far too pale for a stroke.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color` | `Color` | *(required)* | The color a line or a term carrying this value is drawn in. |
| `line_width_factor` | `float` | *(required)* | The multiple of `DrawingMetrics.line_width` a line carrying this value is drawn with. |

#### `ObservationDrawingStyle.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/plotters/styles.py:L167-L174`](../../../../../../cramph/src/cramph/plotters/styles.py#L167-L174) (8 LOC)

```python
def __init__(self, color_hex: str, line_width_factor: float) -> None
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `color_hex`: `str` — The color a line or a term carrying this value is drawn in.
- `line_width_factor`: `float` — The multiple of `DrawingMetrics.line_width` a line carrying this value is drawn with.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.color`, `self.line_width_factor`
- Key calls: `Color.from_hex`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ObservationDrawingStyle.of_observation`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/styles.py:L177-L184`](../../../../../../cramph/src/cramph/plotters/styles.py#L177-L184) (8 LOC)

```python
@classmethod
def of_observation(cls, *, observation: ObservationStateValue) -> ObservationDrawingStyle
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `observation`: `ObservationStateValue` — The trinary value to draw.

**Returns:** `ObservationDrawingStyle` — The style that value is drawn in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `cramph/src/cramph/plotters/graphviz.py:333 (StatechartGraphviz._color_term)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:341 (test_every_observation_state_has_a_drawing_style)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:366 (test_arrow_takes_the_line_width_of_the_observation_it_carries)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:411 (test_condition_term_is_colored_by_the_value_of_the_term)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:436 (test_condition_term_is_colored_when_its_node_name_reads_as_an_operator)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:453 (test_condition_without_terms_is_spelled_out)` (+2 more)

#### `ObservationDrawingStyle.line_width`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/styles.py:L186-L191`](../../../../../../cramph/src/cramph/plotters/styles.py#L186-L191) (6 LOC)

```python
def line_width(self, *, metrics: DrawingMetrics) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `metrics`: `DrawingMetrics` — The measurements the drawing is laid out with.

**Returns:** `float` — The width of a line carrying this value.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `cramph/src/cramph/plotters/graphviz.py:627 (StatechartGraphviz._add_dependency_edge)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:369 (test_arrow_takes_the_line_width_of_the_observation_it_carries)`
