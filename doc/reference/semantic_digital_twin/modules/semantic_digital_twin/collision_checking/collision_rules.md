[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.collision_checking.collision_rules`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py) (992 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 19 classes, 0 top-level functions, 41 total functions/methods (41 active, 0 test-only, 0 unreferenced)

## Overview

Provides concrete `AvoidCollisionRule` and `AllowCollisionRule` implementations (including self-collision, external-collision, adjacent-link, default-state, always-in-collision, and statistically never-in-collision sampling rules) plus `MaxAvoidedCollisionsRule` policies for populating and pruning a `CollisionMatrix`.

> **Module docstring:** The rules that decide which pairs of bodies collision checking avoids or allows to
collide.

## Contents

- **Classes:** [`AvoidCollisionRule`](#class-avoidcollisionrule) (4 methods), [`AllowCollisionRule`](#class-allowcollisionrule) (2 methods), [`AvoidCollisionBetweenGroups`](#class-avoidcollisionbetweengroups) (1 methods), [`AvoidAllCollisions`](#class-avoidallcollisions) (1 methods), [`AvoidExternalCollisions`](#class-avoidexternalcollisions) (4 methods), [`AvoidSelfCollisions`](#class-avoidselfcollisions) (1 methods), [`AllowAllCollisions`](#class-allowallcollisions) (1 methods), [`AllowCollisionForBodies`](#class-allowcollisionforbodies) (1 methods), [`AllowCollisionBetweenGroups`](#class-allowcollisionbetweengroups) (1 methods), [`AllowCollisionForEndEffector`](#class-allowcollisionforendeffector) (1 methods), [`AllowCollisionBetweenEndEffectorsAndHeldBodies`](#class-allowcollisionbetweenendeffectorsandheldbodies) (1 methods), [`AllowNonRobotCollisions`](#class-allownonrobotcollisions) (1 methods), [`AllowSelfCollisions`](#class-allowselfcollisions) (1 methods), [`AllowDefaultInCollision`](#class-allowdefaultincollision) (2 methods), [`AllowAlwaysInCollision`](#class-allowalwaysincollision) (2 methods), [`AllowNeverInCollision`](#class-allowneverincollision) (6 methods), [`AllowCollisionBetweenFingers`](#class-allowcollisionbetweenfingers) (2 methods), [`AllowCollisionForAdjacentPairs`](#class-allowcollisionforadjacentpairs) (2 methods), [`SelfCollisionMatrixRule`](#class-selfcollisionmatrixrule) (7 methods)

## Classes

### Class `AvoidCollisionRule`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L45-L91`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L45-L91) | **Bases:** `CollisionRule`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 0 test

Base class for collision rules that add collision checks to the collision matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `buffer_zone_distance` | `float` | `field(default=0.05)` | Distance defining a buffer zone around the entity. The buffer zone represents a soft boundary where proximity should be monitored but minor violations are acceptable. |
| `violated_distance` | `float` | `field(default=0.0)` | Critical distance threshold that must not be violated. Any proximity below this threshold represents a severe collision risk requiring immediate attention. |
| `added_collision_checks` | `set[CollisionCheck]` | `field(default_factory=set, init=False, compare=False)` | Collision checks computed by the last update of the rule. |

#### `AvoidCollisionRule.applies_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L69-L76`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L69-L76) (8 LOC)

```python
def applies_to(self, body_a: Body, body_b: Body) -> bool
```

**Explanation:** Returns True if the rule configures collision distances for the given body.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`

**Returns:** `bool` — Returns `CollisionCheck(body_a, body_b) in self.added_collision_checks or CollisionCheck(body_b, body_a) in self.added_collision_checks`.

**Implementation Details:**
- Key calls: `CollisionCheck`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:82 (AvoidCollisionRule.buffer_zone_distance_for)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:88 (AvoidCollisionRule.violated_distance_for)`

#### `AvoidCollisionRule.buffer_zone_distance_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L78-L82`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L78-L82) (5 LOC)

```python
def buffer_zone_distance_for(self, body_a: Body, body_b: Body) -> float | None
```

**Explanation:** Returns the configured buffer-zone distance for the body or None if not applicable.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`

**Returns:** `float | None` — Returns `self.buffer_zone_distance if self.applies_to(body_a, body_b) else None`.

**Implementation Details:**
- Key calls: `self.applies_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:352 (CollisionManager.get_buffer_zone_distance)`

#### `AvoidCollisionRule.violated_distance_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L84-L88`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L84-L88) (5 LOC)

```python
def violated_distance_for(self, body_a: Body, body_b: Body) -> float | None
```

**Explanation:** Returns the configured violated distance for the body or None if not applicable.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`

