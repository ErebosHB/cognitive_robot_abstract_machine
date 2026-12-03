[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.collision_checking.collision_matrix`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py) (326 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 6 classes, 0 top-level functions, 27 total functions/methods (26 active, 1 test-only, 0 unreferenced)

## Overview

Defines `CollisionCheck`, `CollisionMatrix`, `CollisionRule`, and related data structures representing canonicalized body-pair distance checks, matrix buffering, group-pair queries, and world-model-versioned rule updates.

## Contents

- **Classes:** [`CollisionCheck`](#class-collisioncheck) (10 methods), [`CollisionMatrix`](#class-collisionmatrix) (8 methods), [`CollisionRule`](#class-collisionrule) (4 methods), [`MaxAvoidedCollisionsRule`](#class-maxavoidedcollisionsrule) (1 methods), [`DefaultMaxAvoidedCollisions`](#class-defaultmaxavoidedcollisions) (1 methods), [`MaxAvoidedCollisionsOverride`](#class-maxavoidedcollisionsoverride) (3 methods)

## Classes

### Class `CollisionCheck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L31-L138`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L31-L138) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 45 prod, 23 test

Represents a collision check between two bodies.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body_a` | `Body` | *(required)* | First body in the collision check. |
| `body_b` | `Body` | *(required)* | Second body in the collision check. |
| `distance` | `float \| None` | `None` | Minimum distance to check for collisions. |

#### `CollisionCheck.copy_for_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L50-L55`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L50-L55) (6 LOC)

```python
def copy_for_world(self, world: World) -> Self
```

**Explanation:** Constructs an equivalent `CollisionCheck` bound to `world` by resolving `self.body_a.id` and `self.body_b.id` via `world.get_world_entity_with_id_by_id` while preserving `self.distance`.

**Parameters:**
- `world`: `World`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `CollisionCheck`, `world.get_world_entity_with_id_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:191 (JointState.copy_for_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:287 (WorldEntityWithID.copy_for_world._resolve_item)`

#### `CollisionCheck.create_for_bodies_with_collision`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L58-L83`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L58-L83) (26 LOC)

```python
@classmethod
def create_for_bodies_with_collision(cls, body_a: Body, body_b: Body, distance: float | None=None) -> Self
```

**Explanation:** Fast factory classmethod for bodies already filtered by `World.bodies_with_collision` (avoiding repeated mesh inspection). Validates that `distance` is non-negative (`NegativeCollisionCheckingDistanceError`) and `body_a != body_b` (`InvalidBodiesInCollisionCheckError`), then canonicalizes ordering with `sort_bodies()`.

**Contract (Docstring):** Creates a CollisionCheck instance for two bodies that are already known to have
collision geometry, for example because they come from
`World.bodies_with_collision`.

Makes sure body_a and body_b are sorted properly.
> **Note:** Inspecting the geometry of a body builds a mesh of every collision
    shape, so a caller that covers every body pair would pay for it
    quadratically. Use `create_and_validate` where the bodies were not
    filtered yet.

**Parameters:**
- `body_a`: `Body` — First body in the collision check.
- `body_b`: `Body` — Second body in the collision check.
- `distance`: `float | None` = `None` — Minimum distance to check for collisions.

**Returns:** `Self` — CollisionCheck instance with sorted bodies.

**Implementation Details:**
- Key calls: `self.sort_bodies`, `InvalidBodiesInCollisionCheckError`, `NegativeCollisionCheckingDistanceError`, `cls`
- Raises: `InvalidBodiesInCollisionCheckError`; `NegativeCollisionCheckingDistanceError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 8)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:99 (CollisionCheck.create_and_validate)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:165 (AvoidAllCollisions._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:209 (AvoidExternalCollisions._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:260 (AvoidSelfCollisions._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:354 (AllowCollisionBetweenEndEffectorsAndHeldBodies._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:383 (AllowNonRobotCollisions._update)` (+5 more)
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:354 (TestCollisionRules.test_the_fingers_of_a_gripper_may_touch_each_other.check)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:878 (TestCollisionCheckConstruction.test_bodies_are_sorted)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:887 (TestCollisionCheckConstruction.test_identical_bodies_are_rejected)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:891 (TestCollisionCheckConstruction.test_negative_distance_is_rejected)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:911 (TestCollisionCheckConstruction.test_geometry_is_not_inspected_for_bodies_that_were_already_filtered)` (+3 more)

#### `CollisionCheck.create_and_validate`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L86-L105`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L86-L105) (20 LOC)

