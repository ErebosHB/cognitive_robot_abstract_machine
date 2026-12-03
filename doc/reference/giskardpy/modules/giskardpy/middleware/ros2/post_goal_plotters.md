[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.post_goal_plotters`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py) (74 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (0 active, 0 test-only, 3 unreferenced)

## Overview

Defines `PostGoalPlotter` and concrete plotters (`GoalGanttChartPlotter`, `MotionStatechartPlotter`) that render a finished goal's statechart lifecycle Gantt chart and graph topology to PDF files inside a `RunPlotDirectory`.

> **Module docstring:** Debug plots Giskard draws of a finished goal.

## Contents

- **Classes:** [`PostGoalPlotter`](#class-postgoalplotter) (1 methods), [`GoalGanttChartPlotter`](#class-goalganttchartplotter) (1 methods), [`MotionStatechartPlotter`](#class-motionstatechartplotter) (1 methods)

## Classes

### Class `PostGoalPlotter`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:L16-L35`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py#L16-L35) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Writes a debug plot of the finished motion to a file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `executor` | `StatechartExecutor` | *(required)* | The executor holding the data that is plotted. |
| `plot_directory` | `RunPlotDirectory` | *(required)* | Where the plot of each goal is written. |

#### `PostGoalPlotter.plot`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:L32-L35`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py#L32-L35) (4 LOC)

```python
@abstractmethod
def plot(self, *, goal_id: int) -> None
```

**Explanation:** Plot the data recorded for the goal with the given id.

**Parameters:**
- `goal_id`: `int`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.middleware.ros2.post_goal_plotters.GoalGanttChartPlotter.plot`, `giskardpy.middleware.ros2.post_goal_plotters.MotionStatechartPlotter.plot`

### Class `GoalGanttChartPlotter`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:L39-L60`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py#L39-L60) | **Bases:** `PostGoalPlotter` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Plots when each motion statechart node was active.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `second_length_in_cm` | `float` | `1.5` | Width of one second of motion in the chart. |

#### `GoalGanttChartPlotter.plot`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:L49-L60`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py#L49-L60) (12 LOC)

```python
def plot(self, *, goal_id: int) -> None
```

**Explanation (Inherited from `giskardpy.middleware.ros2.post_goal_plotters.PostGoalPlotter.plot`):** Plot the data recorded for the goal with the given id.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `goal_id`: `int`

**Returns:** `None`

**Implementation Details:**
- Key calls: `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `background_node.get_node`, `self.executor.statechart.plot_gantt_chart`, `self.plot_directory.goal_plot_path`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.post_goal_plotters.PostGoalPlotter.plot`

### Class `MotionStatechartPlotter`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:L64-L74`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py#L64-L74) | **Bases:** `PostGoalPlotter` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Draws the structure of the motion statechart that was executed.

#### `MotionStatechartPlotter.plot`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:L69-L74`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py#L69-L74) (6 LOC)

```python
def plot(self, *, goal_id: int) -> None
```

**Explanation (Inherited from `giskardpy.middleware.ros2.post_goal_plotters.PostGoalPlotter.plot`):** Plot the data recorded for the goal with the given id.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `goal_id`: `int`

**Returns:** `None`

**Implementation Details:**
- Key calls: `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `background_node.get_node`, `self.executor.statechart.draw`, `self.plot_directory.goal_plot_path`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.post_goal_plotters.PostGoalPlotter.plot`