**Returns:** `float | None` — Returns `self.violated_distance if self.applies_to(body_a, body_b) else None`.

**Implementation Details:**
- Key calls: `self.applies_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:366 (CollisionManager.get_violated_distance)`

#### `AvoidCollisionRule.apply_to_collision_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L90-L91`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L90-L91) (2 LOC)

```python
def apply_to_collision_matrix(self, collision_matrix: CollisionMatrix)
```

**Explanation:** Adds all body-pair checks computed in `self.added_collision_checks` into `collision_matrix` via `collision_matrix.add_collision_checks`.

**Inherited Contract (`semantic_digital_twin.collision_checking.collision_matrix.CollisionRule.apply_to_collision_matrix`):** Modifies the collision matrix by adding or removing collision checks.

**Parameters:**
- `collision_matrix`: `CollisionMatrix`

**Implementation Details:**
- Key calls: `collision_matrix.add_collision_checks`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 3, tests: 7)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule.apply_to_collision_matrix`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:622 (_SelfCollisionAvoidanceTask.create_self_collision_matrix)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:890 (SelfCollisionMatrixRule.compute_self_collision_matrix)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:162 (TestCollisionRules.test_AvoidCollisionBetweenGroups)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:220 (TestCollisionRules.test_AllowCollisionBetweenGroups)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:238 (TestCollisionRules.test_AllowNonRobotCollisions)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:277 (TestCollisionRules.test_AvoidExternalCollisions)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:396 (TestCollisionRules.test_AvoidExternalCollisions_with_attached_body)` (+2 more)

### Class `AllowCollisionRule`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L95-L126`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L95-L126) | **Bases:** `CollisionRule`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 16 prod, 2 test

Base class for collision rules that remove collision checks from the collision matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `allowed_collision_pairs` | `set[CollisionCheck]` | `field(default_factory=set, init=False, compare=False)` | Set of collision checks that are allowed to occur. |
| `allowed_collision_bodies` | `set[Body]` | `field(default_factory=set, init=False, compare=False)` | Set of bodies that are allowed to collide. |

#### `AllowCollisionRule.apply_to_collision_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L113-L120`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L113-L120) (8 LOC)

```python
def apply_to_collision_matrix(self, collision_matrix: CollisionMatrix)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule.apply_to_collision_matrix`):** Modifies the collision matrix by adding or removing collision checks.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `collision_matrix`: `CollisionMatrix`

**Implementation Details:**
- Key calls: `collision_matrix.remove_collision_checks`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 3, tests: 4)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule.apply_to_collision_matrix`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:895 (SelfCollisionMatrixRule.compute_self_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:900 (SelfCollisionMatrixRule.compute_self_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:906 (SelfCollisionMatrixRule.compute_self_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:916 (SelfCollisionMatrixRule.compute_self_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:928 (SelfCollisionMatrixRule.compute_self_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:943 (SelfCollisionMatrixRule.compute_self_collision_matrix)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:221 (TestCollisionRules.test_AllowCollisionBetweenGroups)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:255 (TestCollisionRules.test_AllowNonRobotCollisions)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:517 (TestCollisionRules.test_AllowCollisionForAdjacentPairs)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:584 (TestCollisionRules.test_allow_self_collision)`

#### `AllowCollisionRule.update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L122-L126`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L122-L126) (5 LOC)