```python
@classmethod
def create_and_validate(cls, body_a: Body, body_b: Body, distance: float | None=None) -> Self
```

**Explanation:** Validated factory classmethod that delegates to `create_for_bodies_with_collision` and additionally asserts that both `body_a.has_collision()` and `body_b.has_collision()` hold, raising `BodyHasNoGeometryError` otherwise. Widely used cross-package when constructing checks from arbitrary body references.

**Contract (Docstring):** Creates a CollisionCheck instance and validates its properties, including that
both bodies have collision geometry.

Makes sure body_a and body_b are sorted properly.

**Parameters:**
- `body_a`: `Body` — First body in the collision check.
- `body_b`: `Body` — Second body in the collision check.
- `distance`: `float | None` = `None` — Minimum distance to check for collisions.

**Returns:** `Self` — Validated CollisionCheck instance.

**Implementation Details:**
- Key calls: `self.body_b.has_collision`, `BodyHasNoGeometryError`, `self.body_a.has_collision`, `cls.create_for_bodies_with_collision`
- Raises: `BodyHasNoGeometryError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 5, dynamic: 0, tests: 11)
- Cross-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:155 (SelfCollisionMatrixInterface.sort_bodies)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:209 (SelfCollisionMatrixInterface._sync_reasons_to_collision_pairs)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:221 (SelfCollisionMatrixInterface.add_pair)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:226 (SelfCollisionMatrixInterface.remove_pair)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:260 (CollisionDetector.check_collision_between_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:211 (CollisionMatrix.is_collision_groups_combination_checked)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:150 (AvoidCollisionBetweenGroups._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:202 (AvoidExternalCollisions._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:312 (AllowCollisionBetweenGroups._update)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:241 (TestCollisionRules.test_AllowNonRobotCollisions)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:247 (TestCollisionRules.test_AllowNonRobotCollisions)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:258 (TestCollisionRules.test_AllowNonRobotCollisions)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:264 (TestCollisionRules.test_AllowNonRobotCollisions)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:339 (TestCollisionRules.test_a_held_body_may_touch_the_end_effector_holding_it)` (+6 more)

#### `CollisionCheck.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L107-L108`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L107-L108) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats the check as `"CollisionCheck(<body_a.name>, <body_b.name>, <distance>)"` for readable diagnostics.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionCheck.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L110-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L110-L111) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes a `CollisionCheck` solely by `(self.body_a, self.body_b)`, allowing checks for the same pair with different distance thresholds to overwrite or match each other in sets.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionCheck.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L113-L114`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L113-L114) (2 LOC)

```python
def __eq__(self, other: CollisionCheck)
```

**Explanation:** Returns `True` when `self.body_a == other.body_a` and `self.body_b == other.body_b`, treating distance as metadata rather than identity.

**Parameters:**
- `other`: `CollisionCheck`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionCheck.bodies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L116-L117`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L116-L117) (2 LOC)

```python
def bodies(self) -> tuple[Body, Body]
```

**Explanation:** Returns the canonical 2-tuple `(self.body_a, self.body_b)` of bodies participating in the collision check.

**Returns:** `tuple[Body, Body]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:244 (CollisionManager._checked_distances)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:915 (TestCollisionCheckConstruction.test_geometry_is_not_inspected_for_bodies_that_were_already_filtered)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:952 (distance_in_collision_matrix)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:1219 (TestExternalCollisionsOfBodySubset.test_temporary_body_subset_rule_does_not_restore_allowed_self_collisions)`

#### `CollisionCheck.sort_bodies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L119-L121`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L119-L121) (3 LOC)

```python
def sort_bodies(self)
```

**Explanation:** Swaps `self.body_a` and `self.body_b` whenever `self.body_a.id > self.body_b.id` so unordered body pairs map to a single canonical representation.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:82 (CollisionCheck.create_for_bodies_with_collision)`

