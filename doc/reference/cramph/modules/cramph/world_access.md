[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.world_access`

- **Source:** [`cramph/src/cramph/world_access.py`](../../../../../cramph/src/cramph/world_access.py) (102 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines the frozen `WorldAccess` value object describing which `semantic_digital_twin` entities a `StatechartNode` touches—`moved_degrees_of_freedom`, `held_degrees_of_freedom`, `read_degrees_of_freedom`, `reparented_frames`, and `read_frames`—along with expression DOF extraction (`degrees_of_freedom_in_expression`), `moved_or_held_degrees_of_freedom`, `union_with`, and `treat_moved_as_held`. Consumed across `cramph`, `giskardpy`, and `coraplex` for causal-edge discovery, conflict detection, and run-start position recording.

> **Module docstring:** What a statechart node does to the world, named by the degrees of freedom and frames it
changes and reads rather than by their values.

## Contents

- **Classes:** [`WorldAccess`](#class-worldaccess) (4 methods)

## Classes

### Class `WorldAccess`

**Source:** [`cramph/src/cramph/world_access.py:L23-L102`](../../../../../cramph/src/cramph/world_access.py#L23-L102) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 31 prod, 3 test

The degrees of freedom and frames a node changes, holds and reads.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `moved_degrees_of_freedom` | `frozenset[DegreeOfFreedom]` | `frozenset()` | The degrees of freedom the node moves somewhere. |
| `held_degrees_of_freedom` | `frozenset[DegreeOfFreedom]` | `frozenset()` | The degrees of freedom the node keeps where they were when it started. |
| `read_degrees_of_freedom` | `frozenset[DegreeOfFreedom]` | `frozenset()` | The degrees of freedom whose state decides what the node observes or aims for. |
| `reparented_frames` | `frozenset[KinematicStructureEntity]` | `frozenset()` | The frames the node attaches to a new parent. |
| `read_frames` | `frozenset[KinematicStructureEntity]` | `frozenset()` | The frames whose place in the kinematic structure decides what the node aims for. |

#### `WorldAccess.moved_or_held_degrees_of_freedom`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/world_access.py:L54-L58`](../../../../../cramph/src/cramph/world_access.py#L54-L58) (5 LOC)

```python
@property
def moved_or_held_degrees_of_freedom(self) -> frozenset[DegreeOfFreedom]
```

**Explanation:** Returns the set union `self.moved_degrees_of_freedom | self.held_degrees_of_freedom`, identifying every DOF that a node actively constrains (either driving toward a target or holding stationary) for conflict detection in `giskardpy` and diagnosis in `coraplex`.

**Returns:** `frozenset[DegreeOfFreedom]` — The degrees of freedom the node moves or holds.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 5, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:192 (TaskStalled.degrees_of_freedom_left_by_earlier_nodes)`

#### `WorldAccess.degrees_of_freedom_in_expression`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/world_access.py:L61-L74`](../../../../../cramph/src/cramph/world_access.py#L61-L74) (14 LOC)

```python
@staticmethod
def degrees_of_freedom_in_expression(*, expression: Scalar | None) -> frozenset[DegreeOfFreedom]
```

**Explanation:** Inspects `expression.free_variables()` (returning an empty `frozenset` if `expression is None`) and collects `variable.dof` for every `DegreeOfFreedomVariable`, enabling automatic discovery of DOFs read by symbolic observation or task expressions.

**Parameters:**
- `expression`: `Scalar | None` — A symbolic expression, or None.

**Returns:** `frozenset[DegreeOfFreedom]` — The degrees of freedom whose variables `expression` depends on.

**Implementation Details:**
- Key calls: `frozenset`, `expression.free_variables`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:193 (MotionStatechartNode.compute_world_access)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:209 (MotionStatechartNode.compute_world_access)`
- Intra-package callers: `cramph/src/cramph/node.py:1791 (StatechartNode.compute_world_access)`

#### `WorldAccess.union_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/world_access.py:L76-L90`](../../../../../cramph/src/cramph/world_access.py#L76-L90) (15 LOC)

```python
def union_with(self, *, other: WorldAccess) -> WorldAccess
```

**Explanation:** Returns a new `WorldAccess` taking the elementwise set union across all five fields (`moved_degrees_of_freedom`, `held_degrees_of_freedom`, `read_degrees_of_freedom`, `reparented_frames`, `read_frames`) with `other`. Used by subclasses such as `MoveBranch` and `giskardpy` motion tasks to combine base and domain-specific world accesses.

**Parameters:**
- `other`: `WorldAccess` — More of what the same node does to the world.

**Returns:** `WorldAccess` — An access holding what both hold.

**Implementation Details:**
- Key calls: `WorldAccess`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/core/placing.py:146 (PlaceAction.compute_world_access)`, `cramph/src/cramph/world_modification_nodes.py:52 (MoveBranch.compute_world_access)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:204 (MotionStatechartNode.compute_world_access)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:524 (BindsGoalReferenceFrame.compute_world_access)`, `giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:100 (SetOdometry.compute_world_access)`

#### `WorldAccess.treat_moved_as_held`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/world_access.py:L92-L102`](../../../../../cramph/src/cramph/world_access.py#L92-L102) (11 LOC)

```python
def treat_moved_as_held(self) -> WorldAccess
```

**Explanation:** Returns a new `WorldAccess` where `moved_degrees_of_freedom` is emptied and merged into `held_degrees_of_freedom` while preserving `read_degrees_of_freedom`, `reparented_frames`, and `read_frames`. Used when a motion task's constraints hold joints stationary rather than moving them.

**Returns:** `WorldAccess` — This access, with what it moves counted as held instead.

**Implementation Details:**
- Key calls: `WorldAccess`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:791 (HoldLink.compute_world_access)`