```python
def update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule.update`):** Updates the collision rule based on the current state of the world, if the world
model has changed.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.allowed_collision_bodies`, `self.allowed_collision_pairs`
- Key calls: `super().update`, `super`, `self.is_up_to_date`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 14)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule.update`
- Overridden by: `semantic_digital_twin.collision_checking.collision_rules.SelfCollisionMatrixRule.update`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:899 (SelfCollisionMatrixRule.compute_self_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:905 (SelfCollisionMatrixRule.compute_self_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:915 (SelfCollisionMatrixRule.compute_self_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:927 (SelfCollisionMatrixRule.compute_self_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:942 (SelfCollisionMatrixRule.compute_self_collision_matrix)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:298 (TestCollisionRules.test_AllowCollisionForEndEffector_with_attached_body)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:310 (TestCollisionRules.test_AllowCollisionForEndEffector_with_attached_body)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:315 (TestCollisionRules.test_a_robot_holding_nothing_has_no_held_body_pairs)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:336 (TestCollisionRules.test_a_held_body_may_touch_the_end_effector_holding_it)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:351 (TestCollisionRules.test_the_fingers_of_a_gripper_may_touch_each_other)` (+9 more)

### Class `AvoidCollisionBetweenGroups`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L130-L153`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L130-L153) | **Bases:** `AvoidCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 37 test

Adds collision checks between all pairs of bodies in the given groups to the collision matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body_group_a` | `list[Body]` | `field(default_factory=list)` | List of bodies that should not collide with bodies in `body_group_b`. |
| `body_group_b` | `list[Body]` | `field(default_factory=list)` | List of bodies that should not collide with bodies in `body_group_a`. |

#### `AvoidCollisionBetweenGroups._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L144-L153`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L144-L153) (10 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.added_collision_checks`
- Key calls: `CollisionCheck.create_and_validate`, `self.added_collision_checks.add`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

### Class `AvoidAllCollisions`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L157-L168`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L157-L168) | **Bases:** `AvoidCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 13 test

Adds collision checks between all body pairs of the world managed by the rule to the collision matrix.

#### `AvoidAllCollisions._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L162-L168`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L162-L168) (7 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.added_collision_checks`
- Key calls: `combinations`, `CollisionCheck.create_for_bodies_with_collision`, `self.added_collision_checks.add`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:576 (TestCollisionRules.test_allow_self_collision)`

### Class `AvoidExternalCollisions`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L172-L244`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L172-L244) | **Bases:** `AvoidCollisionRule`, `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 25 prod, 24 test

Adds collision checks between the bodies managed by the rule and all bodies that do
not belong to the robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | `field(kw_only=True)` | The robot managed by the rule. |
| `body_subset` | `set[Body] \| None` | `field(default=None)` | A subset of bodies managed by the rule.  All of them must belong to `robot`. If None, all robot bodies are used.  Bodies without collision geometry are dropped, since no distance is ever kept to one. |

#### `AvoidExternalCollisions.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L192-L195`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L192-L195) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Filters `self.body_subset` (when provided) to retain only bodies where `body.has_collision()` is `True`, preventing unnecessary geometry checks later.

**Implementation Details:**
- Mutates state: `self.body_subset`
- Key calls: `body.has_collision`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AvoidExternalCollisions._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L197-L213`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L197-L213) (17 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.added_collision_checks`
- Key calls: `CollisionCheck.create_for_bodies_with_collision`, `product`, `CollisionCheck.create_and_validate`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

#### `AvoidExternalCollisions.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L215-L229`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L215-L229) (15 LOC)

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

#### `AvoidExternalCollisions._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L232-L244`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L232-L244) (13 LOC)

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
- Key calls: `cls`, `from_json`, `tracker.get`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `AvoidSelfCollisions`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L248-L264`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L248-L264) | **Bases:** `AvoidCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 17 prod, 11 test

Adds collision checks between all body pairs of the robot managed by the rule.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | `field(kw_only=True)` | The robot managed by the rule. |

#### `AvoidSelfCollisions._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L258-L264`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L258-L264) (7 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.added_collision_checks`
- Key calls: `set`, `CollisionCheck.create_for_bodies_with_collision`, `combinations`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:582 (TestCollisionRules.test_allow_self_collision)`

### Class `AllowAllCollisions`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L268-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L268-L274) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 11 test

Removed all collision checks from the collision matrix.

#### `AllowAllCollisions._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L273-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L273-L274) (2 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.allowed_collision_bodies`
- Key calls: `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

### Class `AllowCollisionForBodies`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L278-L288`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L278-L288) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 1 test

Removes all collision checks that include one of the given bodies from the collision matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `allowed_collision_bodies` | `set[Body]` | `field(default_factory=set)` | The set of bodies for which all collisions should be allowed. |

#### `AllowCollisionForBodies._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L288-L288`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L288-L288) (1 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Parameters:**
- `world`: `World` — The world used for updating.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

### Class `AllowCollisionBetweenGroups`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L292-L315`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L292-L315) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

Allows collision checks between two groups of bodies.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body_group_a` | `list[Body]` | `field(default_factory=list)` | The first group of bodies. |
| `body_group_b` | `list[Body]` | `field(default_factory=list)` | The second group of bodies. |

#### `AllowCollisionBetweenGroups._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L306-L315`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L306-L315) (10 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.allowed_collision_pairs`
- Key calls: `CollisionCheck.create_and_validate`, `self.allowed_collision_pairs.add`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

### Class `AllowCollisionForEndEffector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L319-L335`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L319-L335) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 16 prod, 13 test

Removes all collision checks that include the given end effector, or anything it
holds, from the collision matrix.

The bodies are read from the end effector every time the world model changes, so a
body grasped after this rule was created is freed together with the fingers holding
it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | `field(kw_only=True)` | The end effector that may touch anything. |

#### `AllowCollisionForEndEffector._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L334-L335`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L334-L335) (2 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.allowed_collision_bodies`
- Key calls: `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

### Class `AllowCollisionBetweenEndEffectorsAndHeldBodies`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L339-L360`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L339-L360) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Allows collisions between every body an end effector holds and the bodies of that
end effector, since holding a body means touching it.