#### `CollisionCheck.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L123-L129`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L123-L129) (7 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `CollisionCheck._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L132-L138`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L132-L138) (7 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `tracker.get`, `from_json`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `CollisionMatrix`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L142-L213`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L142-L213) | **Decorators:** `@dataclass` | **Class references:** 22 prod, 16 test

Describes a matrix in sparse format by storing only unique pairs of bodies with
collision checks.

This is the input for collision checking algorithms.
> **Note:** CollisionRule objects are the intended way to modify collision matrices.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collision_checks` | `set[CollisionCheck]` | `field(default_factory=set)` | Set of collision checks that should be performed. |

#### `CollisionMatrix.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L156-L157`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L156-L157) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-init hook that invokes `self.sort_bodies()` to ensure every `CollisionCheck` in `self.collision_checks` is canonically ordered by body UUID.

**Implementation Details:**
- Key calls: `self.sort_bodies`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionMatrix.sort_bodies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L159-L161`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L159-L161) (3 LOC)

```python
def sort_bodies(self)
```

**Explanation:** Iterates over all entries in `self.collision_checks` and calls `collision.sort_bodies()` on each to enforce canonical pair ordering.

**Implementation Details:**
- Key calls: `collision.sort_bodies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:157 (CollisionMatrix.__post_init__)`

#### `CollisionMatrix.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L163-L164`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L163-L164) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes the mutable `CollisionMatrix` by object identity (`hash(id(self))`), enabling it to be used as a memoization key while avoiding hashing its mutable set.

**Implementation Details:**
- Key calls: `hash`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionMatrix.apply_buffer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L166-L174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L166-L174) (9 LOC)

```python
def apply_buffer(self, buffer: float)
```

**Explanation:** Rebuilds `self.collision_checks` with each check's non-`None` `distance` increased by `buffer`, widening the detection margin before constraints activate.

**Parameters:**
- `buffer`: `float`

**Implementation Details:**
- Mutates state: `self.collision_checks`
- Key calls: `CollisionCheck`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:303 (CollisionManager.update_collision_matrix)`

#### `CollisionMatrix.create_all_checks`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L177-L183`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L177-L183) (7 LOC)

```python
@classmethod
def create_all_checks(cls, distance: float, world: World) -> Self
```

**Explanation:** Test-only classmethod that builds a complete `CollisionMatrix` containing a `CollisionCheck(body_a, body_b, distance)` for every unordered pair in `combinations(world.bodies_with_collision, 2)`.

**Parameters:**
- `distance`: `float`
- `world`: `World`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `CollisionMatrix`, `CollisionCheck`, `combinations`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_detectors.py:122 (test_all_collisions)`

#### `CollisionMatrix.add_collision_checks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L185-L194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L185-L194) (10 LOC)

```python
def add_collision_checks(self, collision_checks: set[CollisionCheck])
```

**Explanation:** Adds collision checks to the matrix.

A check for a body pair the matrix already contains replaces the distance of
that pair.

**Parameters:**
- `collision_checks`: `set[CollisionCheck]`

**Implementation Details:**
- Mutates state: `self.collision_checks`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:91 (AvoidCollisionRule.apply_to_collision_matrix)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:998 (TestOverlappingCollisionChecks.test_added_check_replaces_the_distance_of_the_same_pair)`

#### `CollisionMatrix.remove_collision_checks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L196-L197`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L196-L197) (2 LOC)

```python
def remove_collision_checks(self, collision_checks: set[CollisionCheck])
```

**Explanation:** Subtracts the given set of `collision_checks` from `self.collision_checks` in place via set difference.

**Parameters:**
- `collision_checks`: `set[CollisionCheck]`

**Implementation Details:**
- Mutates state: `self.collision_checks`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:114 (AllowCollisionRule.apply_to_collision_matrix)`

#### `CollisionMatrix.is_collision_groups_combination_checked`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L199-L213`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L199-L213) (15 LOC)

```python
def is_collision_groups_combination_checked(self, group_a: CollisionGroup, group_b: CollisionGroup) -> bool
```

