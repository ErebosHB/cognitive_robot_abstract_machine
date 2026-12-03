[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.collision_checking.collision_detector`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py) (269 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 5 classes, 0 top-level functions, 20 total functions/methods (17 active, 0 test-only, 3 unreferenced)

## Overview

Defines the backend-agnostic `CollisionDetector` abstract base class, `ClosestPoints` query result dataclass, and the `CollisionDetectorModelUpdater` / `CollisionDetectorStateUpdater` callbacks that compile and evaluate vectorized forward-kinematics expressions for all collidable bodies on world changes.

## Contents

- **Classes:** [`CollisionCheckingResult`](#class-collisioncheckingresult) (1 methods), [`ClosestPoints`](#class-closestpoints) (5 methods), [`CollisionDetectorModelUpdater`](#class-collisiondetectormodelupdater) (4 methods), [`CollisionDetectorStateUpdater`](#class-collisiondetectorstateupdater) (2 methods), [`CollisionDetector`](#class-collisiondetector) (8 methods)

## Classes

### Class `CollisionCheckingResult`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L32-L48`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L32-L48) | **Decorators:** `@dataclass` | **Class references:** 17 prod, 4 test

Result of a collision checking operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `contacts` | `list[ClosestPoints]` | `field(default_factory=list)` | List of contacts detected during the collision checking operation. |

#### `CollisionCheckingResult.any`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L42-L48`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L42-L48) (7 LOC)

```python
def any(self) -> bool
```

**Explanation:** Check if there are any contacts in the result.

**Returns:** `bool` — True if there are contacts, False otherwise.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:263 (CollisionDetector.check_collision_between_bodies)`

### Class `ClosestPoints`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L52-L115`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L52-L115) | **Decorators:** `@dataclass` | **Class references:** 18 prod, 2 test

Encapsulates the closest points data between two bodies returned by the collision
detector.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body_a` | `Body` | *(required)* | First body in the collision. |
| `body_b` | `Body` | *(required)* | Second body in the collision. |
| `distance` | `float` | *(required)* | Closest distance between the two bodies. |
| `root_P_point_on_body_a` | `np.ndarray` | *(required)* | Closest point on body_a with respect to the worlds root. |
| `root_P_point_on_body_b` | `np.ndarray` | *(required)* | Closest point on body_b with respect to the worlds root. |
| `root_V_contact_normal_from_b_to_a` | `np.ndarray` | *(required)* | Normal vector of the contact plane from body_b to body_a with respect to the worlds root.  The contact normal points from body_a to body_b. |

#### `ClosestPoints.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L91-L92`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L91-L92) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Formats a `ClosestPoints` contact/distance result as `"<body_a>|-|<body_b>: <distance>"` for concise logging and debugging.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClosestPoints.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L94-L95`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L94-L95) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns `str(self)` so interactive inspections and tracebacks display the compact body-pair and distance summary.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClosestPoints.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L97-L98`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L97-L98) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes `ClosestPoints` solely by `(self.body_a, self.body_b)`, enabling closest-point records to be deduplicated or indexed in sets and dicts by body pair.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClosestPoints.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L100-L101`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L100-L101) (2 LOC)

```python
def __eq__(self, other: CollisionCheck)
```

**Explanation:** Compares two `ClosestPoints` (or `CollisionCheck`) instances for equality by matching `self.body_a == other.body_a` and `self.body_b == other.body_b`, ignoring distance and witness point values.

**Parameters:**
- `other`: `CollisionCheck`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClosestPoints.reverse`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L103-L115`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L103-L115) (13 LOC)

```python
def reverse(self)
```

**Explanation:** Returns a new ClosestPoints object with the same data but with body_a and body_b
swapped.

**Returns:** Returns `ClosestPoints(body_a=self.body_b, body_b=self.body_a, root_P_point_on_body_a=self.root_P_point_on_body_b, root_P_point_on_body_b=self.root_P_point_on_body_a, root_V_contact_normal_`.

**Implementation Details:**
- Key calls: `ClosestPoints`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `CollisionDetectorModelUpdater`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L119-L172`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L119-L172) | **Bases:** `ModelChangeCallback` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

Updates and compiles the collision detector's collision forward kinematics
expressions when the world model changes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collision_detector` | `CollisionDetector` | `field(kw_only=True)` | Reference to the collision detector. |
| `compiled_collision_fks` | `CompiledFunction` | `field(init=False)` | Compiled collision FK function. |