The held bodies are read every time the world model changes, so a body grasped
after this rule was created is covered. A held body stays checked against the rest
of the robot.

#### `AllowCollisionBetweenEndEffectorsAndHeldBodies._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L349-L360`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L349-L360) (12 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.allowed_collision_pairs`
- Key calls: `CollisionCheck.create_for_bodies_with_collision`, `world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

### Class `AllowNonRobotCollisions`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L364-L386`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L364-L386) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Allows collision checks between all bodies that do not belong to any robot.

#### `AllowNonRobotCollisions._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L369-L386`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L369-L386) (18 LOC)

```python
def _update(self, world: World)
```

**Explanation:** Disable collision checks between bodies that do not belong to any robot.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Key calls: `combinations`, `self.allowed_collision_pairs.add`, `CollisionCheck.create_for_bodies_with_collision`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:254 (TestCollisionRules.test_AllowNonRobotCollisions)`

### Class `AllowSelfCollisions`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L390-L404`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L390-L404) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 5 test

Allows collision checks between all body pairs of the robot managed by the rule.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | `field(kw_only=True)` | The robot for which self-collisions should be allowed. |

#### `AllowSelfCollisions._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L400-L404`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L400-L404) (5 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.allowed_collision_pairs`
- Key calls: `set`, `CollisionCheck.create_for_bodies_with_collision`, `combinations`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:580 (TestCollisionRules.test_allow_self_collision)`

### Class `AllowDefaultInCollision`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L408-L460`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L408-L460) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Allows collision between robot bodies that are in collision if the robot is in its default state.
The default state is defined as all degrees of freedom being positioned in the center of their limits,
or zero if they have no limits.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | `field(kw_only=True)` | The robot managed by the rule. |
| `bodies` | `list[Body]` | `field(kw_only=True)` | Bodies to check.  .. warning: must be a subset of the robot bodies |
| `collision_threshold` | `float` | `0.0` | The distance used for collision checking to decide if a robot is in collision by default. |

#### `AllowDefaultInCollision._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L429-L448`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L429-L448) (20 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.allowed_collision_pairs`
- Key calls: `world.reset_state_context`, `self.set_robot_to_default_state`, `CollisionMatrix`, `AvoidCollisionBetweenGroups`, `rule.update`, `rule.apply_to_collision_matrix`, `world.collision_manager.collision_detector.check_collisions`, `CollisionCheck`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

#### `AllowDefaultInCollision.set_robot_to_default_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L450-L460`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L450-L460) (11 LOC)

```python
def set_robot_to_default_state(self, world: World)
```

**Explanation:** Sets every hardware-interfaced degree of freedom of `self.robot` to `lower_limit + upper_limit / 2` when position limits exist (or `0` otherwise) and triggers `world.notify_state_change()` so default-pose self-collisions can be sampled.

**Parameters:**
- `world`: `World`

**Implementation Details:**
- Key calls: `world.notify_state_change`, `degree_of_freedom.has_position_limits`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:431 (AllowDefaultInCollision._update)`

### Class `AllowAlwaysInCollision`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L464-L528`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L464-L528) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Allows collision between robot bodies that are in collision always.
This is computed by placing the robot in random states and checking if the robot is in collision in
`almost_percentage` of the cases.
.. note: This rule is expensive and should be used with caution.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | `field(kw_only=True)` | The robot managed by the rule. |
| `collision_checks` | `set[CollisionCheck]` | `field(default_factory=set)` | The collision checks to use for collision checking. Allows you to prefilter the collision checks to perform. |
| `distance_threshold_always` | `float` | `0.005` | The distance used for collision checking to decide if a robot is in collision always. |
| `number_of_tries` | `int` | `200` | The number of tries to perform to determine if the robot is in collision always. |
| `almost_percentage` | `float` | `0.95` | The percentage of tries that must result in collision for the rule to allow collision. |