**Explanation:** Evaluates the Cartesian product of `group_a.bodies` and `group_b.bodies` and returns `True` if any validated `CollisionCheck` pair is present in `self.collision_checks`. Used cross-package to determine whether two rigid collision groups require active avoidance constraints.

**Contract (Docstring):** Checks if any combination of bodies between groups is in the collision matrix.

**Parameters:**
- `group_a`: `CollisionGroup` — The first collision group.
- `group_b`: `CollisionGroup` — The second collision group.

**Returns:** `bool` — True if any combination of bodies between the groups is in the collision matrix, False otherwise.

**Implementation Details:**
- Key calls: `any`, `CollisionCheck.create_and_validate`, `product`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:650 (_SelfCollisionAvoidanceTask.build)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:715 (TestCollisionGroups.test_is_collision_groups_combination_checked)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:719 (TestCollisionGroups.test_is_collision_groups_combination_checked)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:731 (TestCollisionGroups.test_is_collision_groups_combination_checked)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:741 (TestCollisionGroups.test_is_collision_groups_combination_checked)`

### Class `CollisionRule`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L217-L259`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L217-L259) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 38 prod, 2 test

Base class for collision rules.

They modify collision matrices by adding or removing collision checks.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_last_world_model_version` | `int` | `field(init=False, default=-1, compare=False)` | Used to prevent updating the collision matrix when the world model has not changed. |

#### `CollisionRule.apply_to_collision_matrix`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L230-L233`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L230-L233) (4 LOC)

```python
@abstractmethod
def apply_to_collision_matrix(self, collision_matrix: CollisionMatrix)
```

**Explanation:** Abstract method implemented by `AvoidCollisionRule` and `AllowCollisionRule` subclasses to add or remove `CollisionCheck` entries on the provided `CollisionMatrix`.

**Contract (Docstring):** Modifies the collision matrix by adding or removing collision checks.

**Parameters:**
- `collision_matrix`: `CollisionMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overridden by: `semantic_digital_twin.collision_checking.collision_rules.AvoidCollisionRule.apply_to_collision_matrix`, `semantic_digital_twin.collision_checking.collision_rules.AllowCollisionRule.apply_to_collision_matrix`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:626 (_SelfCollisionAvoidanceTask.create_self_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:263 (CollisionManager._collision_matrix_of)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:439 (AllowDefaultInCollision._update)`

#### `CollisionRule.is_up_to_date`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L235-L239`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L235-L239) (5 LOC)

```python
def is_up_to_date(self, world: World) -> bool
```

**Explanation:** Checks if the collision rule is up to date with the current state of the world.

**Parameters:**
- `world`: `World`

**Returns:** `bool` — Returns `self._last_world_model_version == world._model_manager.version`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:248 (CollisionRule.update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:123 (AllowCollisionRule.update)`

#### `CollisionRule.update`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L241-L251`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L241-L251) (11 LOC)

```python
def update(self, world: World)
```

**Explanation:** Lazily refreshes the rule against `world`: returns immediately if `self.is_up_to_date(world)` is `True`, otherwise calls `self._update(world)` and caches `world._model_manager.version` in `_last_world_model_version`.

**Contract (Docstring):** Updates the collision rule based on the current state of the world, if the world
model has changed.

**Parameters:**
- `world`: `World` — The world used for updating

**Implementation Details:**
- Mutates state: `self._last_world_model_version`
- Key calls: `self._update`, `self.is_up_to_date`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 7)
- Overridden by: `semantic_digital_twin.collision_checking.collision_rules.AllowCollisionRule.update`, `semantic_digital_twin.collision_checking.collision_rules.SelfCollisionMatrixRule.update`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:621 (_SelfCollisionAvoidanceTask.create_self_collision_matrix)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:126 (AllowCollisionRule.update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:889 (SelfCollisionMatrixRule.compute_self_collision_matrix)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:161 (TestCollisionRules.test_AvoidCollisionBetweenGroups)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:237 (TestCollisionRules.test_AllowNonRobotCollisions)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:276 (TestCollisionRules.test_AvoidExternalCollisions)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:384 (TestCollisionRules.test_AvoidExternalCollisions_with_attached_body)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:395 (TestCollisionRules.test_AvoidExternalCollisions_with_attached_body)` (+2 more)

#### `CollisionRule._update`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L254-L259`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L254-L259) (6 LOC)