#### `CollisionDetectorModelUpdater.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L135-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L135-L137) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Sets `self._world` from `self.collision_detector._world` and delegates to `ModelChangeCallback.__post_init__()` to register for world structural updates.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._world`
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `CollisionDetectorModelUpdater.on_model_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L139-L143`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L139-L143) (5 LOC)

```python
def on_model_change(self, **kwargs)
```

**Explanation:** Callback handler triggered on world model mutations; returns early if the world is empty, otherwise calls `self.collision_detector.sync_world_model()` and recompiles all collidable body forward-kinematics expressions via `self.compile_collision_fks()`.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Key calls: `self.compile_collision_fks`, `self.collision_detector.sync_world_model`, `self._world.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:213 (CollisionDetector.__post_init__)`

#### `CollisionDetectorModelUpdater.compile_collision_fks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L145-L169`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L145-L169) (25 LOC)

```python
def compile_collision_fks(self)
```

**Explanation:** Builds a vertically stacked symbolic matrix of forward-kinematics transforms from `world.root` to every body in `world.bodies_with_collision` (using an identity `HomogeneousTransformationMatrix` if the root itself has collision). Compiles the stacked expression against `world.state.position_float_variables` and binds `world.state.positions` directly as a zero-copy memory view when non-constant.

**Contract (Docstring):** Compile the collision FK functions for all bodies with collision.

**Implementation Details:**
- Mutates state: `self.compiled_collision_fks`
- Key calls: `collision_fks.is_constant`, `self.compiled_collision_fks.bind_args_to_memory_view`, `collision_fks.compile`, `VariableParameters.from_lists`, `Matrix.vstack`, `body.has_collision`, `collision_fks.append`, `HomogeneousTransformationMatrix`, `self._world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:143 (CollisionDetectorModelUpdater.on_model_change)`

#### `CollisionDetectorModelUpdater.compute`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L171-L172`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L171-L172) (2 LOC)

```python
def compute(self) -> np.ndarray
```

**Explanation:** Evaluates `self.compiled_collision_fks.evaluate()` and returns the resulting NumPy array of stacked 4x4 collision transforms. Currently unreferenced in production code because `CollisionDetectorStateUpdater` evaluates `compiled_collision_fks` directly.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `self.compiled_collision_fks.evaluate`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `CollisionDetectorStateUpdater`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L176-L194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L176-L194) | **Bases:** `StateChangeCallback` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

Updates the collision detector's collision FK cache when the world state changes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collision_detector` | `CollisionDetector` | `field(kw_only=True)` | Reference to the collision detector that this updater belongs to. |

#### `CollisionDetectorStateUpdater.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L186-L188`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L186-L188) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Sets `self._world` from `self.collision_detector._world` and invokes `StateChangeCallback.__post_init__()` to subscribe to world joint-state updates.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._world`
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.StateChangeCallback.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `CollisionDetectorStateUpdater.on_state_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L190-L194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L190-L194) (5 LOC)

```python
def on_state_change(self, **kwargs)
```

**Explanation:** Callback handler triggered on world state changes; exits early if the world is empty, otherwise evaluates `world_model_updater.compiled_collision_fks` in place and calls `self.collision_detector.sync_world_state()` to push updated poses into the collision backend.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Key calls: `self.collision_detector.sync_world_state`, `self.collision_detector.world_model_updater.compiled_collision_fks.evaluate`, `self._world.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:214 (CollisionDetector.__post_init__)`

### Class `CollisionDetector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L198-L269`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L198-L269) | **Bases:** `WorldEntityWithClassBasedID`, `abc.ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 8 prod, 0 test

Abstract class for collision detectors.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_model_updater` | `CollisionDetectorModelUpdater` | `field(init=False)` |  |
| `world_state_updater` | `CollisionDetectorStateUpdater` | `field(init=False)` |  |

#### `CollisionDetector.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L206-L214`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L206-L214) (9 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes and attaches `CollisionDetectorModelUpdater` and `CollisionDetectorStateUpdater` callbacks to the detector, then immediately invokes `on_model_change()` and `on_state_change()` to synchronize the backend with the current world.

**Implementation Details:**
- Mutates state: `self.world_model_updater`, `self.world_state_updater`
- Key calls: `self.world_state_updater.on_state_change`, `self.world_model_updater.on_model_change`, `CollisionDetectorStateUpdater`, `CollisionDetectorModelUpdater`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `CollisionDetector.get_all_collision_fks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L216-L217`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L216-L217) (2 LOC)

```python
def get_all_collision_fks(self) -> np.ndarray
```

**Explanation:** Returns the cached NumPy output buffer (`compiled_collision_fks._out`) containing the stacked 4x4 world-frame transforms for all collidable bodies, avoiding recomputation after state updates.

**Returns:** `np.ndarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:474 (BulletCollisionDetector.sync_world_state)`

#### `CollisionDetector.get_collision_fk`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L219-L220`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L219-L220) (2 LOC)

