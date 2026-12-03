[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.grasped_mechanism`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py) (151 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ArticulateGraspedMechanism`, a `CompositeNode` for opening/closing doors, drawers, or screw caps by an already-grasped handle. Expands into an optional `UpdateTemporaryCollisionRules.for_end_effector`, a low-weight `JointPositionList` driving the mechanism's `ActiveConnection1DOF`, and high-weight `CartesianPose` + `RigidCoupling` tasks keeping the end effector rigidly locked to the handle.

> **Module docstring:** A goal that moves a mechanism, such as a door or a drawer, by the handle the robot
holds.

## Contents

- **Classes:** [`ArticulateGraspedMechanism`](#class-articulategraspedmechanism) (2 methods)

## Classes

### Class `ArticulateGraspedMechanism`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py:L36-L151`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py#L36-L151) | **Bases:** `GiskardTickedNode`, `EndedByOwner`, `CompositeNode`, `HasTipLinkParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 10 prod, 27 test

Drive the degree of freedom of a 1-dof mechanism in an environment to a position
while keeping the end effector fixed relative to the grasped part. The mechanism
moves only as fast as the end effector can move with it.

`tip_link` is the end effector grasping the part.

Assumes that the grasped part (e.g. a handle or a bottle cap) has already been
grasped. Works with any mechanism whose grasped part hangs below an
`ActiveConnection1DOF`, e.g. drawers, doors, or screw caps.

While it runs, `holding_end_effector`, if given, may touch its surroundings.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `environment_link` | `KinematicStructureEntity` | *(required)* | Name of the handle that was grasped. |
| `goal_position` | `float` | *(required)* | The position the degree of freedom is driven to, in rad or m; clamped to its limits once this goal expands. |
| `holding_end_effector` | `EndEffector \| None` | `None` | The end effector holding the grasped part, which is let off collision avoidance while this goal runs, or None to keep every collision check. |
| `mechanism_weight` | `float` | `DefaultWeights.WEIGHT_BELOW_COLLISION_AVOIDANCE` | Weight of the goal driving the degree of freedom of the mechanism.  Below collision avoidance, because following a mechanism contorts the arm against whatever is around it, and at a higher weight the solver buys the trajectory by pushing the arm through what is in its way. |
| `grasp_weight` | `float` | `DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE` | Weight of the tasks keeping the end effector fixed relative to the grasped part.  > **Warning:** Unlike most goals, this one is weighted above collision avoidance on     purpose. Holding on to the grasped part has to matter more than both moving the     mechanism and keeping clear of collisions: at a lower weight the solver buys     clearance by letting the end effector drift off the grasped part, and moves the     mechanism without the end effector holding on to it. |

#### `ArticulateGraspedMechanism.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py:L90-L136`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py#L90-L136) (47 LOC)

```python
def expand(self) -> None
```

**Explanation:** Locates the first ancestor `ActiveConnection1DOF` of `environment_link`, clips `goal_position` to its joint limits, optionally adds `UpdateTemporaryCollisionRules.for_end_effector`, and inserts three children into the statechart: a low-weight `JointPositionList` (`hinge goal`) plus high-weight `CartesianPose` (`hold handle`) and `RigidCoupling` (`move with handle`) tasks binding `tip_link` to `environment_link`.

**Contract (Docstring):** Create the goal that turns the joint of the mechanism to `goal_position`,
clipped to the joint's limits, while the tip keeps holding the handle.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.connection`, `self.goal_position`
- Key calls: `self._add_children_to_statechart`, `JointPositionList`, `JointState.from_mapping`, `CartesianPose`, `KinematicChain`, `Pose`, `RigidCoupling`, `allowances.append`, `UpdateTemporaryCollisionRules.for_end_effector`, `float` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.CompositeNode.expand`
- Test references: `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1433 (TestArticulateGraspedMechanism._expanded_nodes)`

#### `ArticulateGraspedMechanism.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py:L138-L151`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py#L138-L151) (14 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Build an observation that is True once both the degree of freedom and the grip
on the grasped part reached their goals.

Both parts are created here and end only when this goal ends, so each is judged
by what it observes now and stops counting once it drifts away from its goal
again.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `trinary_logic_and`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`