```python
@abstractmethod
def _update(self, world: World)
```

**Explanation:** Specific update logic for the collision rule.

**Parameters:**
- `world`: `World` — The world used for updating.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.collision_checking.collision_rules.AvoidCollisionBetweenGroups._update`, `semantic_digital_twin.collision_checking.collision_rules.AvoidAllCollisions._update`, `semantic_digital_twin.collision_checking.collision_rules.AvoidExternalCollisions._update`, `semantic_digital_twin.collision_checking.collision_rules.AvoidSelfCollisions._update`, `semantic_digital_twin.collision_checking.collision_rules.AllowAllCollisions._update`, `semantic_digital_twin.collision_checking.collision_rules.AllowCollisionForBodies._update`, `semantic_digital_twin.collision_checking.collision_rules.AllowCollisionBetweenGroups._update`, `semantic_digital_twin.collision_checking.collision_rules.AllowCollisionForEndEffector._update` (+9 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:250 (CollisionRule.update)`

### Class `MaxAvoidedCollisionsRule`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L263-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L263-L274) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

Base class for collision rules that define the maximum number of collisions that can
be avoided for a given body.

#### `MaxAvoidedCollisionsRule.get_max_avoided_collisions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L270-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L270-L274) (5 LOC)

```python
@abstractmethod
def get_max_avoided_collisions(self, body: Body) -> int | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `body`: `Body` — The body for which to get the maximum number of collisions that can be avoided.

**Returns:** `int | None` — The maximum number of collisions that can be avoided for the given body, or None if no rule is defined for it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.collision_checking.collision_matrix.DefaultMaxAvoidedCollisions.get_max_avoided_collisions`, `semantic_digital_twin.collision_checking.collision_matrix.MaxAvoidedCollisionsOverride.get_max_avoided_collisions`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:338 (CollisionManager.get_max_avoided_bodies)`

### Class `DefaultMaxAvoidedCollisions`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L278-L285`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L278-L285) | **Bases:** `MaxAvoidedCollisionsRule` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Default implementation of MaxAvoidedCollisionsRule that sets the maximum number of
avoided collisions to 1 for all bodies.

#### `DefaultMaxAvoidedCollisions.get_max_avoided_collisions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L284-L285`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L284-L285) (2 LOC)

```python
def get_max_avoided_collisions(self, body: Body) -> int | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body` — The body for which to get the maximum number of collisions that can be avoided.

**Returns:** `int | None` — The maximum number of collisions that can be avoided for the given body, or None if no rule is defined for it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.MaxAvoidedCollisionsRule.get_max_avoided_collisions`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:338 (CollisionManager.get_max_avoided_bodies)`

### Class `MaxAvoidedCollisionsOverride`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L289-L326`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L289-L326) | **Bases:** `MaxAvoidedCollisionsRule`, `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 8 prod, 9 test

Implementation of MaxAvoidedCollisionsRule that overrides the maximum number of
avoided collisions for specific bodies.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `int` | *(required)* | Maximum number of avoided collisions for the given bodies. |
| `bodies` | `set[Body]` | *(required)* | Bodies for which the maximum number of avoided collisions is overridden. |

#### `MaxAvoidedCollisionsOverride.get_max_avoided_collisions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L305-L308`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L305-L308) (4 LOC)

```python
def get_max_avoided_collisions(self, body: Body) -> int | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body` — The body for which to get the maximum number of collisions that can be avoided.

**Returns:** `int | None` — The maximum number of collisions that can be avoided for the given body, or None if no rule is defined for it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.MaxAvoidedCollisionsRule.get_max_avoided_collisions`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:338 (CollisionManager.get_max_avoided_bodies)`

#### `MaxAvoidedCollisionsOverride.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L310-L317`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L310-L317) (8 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:578 (test_a_consumer_does_not_have_to_be_serializable)`

#### `MaxAvoidedCollisionsOverride._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L320-L326`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py#L320-L326) (7 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `tracker.get`, `from_json`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