#### `AllowAlwaysInCollision._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L494-L515`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L494-L515) (22 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Key calls: `world.reset_state_context`, `defaultdict`, `range`, `int`, `self.set_robot_to_rnd_state`, `world.collision_manager.collision_detector.check_collisions`, `CollisionCheck`, `counts.items`, `self.allowed_collision_pairs.add`, `CollisionMatrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

#### `AllowAlwaysInCollision.set_robot_to_rnd_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L517-L528`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L517-L528) (12 LOC)

```python
def set_robot_to_rnd_state(self, world: World)
```

**Explanation:** Randomizes every hardware-interfaced degree of freedom of `self.robot` uniformly within `[lower_limit, upper_limit]` (or `[0, 2*pi]` if unbounded) and calls `world.notify_state_change()` to sample configurations for always-colliding pair detection.

**Parameters:**
- `world`: `World`

**Implementation Details:**
- Key calls: `world.notify_state_change`, `degree_of_freedom.has_position_limits`, `np.random.random`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:502 (AllowAlwaysInCollision._update)`

### Class `AllowNeverInCollision`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L532-L653`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L532-L653) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Allows collision between robot bodies that are never in collision.
This is computed by placing the robot in random states and checking if the distance between any pair is always
above a certain threshold.
.. note: This rule is expensive and should be used with caution.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | `field(kw_only=True)` | The robot managed by the rule. |
| `collision_checks` | `set[CollisionCheck]` | `field(default_factory=set)` | The collision checks to perform. Allows you to prefilter the collision checks to perform. |
| `distance_threshold_max` | `float` | `0.05` | The maximum distance threshold for a pair to be considered as potentially never in collision. |
| `distance_threshold_min` | `float` | `-0.02` | If a pair is below this distance even once, they are not allowed. |
| `distance_threshold_range` | `float` | `0.05` | The range of the distance threshold. |
| `distance_threshold_zero` | `float` | `0.0` | The zero distance threshold. |
| `number_of_tries` | `int` | `10000` | The number of random states to check. |
| `progress_callback` | `Callable[[int, str], None] \| None` | `field(default=None)` | A callback function to report progress. .. note: This callback is optional and can be used to monitor the progress of the collision check. |

#### `AllowNeverInCollision.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L575-L577`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L575-L577) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes `self.progress_callback` to a no-op lambda when `None` is provided so sampling loops can report progress unconditionally.

**Implementation Details:**
- Mutates state: `self.progress_callback`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AllowNeverInCollision._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L579-L602`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L579-L602) (24 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Key calls: `world.reset_state_context`, `defaultdict`, `range`, `int`, `self.set_robot_to_rnd_state`, `world.collision_manager.collision_detector.check_collisions`, `self._update_collision_matrix`, `self.progress_callback`, `self._allow_close_but_never_pairs`, `self._allow_never_pairs` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

#### `AllowNeverInCollision._update_collision_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L604-L618`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L604-L618) (15 LOC)

```python
def _update_collision_matrix(self, closest_points: CollisionCheckingResult, collision_matrix: CollisionMatrix, distance_ranges: dict[CollisionCheck, list[float]])
```

**Explanation:** Records sampled contact distances into `distance_ranges` for each pair in `closest_points.contacts`; whenever a pair's distance falls below `self.distance_threshold_min`, discards it from `collision_matrix.collision_checks`, resets the detector cache, and removes its history from `distance_ranges`.

**Parameters:**
- `closest_points`: `CollisionCheckingResult`
- `collision_matrix`: `CollisionMatrix`
- `distance_ranges`: `dict[CollisionCheck, list[float]]`

**Implementation Details:**
- Key calls: `CollisionCheck`, `contact_keys.add`, `distance_ranges[collision_check].append`, `collision_matrix.collision_checks.discard`, `self.robot._world.collision_manager.collision_detector.reset_cache`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:594 (AllowNeverInCollision._update)`