```python
def get_collision_fk(self, body_id: UUID)
```

**Explanation:** No-op placeholder method accepting a `body_id: UUID` that currently does nothing (`pass`) and is unreferenced across the codebase.

**Parameters:**
- `body_id`: `UUID`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionDetector.sync_world_model`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L223-L226`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L223-L226) (4 LOC)

```python
@abc.abstractmethod
def sync_world_model(self) -> None
```

**Explanation:** Synchronize the collision checker with the current world model.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.collision_checking.pybullet_collision_detector.BulletCollisionDetector.sync_world_model`, `semantic_digital_twin.collision_checking.trimesh_collision_detector.FCLCollisionDetector.sync_world_model`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:142 (CollisionDetectorModelUpdater.on_model_change)`

#### `CollisionDetector.sync_world_state`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L229-L232`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L229-L232) (4 LOC)

```python
@abc.abstractmethod
def sync_world_state(self) -> None
```

**Explanation:** Synchronize the collision checker with the current world state.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.collision_checking.pybullet_collision_detector.BulletCollisionDetector.sync_world_state`, `semantic_digital_twin.collision_checking.trimesh_collision_detector.FCLCollisionDetector.sync_world_state`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:194 (CollisionDetectorStateUpdater.on_state_change)`

#### `CollisionDetector.check_collisions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L235-L244`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L235-L244) (10 LOC)

```python
@abc.abstractmethod
def check_collisions(self, collision_matrix: CollisionMatrix) -> CollisionCheckingResult
```

**Explanation:** Computes the collisions for all checks in the collision matrix.

If collision_matrix is None, checks all collisions.

**Parameters:**
- `collision_matrix`: `CollisionMatrix`

**Returns:** `CollisionCheckingResult` — A list of detected collisions.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.collision_checking.pybullet_collision_detector.BulletCollisionDetector.check_collisions`, `semantic_digital_twin.collision_checking.trimesh_collision_detector.FCLCollisionDetector.check_collisions`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:258 (CollisionDetector.check_collision_between_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:323 (CollisionManager.compute_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:441 (AllowDefaultInCollision._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:504 (AllowAlwaysInCollision._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:590 (AllowNeverInCollision._update)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_detectors.py:121 (test_all_collisions)`

#### `CollisionDetector.check_collision_between_bodies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L246-L263`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L246-L263) (18 LOC)

```python
def check_collision_between_bodies(self, body_a: Body, body_b: Body, distance: float=0.0) -> ClosestPoints | None
```

**Explanation:** Checks for collisions between two bodies.

**Parameters:**
- `body_a`: `Body` — The first body to check for collisions.
- `body_b`: `Body` — The second body to check for collisions.
- `distance`: `float` = `0.0` — The distance threshold for collision detection.

**Returns:** `ClosestPoints | None` — The closest points of contact if a collision is detected, otherwise None.

**Implementation Details:**
- Key calls: `collision.any`, `self.check_collisions`, `CollisionMatrix`, `CollisionCheck.create_and_validate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 9)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:92 (InContactWith.compute_distance)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:236 (SupportedBy.__call__)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:352 (test_external_collision_avoidance_battle)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:359 (test_external_collision_avoidance_battle)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_detectors.py:25 (test_simple_collision)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_detectors.py:37 (test_contact_distance)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_detectors.py:71 (test_contact_distance_compound_front)` (+4 more)

#### `CollisionDetector.reset_cache`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L266-L269`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py#L266-L269) (4 LOC)

```python
@abc.abstractmethod
def reset_cache(self)
```

**Explanation:** Reset any caches the collision checker may have.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.collision_checking.pybullet_collision_detector.BulletCollisionDetector.reset_cache`, `semantic_digital_twin.collision_checking.trimesh_collision_detector.FCLCollisionDetector.reset_cache`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:617 (AllowNeverInCollision._update_collision_matrix)`
