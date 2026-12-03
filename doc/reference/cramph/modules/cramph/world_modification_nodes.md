[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.world_modification_nodes`

- **Source:** [`cramph/src/cramph/world_modification_nodes.py`](../../../../../cramph/src/cramph/world_modification_nodes.py) (57 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines `MoveBranch`, a `SucceedsOnObservingTrue` `StatechartNode` that reparents a `KinematicStructureEntity` subtree in `context.world` via `world.move_branch(self.branch_root, self.new_parent)` inside `on_start()`. Declares `reparented_frames={self.branch_root}` in `compute_world_access()` for causal-edge tracking and triggers automatic kinematic-revision recompilation across the statechart on the next tick.

> **Module docstring:** Nodes that change the kinematic structure of the world.

## Contents

- **Classes:** [`MoveBranch`](#class-movebranch) (3 methods)

## Classes

### Class `MoveBranch`

**Source:** [`cramph/src/cramph/world_modification_nodes.py:L21-L57`](../../../../../cramph/src/cramph/world_modification_nodes.py#L21-L57) | **Bases:** `SucceedsOnObservingTrue`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 26 test

Moves an entity, with everything below it, under a new parent when it starts, see
`semantic_digital_twin.world.World.move_branch`, and succeeds once it did.

The statechart then builds every node again, so that nodes reading the moved branch
follow its new parent.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `branch_root` | `KinematicStructureEntity` | *(required)* | The root of the branch that is moved. |
| `new_parent` | `KinematicStructureEntity` | *(required)* | The entity the branch is moved under. |

#### `MoveBranch.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/world_modification_nodes.py:L40-L41`](../../../../../cramph/src/cramph/world_modification_nodes.py#L40-L41) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

#### `MoveBranch.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/world_modification_nodes.py:L43-L44`](../../../../../cramph/src/cramph/world_modification_nodes.py#L43-L44) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.world.move_branch`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.on_start`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:1052 (TurnToAGoalSetOnStart.on_start)`

#### `MoveBranch.compute_world_access`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/world_modification_nodes.py:L46-L57`](../../../../../cramph/src/cramph/world_modification_nodes.py#L46-L57) (12 LOC)

```python
def compute_world_access(self) -> WorldAccess
```

**Explanation:** Implementation defined in source.

**Returns:** `WorldAccess` — What `cramph.node.StatechartNode.compute_world_access` returns, with `branch_root` attached to a new parent.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().compute_world_access().union_with`, `super().compute_world_access`, `super`, `WorldAccess`, `frozenset`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.compute_world_access) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `cramph.node.StatechartNode.compute_world_access`
- Test references: `test/coraplex_test/test_plan/test_world_access.py:78 (test_setting_the_odometry_moves_the_degrees_of_freedom_of_the_drive)`, `test/coraplex_test/test_plan/test_world_access.py:90 (test_holding_the_base_holds_and_does_not_move_its_degrees_of_freedom)`, `test/coraplex_test/test_plan/test_world_access.py:103 (test_a_goal_bound_relative_to_the_robot_reads_where_the_base_stands)`, `test/coraplex_test/test_plan/test_world_access.py:118 (test_moving_a_branch_reattaches_its_root)`
