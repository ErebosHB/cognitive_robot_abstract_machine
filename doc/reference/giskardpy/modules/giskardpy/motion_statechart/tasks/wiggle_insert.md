[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.wiggle_insert`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py) (348 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements `WiggleInsert`, a `ConvergingTask` for peg-in-hole insertion that adds point and rotation goal constraints perturbed by auxiliary `FloatVariable` noise expressions updated every control tick via momentum-based random walks (or uncorrelated samples) in the plane perpendicular to `hole_normal` and about the hole axis.

> **Module docstring:** A task that inserts a held object by wiggling it into place.

## Contents

- **Classes:** [`WiggleInsert`](#class-wiggleinsert) (9 methods)

## Classes

### Class `WiggleInsert`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:L37-L348`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py#L37-L348) | **Bases:** `ConvergingTask`, `HasKinematicChainParameter`, `HasHolePointParameter`, `HasHoleNormalParameter`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 12 test

Presses the tip link down towards a hole while wiggling it with random translational
and angular noise. Its error is the distance to the hole, in meters.

The wiggle is driven per control cycle through auxiliary variables that are updated
in `on_tick`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `noise_translation` | `float` | `0.5` | Strength of the translational wiggle.  Default is an untuned preset, not a calibrated value. |
| `noise_angle` | `float` | `10` | Strength of the angular wiggle.  Default is an untuned preset, not a calibrated value. |
| `random_walk` | `bool` | `True` | If `True` a random walk is used, otherwise an uncorrelated random sample. |
| `vector_momentum_factor` | `float` | `0.9` | Influence of the previous translational momentum during a random walk. |
| `angular_momentum_factor` | `float` | `0.9` | Influence of the previous angular momentum during a random walk. |
| `center_pull_strength_angle` | `float` | `0.1` | Pull back towards the starting angle during a random walk. |
| `center_pull_strength_vector` | `float` | `0.25` | Pull back towards the hole point during a random walk. |
| `weight` | `float` | `DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE` | Priority weight relative to other tasks. |
| `_control_frequency` | `float` | `field(default=0.0, init=False, repr=False)` | Control frequency, used to scale the per-cycle noise. |
| `_perpendicular_basis_first` | `np.ndarray` | `field(default=None, init=False, repr=False)` | First basis vector of the plane perpendicular to the hole normal. |
| `_perpendicular_basis_second` | `np.ndarray` | `field(default=None, init=False, repr=False)` | Second basis vector of the plane perpendicular to the hole normal. |
| `_current_angle` | `float` | `field(default=0.0, init=False, repr=False)` | Current accumulated wiggle angle. |
| `_angular_momentum` | `float` | `field(default=0.0, init=False, repr=False)` | Current angular momentum of the random walk. |
| `_current_vector` | `np.ndarray` | `field(default=None, init=False, repr=False)` | Current accumulated wiggle translation. |
| `_vector_momentum` | `np.ndarray` | `field(default=None, init=False, repr=False)` | Current translational momentum of the random walk. |
| `_random_translation` | `Vector3` | `field(default=None, init=False, repr=False)` | Auxiliary variable holding the current translational noise in the root frame. |
| `_random_angle` | `symbolic_math.FloatVariable` | `field(default=None, init=False, repr=False)` | Auxiliary variable holding the current angular noise. |

#### `WiggleInsert.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:L146-L147`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py#L146-L147) (2 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (MotionControlContext,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `WiggleInsert.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:L149-L175`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py#L149-L175) (27 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Reads `control_time_step` from `MotionControlContext` to compute `_control_frequency`, zeros random-walk angle/vector states and momenta, and creates and registers the symbolic `_random_translation` (`Vector3`) and `_random_angle` (`FloatVariable`) auxiliary variables on `context.float_variable_data`.

**Contract (Docstring):** Register the noise variables and start the wiggle at rest.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._angular_momentum`, `self._control_frequency`, `self._current_angle`, `self._current_vector`, `self._random_angle`, `self._random_translation`, `self._vector_momentum`
- Key calls: `self.context.float_variable_data.register_expression`, `symbolic_math.FloatVariable`, `Vector3.create_with_variables`, `np.zeros`, `control_time_step.total_seconds`, `self.context.require_extension`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`

#### `WiggleInsert.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:L177-L237`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py#L177-L237) (61 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Constructs an orthonormal basis perpendicular to `hole_normal`, adds point-goal constraints toward `root_P_hole + _random_translation`, adds rotation-goal constraints (weighted at `self.weight + 1`) rotating the tip by `_random_angle` around `tip_V_hole_normal`, registers hole and wiggled-hole debug points, and sets `artifacts.error` to the unperturbed Euclidean distance to `root_P_hole`.

**Contract (Docstring):** Build motion constraints that press the tip into the hole while wiggling.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the distance between the tip and the hole.

**Implementation Details:**
- Key calls: `root_P_current.euclidean_distance`, `artifacts.debug_expressions.append`, `DebugExpression`, `artifacts.geometry.add_rotation_goal_constraints`, `root_R_current.dot`, `self.context.world.compose_forward_kinematics_expression`, `RotationMatrix.from_axis_angle`, `AxisAngle`, `self.context.world.transform`, `artifacts.geometry.add_point_goal_constraints` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `WiggleInsert.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:L239-L252`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py#L239-L252) (14 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue | None` — An optional observation state overwrite

**Implementation Details:**
- Key calls: `self.context.float_variable_data.set_value`, `self._random_walk_translation`, `self._random_walk_angle`, `self._random_sample_translation`, `self._random_sample_angle`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

#### `WiggleInsert._random_sample_angle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:L254-L263`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py#L254-L263) (10 LOC)

```python
def _random_sample_angle(self) -> float
```

**Explanation:** Draw an uncorrelated random angular offset for the current control cycle.

**Returns:** `float` — The sampled angle.

**Implementation Details:**
- Mutates state: `self._current_angle`
- Key calls: `random.random`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:245 (WiggleInsert.on_tick)`

#### `WiggleInsert._random_walk_angle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:L265-L284`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py#L265-L284) (20 LOC)

```python
def _random_walk_angle(self) -> float
```

**Explanation:** Advance the angular random walk by one control cycle, blending in new random
change, applying momentum, and pulling back towards the starting angle.

**Returns:** `float` — The updated accumulated angle.

**Implementation Details:**
- Mutates state: `self._angular_momentum`, `self._current_angle`
- Key calls: `random.random`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:242 (WiggleInsert.on_tick)`

#### `WiggleInsert._random_sample_translation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:L286-L301`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py#L286-L301) (16 LOC)

```python
def _random_sample_translation(self) -> np.ndarray
```

**Explanation:** Draw an uncorrelated random translational offset within the plane perpendicular
to the hole normal.

**Returns:** `np.ndarray` — The sampled translation vector.

**Implementation Details:**
- Mutates state: `self._current_vector`
- Key calls: `random.random`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:244 (WiggleInsert.on_tick)`

#### `WiggleInsert._random_walk_translation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:L303-L327`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py#L303-L327) (25 LOC)

```python
def _random_walk_translation(self) -> np.ndarray
```

**Explanation:** Samples a frequency-scaled random displacement in the plane spanned by `_perpendicular_basis_first` and `_perpendicular_basis_second`, blends it with `_vector_momentum` using `vector_momentum_factor`, integrates into `_current_vector`, and applies a restorative spring pull toward zero scaled by `center_pull_strength_vector`.

**Contract (Docstring):** Advance the translational random walk by one control cycle, blending in new
random change, applying momentum, and pulling back towards the hole center.

**Returns:** `np.ndarray` — The updated accumulated translation vector.

**Implementation Details:**
- Mutates state: `self._current_vector`, `self._vector_momentum`
- Key calls: `random.random`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:241 (WiggleInsert.on_tick)`

#### `WiggleInsert._calculate_perpendicular_basis`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:L330-L348`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py#L330-L348) (19 LOC)

```python
@staticmethod
def _calculate_perpendicular_basis(*, normal: np.ndarray) -> tuple[np.ndarray, np.ndarray]
```

**Explanation:** Return two orthonormal vectors spanning the plane perpendicular to `normal`.

**Parameters:**
- `normal`: `np.ndarray` — Unit vector to compute the perpendicular plane for.

**Returns:** `tuple[np.ndarray, np.ndarray]` — Two orthonormal vectors spanning the plane perpendicular to `normal`.

**Implementation Details:**
- Key calls: `np.linalg.norm`, `np.cross`, `abs`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:190 (WiggleInsert.build_artifacts)`