#### `AllowNeverInCollision._allow_close_but_never_pairs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L620-L632`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L620-L632) (13 LOC)

```python
def _allow_close_but_never_pairs(self, distances_cache: dict[CollisionCheck, list[float]])
```

**Explanation:** Computes the sample mean and standard deviation for each tracked pair in `distances_cache` and marks pairs as allowed (`self.allowed_collision_pairs.add(key)`) when `mean - 3*std > distance_threshold_zero` or `mean + 3*std < distance_threshold_range` (99.7% confidence they never transition into collision), removing them from the cache.

**Parameters:**
- `distances_cache`: `dict[CollisionCheck, list[float]]`

**Implementation Details:**
- Key calls: `list`, `distances_cache.items`, `np.mean`, `np.std`, `self.allowed_collision_pairs.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:601 (AllowNeverInCollision._update)`

#### `AllowNeverInCollision._allow_never_pairs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L634-L640`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L634-L640) (7 LOC)

```python
def _allow_never_pairs(self, collision_matrix: CollisionMatrix, distances_cache: dict[CollisionCheck, list[float]])
```

**Explanation:** Computes the set difference between remaining checks in `collision_matrix.collision_checks` and pairs ever observed in `distances_cache`, adding all never-approached pairs to `self.allowed_collision_pairs`.

**Parameters:**
- `collision_matrix`: `CollisionMatrix`
- `distances_cache`: `dict[CollisionCheck, list[float]]`

**Implementation Details:**
- Key calls: `self.allowed_collision_pairs.update`, `set`, `distances_cache.keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:602 (AllowNeverInCollision._update)`

#### `AllowNeverInCollision.set_robot_to_rnd_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L642-L653`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L642-L653) (12 LOC)

```python
def set_robot_to_rnd_state(self, world: World)
```

**Explanation:** Samples a uniform random joint configuration across every hardware-interfaced degree of freedom of `self.robot` (bounded by `[lower_limit, upper_limit]` or `[0, 2*pi]` when unbounded) and calls `world.notify_state_change()` to probe potential self-collisions.

**Parameters:**
- `world`: `World`

**Implementation Details:**
- Key calls: `world.notify_state_change`, `degree_of_freedom.has_position_limits`, `np.random.random`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:588 (AllowNeverInCollision._update)`

### Class `AllowCollisionBetweenFingers`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L657-L693`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L657-L693) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Allows collisions between the fingers of every gripper of a robot, which touch each
other whenever the gripper closes on nothing.

Sampling configurations cannot find these pairs: the fingers touch only near the
closed state, so they are neither always, never, nor by default in collision.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | `field(kw_only=True)` | The robot whose grippers' fingers may touch. |

#### `AllowCollisionBetweenFingers._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L671-L682`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L671-L682) (12 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Mutates state: `self.allowed_collision_pairs`
- Key calls: `CollisionCheck.create_for_bodies_with_collision`, `isinstance`, `combinations`, `self._finger_bodies`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

#### `AllowCollisionBetweenFingers._finger_bodies`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L685-L693`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L685-L693) (9 LOC)

```python
@staticmethod
def _finger_bodies(*, finger: RobotKinematicChain) -> list[Body]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `finger`: `RobotKinematicChain` — A finger of a gripper.

**Returns:** `list[Body]` — Its bodies with collision geometry, without the one it is mounted on, which every finger of the gripper shares.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:681 (AllowCollisionBetweenFingers._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:680 (AllowCollisionBetweenFingers._update)`

### Class `AllowCollisionForAdjacentPairs`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L697-L738`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L697-L738) | **Bases:** `AllowCollisionRule` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 4 test

Allow collision between body pairs of the whole world model that are connected by a chain that has no controllable connection.
Adjacent bodies in the kinematic chain that are not separated by a controlled joint are allowed to collide.

#### `AllowCollisionForAdjacentPairs._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L703-L721`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L703-L721) (19 LOC)

```python
def _update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`):** Specific update logic for the collision rule.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world used for updating.

**Implementation Details:**
- Key calls: `self.allowed_collision_pairs.add`, `CollisionCheck.create_for_bodies_with_collision`, `set`, `bodies_by_highest_uncontrolled_ancestor.values`, `combinations`, `bodies_by_highest_uncontrolled_ancestor[self._highest_ancestor_reached_without_controlled_connection(body)].append`, `self._highest_ancestor_reached_without_controlled_connection`, `defaultdict`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

