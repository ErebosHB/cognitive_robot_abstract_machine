[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.forward_kinematics_binding`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py) (128 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ForwardKinematicsBinding`, which registers a symbolic `HomogeneousTransformationMatrix` backed by `FloatVariableData` so a motion node can freeze the forward kinematics of a `KinematicChain` at a specific instant (`bind`), re-express it under a new root (`change_root`), or retarget its tip (`change_tip`) without recompiling CasADi graphs.

> **Module docstring:** Fixing forward kinematics to the values they have at one moment of a motion.

## Contents

- **Classes:** [`ForwardKinematicsBinding`](#class-forwardkinematicsbinding) (5 methods)

## Classes

### Class `ForwardKinematicsBinding`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:L25-L128`](../../../../../../giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py#L25-L128) | **Bases:** `HasKinematicChainParameter` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 5 test

Fixes the forward kinematics of `kinematic_chain` to the state they had when
`bind` was last called, as `root_T_tip`.

Typically used together with
`giskardpy.motion_statechart.binding_policy.GoalBindingPolicy`, which decides when
`bind` is called.

> **Warning:** Create it in `cramph.node.StatechartNode.set_up`, and keep a
    reference to it in the node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `float_variable_data` | `FloatVariableData` | *(required)* | The data holding the values of the variables `root_T_tip` is expressed over. |
| `name` | `PrefixedName` | *(required)* | The name the variables of `root_T_tip` are created under.  > **Warning:** Make it unique, for example by deriving it from the name of the node     holding the binding. |
| `root_T_tip` | `HomogeneousTransformationMatrix \| None` | `field(default=None, kw_only=True)` | The forward kinematics of `kinematic_chain`, expressed over the variables `bind` sets; created over new variables named after `name` if left unset. |
| `_bound_root_T_tip` | `NDArray[np.float64] \| None` | `field(default=None, init=False, repr=False)` | The forward kinematics `root_T_tip` was last set to, None until then. |

#### `ForwardKinematicsBinding.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:L67-L78`](../../../../../../giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py#L67-L78) (12 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Create `root_T_tip` over new variables if none was given, and register it
with `float_variable_data`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.root_T_tip`
- Key calls: `self.float_variable_data.register_expression`, `HomogeneousTransformationMatrix.create_with_variables`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ForwardKinematicsBinding.change_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:L80-L93`](../../../../../../giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py#L80-L93) (14 LOC)

```python
def change_root(self, *, root: KinematicStructureEntity, world: World) -> None
```

**Explanation:** Measure the chain from `root`, such as after the branch holding its tip was
moved under another parent, keeping the pose of the tip that was bound last.

**Parameters:**
- `root`: `KinematicStructureEntity` — The new root of the chain.
- `world`: `World` — The world used for computing where `root` is now.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.kinematic_chain`
- Key calls: `self._set_root_T_tip`, `replace`, `world.compute_forward_kinematics_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:257 (BaseTurnTowardsGoalPosition.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:424 (DrivenBaseGoal.build_artifacts)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_forward_kinematics_binding.py:49 (test_changing_the_root_measures_the_chain_from_the_new_root)`, `test/giskardpy_test/test_motion_statechart/test_forward_kinematics_binding.py:63 (test_changing_the_root_leaves_the_chain_the_binding_was_given)`

#### `ForwardKinematicsBinding.change_tip`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:L95-L105`](../../../../../../giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py#L95-L105) (11 LOC)

```python
def change_tip(self, *, tip: KinematicStructureEntity, world: World) -> None
```

**Explanation:** Measure the chain up to `tip`, such as once a task knows only when it starts
which entity ends the chain.

**Parameters:**
- `tip`: `KinematicStructureEntity` — The new tip of the chain.
- `world`: `World` — The world used for computing the forward kinematics.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.kinematic_chain`
- Key calls: `self.bind`, `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:177 (KeepHeldBodyUpright.on_start)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_forward_kinematics_binding.py:76 (test_changing_the_tip_leaves_the_chain_the_binding_was_given)`

#### `ForwardKinematicsBinding.bind`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:L107-L117`](../../../../../../giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py#L107-L117) (11 LOC)

```python
def bind(self, *, world: World) -> None
```

**Explanation:** Set `root_T_tip` to the current forward kinematics of the chain.

**Parameters:**
- `world`: `World` — The world used for computing the forward kinematics.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._set_root_T_tip`, `world.compute_forward_kinematics_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:105 (ForwardKinematicsBinding.change_tip)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:499 (BindsGoalReferenceFrame._bind_goal_reference_frame)`, `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:161 (KeepHeldBodyUpright.set_up)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:576 (CartesianPositionStraight.set_up)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:587 (CartesianPositionStraight.on_start)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:803 (HoldLink.set_up)` (+3 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_forward_kinematics_binding.py:38 (_bound)`

#### `ForwardKinematicsBinding._set_root_T_tip`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:L119-L128`](../../../../../../giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py#L119-L128) (10 LOC)

```python
def _set_root_T_tip(self, *, root_T_tip: NDArray[np.float64]) -> None
```

**Explanation:** Set `root_T_tip` to `root_T_tip`.

**Parameters:**
- `root_T_tip`: `NDArray[np.float64]` — A homogeneous transformation matrix.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._bound_root_T_tip`
- Key calls: `self.float_variable_data.set_value`, `root_T_tip[:3, :4].T.flatten`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:93 (ForwardKinematicsBinding.change_root)`, `giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:113 (ForwardKinematicsBinding.bind)`
