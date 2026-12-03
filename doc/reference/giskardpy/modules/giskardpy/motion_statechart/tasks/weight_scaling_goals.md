[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.weight_scaling_goals`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/weight_scaling_goals.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/weight_scaling_goals.py) (56 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Implements `MaxManipulability`, a `ConvergingTask` that symbolically computes Yoshikawa's manipulability index `sqrt(det(J * J^T))` for a rotational kinematic chain's tip position Jacobian and adds a scalar constraint driving manipulability toward `goal_manipulability`.

> **Module docstring:** Goals that shape a motion by scaling the weights of the other tasks.

## Contents

- **Classes:** [`MaxManipulability`](#class-maxmanipulability) (1 methods)

## Classes

### Class `MaxManipulability`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/weight_scaling_goals.py:L15-L56`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/weight_scaling_goals.py#L15-L56) | **Bases:** `ConvergingTask`, `HasKinematicChainParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 7 test

This goal maximizes the manipulability of `kinematic_chain`.

This chain should only include rotational joint and no linear joints i.e. torso lift
joints or odometry joints.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_manipulability` | `float` | `0.5` | The manipulability measure of the chain this task drives towards. |

#### `MaxManipulability.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/weight_scaling_goals.py:L28-L56`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/weight_scaling_goals.py#L28-L56) (29 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Computes symbolic tip position `root_P_tip`, differentiates it with respect to its free joint variables to obtain the translational Jacobian `J`, forms Yoshikawa's manipulability `sqrt(det(J * J^T))`, registers a scalar position constraint toward `self.goal_manipulability`, and sets `artifacts.error = abs(goal_manipulability - manipulability)`.

**Contract (Docstring):** Build a constraint that drives the manipulability measure towards
`goal_manipulability`.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is how far the manipulability measure is from its target value.

**Implementation Details:**
- Key calls: `sm.abs`, `artifacts.geometry.add_position_constraint`, `sm.sqrt`, `jacobian_gram.det`, `jacobian.dot`, `position_expression.jacobian`, `sm.vstack`, `root_P_tip.free_variables`, `self.context.world.compose_forward_kinematics_expression`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