#### `AllowCollisionForAdjacentPairs._highest_ancestor_reached_without_controlled_connection`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L724-L738`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L724-L738) (15 LOC)

```python
@staticmethod
def _highest_ancestor_reached_without_controlled_connection(body: Body) -> KinematicStructureEntity
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body` — The body to start from.

**Returns:** `KinematicStructureEntity` — The highest ancestor of `body`, or `body` itself, that no controlled connection separates from `body`. Two bodies are connected by a chain without a controlled connection exactly if they share this ancestor.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:708 (AllowCollisionForAdjacentPairs._update)`

### Class `SelfCollisionMatrixRule`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L742-L992`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L742-L992) | **Bases:** `AllowCollisionRule`, `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 20 prod, 3 test

Used to load and manage collision matrices, often represented as SRDF files.
Allows specifying which body pairs or bodies are exempt from collision checking.
Has functionality to safe this matrix to an SRDF file.
`compute_self_collision_matrix` can be used to compute a self-collision matrix for a given robot.
.. note: use from_collision_srdf to load a collision matrix from an SRDF file, unless you want to compute and safe it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `SRDF_DISABLE_ALL_COLLISIONS` | `ClassVar[str]` | `'disable_all_collisions'` |  |
| `SRDF_DISABLE_SELF_COLLISION` | `ClassVar[str]` | `'disable_self_collision'` |  |
| `SRDF_MOVEIT_DISABLE_COLLISIONS` | `ClassVar[str]` | `'disable_collisions'` |  |
| `allowed_collision_pairs` | `set[CollisionCheck]` | `field(default_factory=set)` | Set of collision checks that are allowed to occur. This is redeclared from super to set init=True |
| `allowed_collision_bodies` | `set[Body]` | `field(default_factory=set)` | Set of bodies that are allowed to collide. This is redeclared from super to set init=True |

#### `SelfCollisionMatrixRule.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L766-L770`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L766-L770) (5 LOC)

```python
def update(self, world: World)
```

**Explanation:** Updates the rule based on the current world state.

**Parameters:**
- `world`: `World` — The world used for updating

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_rules.AllowCollisionRule.update, semantic_digital_twin.collision_checking.collision_matrix.CollisionRule.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_rules.AllowCollisionRule.update`, `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule.update`

#### `SelfCollisionMatrixRule._update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L772-L776`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L772-L776) (5 LOC)

```python
def _update(self, world: World)
```

**Explanation:** Internal update method.

**Parameters:**
- `world`: `World` — The world used for updating.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_matrix.CollisionRule._update`

#### `SelfCollisionMatrixRule.from_collision_srdf`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L779-L827`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L779-L827) (49 LOC)

```python
@classmethod
def from_collision_srdf(cls, file_path: str, world: World) -> Self
```

**Explanation:** Parses an SRDF XML file at `file_path` using `lxml.etree` to populate a `SelfCollisionMatrixRule` bound to `world`. Links under `disable_all_collisions` are added to `allowed_collision_bodies`, while `disable_collisions` and `disable_self_collision` pairs whose both bodies exist and have collision geometry (and are distinct) are added to `allowed_collision_pairs`.

**Contract (Docstring):** Creates a CollisionConfig instance from an SRDF file.

Parse an SRDF file to configure disabled collision pairs or bodies for a given world.
Process SRDF elements like `disable_collisions`, `disable_self_collision`,
or `disable_all_collisions` to update collision configuration
by referencing bodies in the provided `world`.

**Parameters:**
- `file_path`: `str` — The path to the SRDF file used for collision configuration.
- `world`: `World`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.allowed_collision_pairs.add`, `CollisionCheck.create_for_bodies_with_collision`, `(body_a := world.get_body_by_name(child.attrib['link1'])).has_collision`, `world.get_body_by_name`, `(body_b := world.get_body_by_name(child.attrib['link2'])).has_collision`, `self.allowed_collision_bodies.add`, `hasattr`, `srdf.getroot`, `etree.parse`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 8, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:185 (SelfCollisionMatrixInterface.load_srdf)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:476 (DAiSy._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:779 (Garmi._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:639 (HSRB._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:742 (PR2._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:529 (Stretch._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:624 (Tiago._setup_collision_rules)` (+2 more)

#### `SelfCollisionMatrixRule.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L829-L836`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L829-L836) (8 LOC)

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

#### `SelfCollisionMatrixRule._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L839-L849`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L839-L849) (11 LOC)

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
- Mutates state: `self.allowed_collision_bodies`, `self.allowed_collision_pairs`
- Key calls: `set`, `from_json`, `cls`, `tracker.get`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `SelfCollisionMatrixRule.compute_self_collision_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L851-L951`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L851-L951) (101 LOC)

```python
def compute_self_collision_matrix(self, robot: AbstractRobot, distance_threshold_zero: float=0.0, distance_threshold_always: float=0.005, distance_threshold_never_max: float=0.05, distance_threshold_never_min: float=-0.02, distance_threshold_never_range: float=0.05, distance_threshold_never_zero: float=0.0, number_of_tries_always: int=200, almost_percentage: float=0.95, number_of_tries_never: int=10000, progress_callback: Callable[[int, str], None] | None=None)
```

**Explanation:** Systematically builds a robot's allowed self-collision matrix with a fixed RNG seed (`1337`) by generating all self-collision pairs via `AvoidSelfCollisions` and sequentially pruning `AllowCollisionForBodies`, `AllowCollisionForAdjacentPairs`, `AllowCollisionBetweenFingers`, `AllowDefaultInCollision`, `AllowAlwaysInCollision`, and `AllowNeverInCollision`. Aggregates all discovered allowed pairs into `self.allowed_collision_pairs` and removes any pair referencing an already-disabled body in `allowed_collision_bodies`.

**Contract (Docstring):** Computes a self-collision matrix for the given robot by applying various rules.

This method systematically identifies body pairs that should be allowed to collide by
checking for adjacent links, the fingers of a gripper, default collisions,
always-in-collision pairs, and never-in-collision pairs.

**Parameters:**
- `robot`: `AbstractRobot` — The robot for which to compute the matrix.
- `distance_threshold_zero`: `float` = `0.0` — Threshold for default collision check.
- `distance_threshold_always`: `float` = `0.005` — Threshold for always-in-collision check.
- `distance_threshold_never_max`: `float` = `0.05` — Maximum threshold for never-in-collision check.
- `distance_threshold_never_min`: `float` = `-0.02` — Minimum threshold for never-in-collision check.
- `distance_threshold_never_range`: `float` = `0.05` — Range threshold for never-in-collision check.
- `distance_threshold_never_zero`: `float` = `0.0` — Zero threshold for never-in-collision check.
- `number_of_tries_always`: `int` = `200` — Number of random states to check for always-in-collision.
- `almost_percentage`: `float` = `0.95` — Percentage for always-in-collision rule.
- `number_of_tries_never`: `int` = `10000` — Number of random states to check for never-in-collision.
- `progress_callback`: `Callable[[int, str], None] | None` = `None` — Callback for progress updates.

**Implementation Details:**
- Mutates state: `self.allowed_collision_pairs`
- Key calls: `self.allowed_collision_pairs.update`, `rule.apply_to_collision_matrix`, `rule.update`, `AllowNeverInCollision`, `AllowAlwaysInCollision`, `AllowDefaultInCollision`, `AllowCollisionBetweenFingers`, `AllowCollisionForAdjacentPairs`, `AllowCollisionForBodies`, `AvoidSelfCollisions` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:173 (SelfCollisionMatrixInterface.compute_self_collision_matrix)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:458 (TestCollisionRules.test_compute_self_collision_matrix)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:466 (TestCollisionRules.test_compute_self_collision_matrix)`

#### `SelfCollisionMatrixRule.save_self_collision_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:L953-L992`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py#L953-L992) (40 LOC)

```python
def save_self_collision_matrix(self, robot_name: str, file_name: str)
```

**Explanation:** Serializes `self.allowed_collision_bodies` and `self.allowed_collision_pairs` into a pretty-printed SRDF XML file at `file_name` under a `<robot name="...">` root element, emitting deterministically sorted `disable_all_collisions` and `disable_self_collision` tags.

**Contract (Docstring):** Saves the current self-collision matrix to an SRDF file.

**Parameters:**
- `robot_name`: `str` — The name of the robot.
- `file_name`: `str` — The path to the file where the matrix should be saved.

**Implementation Details:**
- Key calls: `tree.write`, `etree.ElementTree`, `sorted`, `etree.SubElement`, `child.set`, `root.set`, `etree.Element`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:197 (SelfCollisionMatrixInterface.safe_srdf)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:462 (TestCollisionRules.test_compute_self_collision_matrix)`
