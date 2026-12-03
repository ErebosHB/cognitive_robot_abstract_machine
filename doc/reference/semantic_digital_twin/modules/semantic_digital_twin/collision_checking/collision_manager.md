[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.collision_checking.collision_manager`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py) (400 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 28 total functions/methods (27 active, 0 test-only, 1 unreferenced)

## Overview

Implements `CollisionManager` (a `ModelChangeCallback` and JSON-serializable manager) and `CollisionConsumer` to orchestrate default, temporary, ignore, and max-avoided-bodies collision rules, build buffered `CollisionMatrix` snapshots, execute `CollisionDetector.check_collisions`, and notify downstream consumers such as QP motion controllers.

## Contents

- **Classes:** [`CollisionConsumer`](#class-collisionconsumer) (3 methods), [`CollisionManager`](#class-collisionmanager) (25 methods)

## Classes

### Class `CollisionConsumer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L43-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L43-L77) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 4 test

Interface for classes that want to be notified about changes in the collision matrix
or when collision checking is performed.

These classes are used for postprocessing collision checking results for specific
purposes, like external/self collision avoidance tasks in giskard.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collision_manager` | `CollisionManager` | `field(init=False)` | Backreference to the collision manager that owns this consumer. |

#### `CollisionConsumer.on_compute_collisions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L58-L63`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L58-L63) (6 LOC)

```python
@abstractmethod
def on_compute_collisions(self, collision_results: CollisionCheckingResult)
```

**Explanation:** Called when collision checking is finished.

**Parameters:**
- `collision_results`: `CollisionCheckingResult`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.visualization.collision_viz_marker.CollisionVisualizationMarkerPublisher.on_compute_collisions`, `semantic_digital_twin.collision_checking.collision_variable_managers.ExternalCollisionVariableManager.on_compute_collisions`, `semantic_digital_twin.collision_checking.collision_variable_managers.SelfCollisionVariableManager.on_compute_collisions`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:327 (CollisionManager.compute_collisions)`

#### `CollisionConsumer.on_world_model_update`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L66-L71`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L66-L71) (6 LOC)

```python
@abstractmethod
def on_world_model_update(self, world: World)
```

**Explanation:** Called when the world model changes.

**Parameters:**
- `world`: `World` — Reference to the updated world.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.visualization.collision_viz_marker.CollisionVisualizationMarkerPublisher.on_world_model_update`, `semantic_digital_twin.collision_checking.collision_groups.CollisionGroupConsumer.on_world_model_update`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:281 (CollisionManager.add_collision_consumer)`

#### `CollisionConsumer.on_collision_matrix_update`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L74-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L74-L77) (4 LOC)

```python
@abstractmethod
def on_collision_matrix_update(self)
```

**Explanation:** Called when the collision matrix is updated.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.visualization.collision_viz_marker.CollisionVisualizationMarkerPublisher.on_collision_matrix_update`, `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.on_collision_matrix_update`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:301 (CollisionManager.update_collision_matrix)`

### Class `CollisionManager`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L81-L400`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L81-L400) | **Bases:** `ModelChangeCallback` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 8 prod, 3 test

This class is intended as the primary interface for collision checking.

It manages collision rules, owns the collision checker, and manages collision consumers using
an observer pattern. This class is a world model callback and will update the
collision detector's scene and collision matrix on world model changes.

Collision matrices are updated using rules in the following order:
1. apply default rules
2. apply temporary rules
3. apply ignore-collision rules
    this is usually allow collisions, like the self collision matrix
Within these lists, rules that are later in the list overwrite rules that are earlier in the list.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collision_detector` | `CollisionDetector` | `field(kw_only=True)` | The collision detector implementation used for computing closest points between bodies. |
| `collision_matrix` | `CollisionMatrix` | `field(init=False, repr=False)` | The collision matrix describing for which body pairs the collision detector should check for closest points. |
| `default_rules` | `list[CollisionRule]` | `field(default_factory=list)` | Rules that are applied to the collision matrix before temporary rules.  They are intended for the most general rules, like default distance thresholds. Any other rules will overwrite these. .. note: These rules ARE synced with other worlds. |
| `temporary_rules` | `list[CollisionRule]` | `field(default_factory=list)` | Rules that are applied to the collision matrix after default rules.  These are intended for task specific rules. .. note: These rules are NOT synced with other worlds. |
| `ignore_collision_rules` | `list[AllowCollisionRule]` | `field(default_factory=lambda: [AllowCollisionForAdjacentPairs(), AllowNonRobotCollisions(), AllowCollisionBetweenEndEffectorsAndHeldBodies()])` | Rules that are applied to the collision matrix to ignore collisions.  The permanently allow collisions and cannot be overwritten by other rules.  By default we allow collisions between non-robot bodies, between adjacent bodies, and between end effectors and the bodies they hold.  .. note: This is only meant for collision that should NEVER be checked.     Allow collision rules can also be added to default or temporary rules if needed. .. note: These rules ARE synced with other worlds. |
| `max_avoided_bodies_rules` | `list[MaxAvoidedCollisionsRule]` | `field(default_factory=lambda: [DefaultMaxAvoidedCollisions()])` | Rules that determine the maximum number of collisions considered for avoidance tasks between two bodies. |
| `collision_consumers` | `list[CollisionConsumer]` | `field(default_factory=list, metadata=JSONMetadata(serialize=False).as_dict())` | Objects that are notified about changes in the collision matrix. |

#### `CollisionManager.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L160-L162`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L160-L162) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Registers the `CollisionManager` as a `ModelChangeCallback` via `super().__post_init__()` and immediately calls `self.on_model_change()` to initialize all attached collision consumers.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.on_model_change`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `CollisionManager.on_model_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L164-L168`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L164-L168) (5 LOC)

```python
def on_model_change(self, **kwargs)
```

**Explanation:** Callback invoked when the world model changes; exits early if the world is empty, otherwise notifies every consumer in `self.collision_consumers` by calling `consumer.on_world_model_update(self._world)`.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Key calls: `consumer.on_world_model_update`, `self._world.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:162 (CollisionManager.__post_init__)`

#### `CollisionManager.has_consumers`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L170-L171`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L170-L171) (2 LOC)

```python
def has_consumers(self) -> bool
```

**Explanation:** Returns `True` when at least one `CollisionConsumer` is registered in `self.collision_consumers`. Currently unreferenced in production or test code.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionManager.add_default_rule`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L174-L175`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L174-L175) (2 LOC)

```python
@synchronized_attribute_modification
def add_default_rule(self, rule: CollisionRule)
```

**Explanation:** Appends a single persistent `CollisionRule` to `self.default_rules`, which is applied whenever the collision matrix is rebuilt.

**Parameters:**
- `rule`: `CollisionRule`

**Implementation Details:**
- Key calls: `self.default_rules.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 10)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:782 (Garmi._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:787 (Garmi._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:797 (Garmi._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:641 (HSRB._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:647 (HSRB._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:657 (HSRB._setup_collision_rules)` (+1 more)
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:104 (TestCollisionRules.test_get_distances)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:97 (TestCollisionRules.test_get_distances)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:91 (TestCollisionRules.test_get_distances)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:1019 (TestOverlappingCollisionRules.test_temporary_rule_overrides_the_distance_of_a_default_rule)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:1069 (TestOverlappingCollisionRules.test_matrix_distances_agree_with_the_distance_lookup)` (+5 more)

#### `CollisionManager.extend_default_rules`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L178-L179`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L178-L179) (2 LOC)

```python
@synchronized_attribute_modification
def extend_default_rules(self, rules: list[CollisionRule])
```

**Explanation:** Appends multiple persistent `CollisionRule` instances to `self.default_rules` in order for subsequent collision-matrix builds.

**Parameters:**
- `rules`: `list[CollisionRule]`

**Implementation Details:**
- Key calls: `self.default_rules.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:485 (DAiSy._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:745 (PR2._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:626 (Tiago._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:1225 (TiagoMujoco._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:524 (Tracy._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/unitree_g1.py:526 (UnitreeG1._setup_collision_rules)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:1049 (TestOverlappingCollisionRules.test_specific_default_rule_overrides_an_earlier_general_one)`

#### `CollisionManager.add_ignore_collision_rule`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L182-L183`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L182-L183) (2 LOC)

```python
@synchronized_attribute_modification
def add_ignore_collision_rule(self, rule: AllowCollisionRule)
```

**Explanation:** Registers an `AllowCollisionRule` in `self.ignore_collision_rules` so specified body pairs are permanently excluded from collision checking regardless of default or temporary avoid rules.

**Parameters:**
- `rule`: `AllowCollisionRule`

**Implementation Details:**
- Key calls: `self.ignore_collision_rules.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:475 (DAiSy._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:778 (Garmi._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:638 (HSRB._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:741 (PR2._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:528 (Stretch._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:623 (Tiago._setup_collision_rules)` (+2 more)
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:1255 (TestRolledBackCollisionRules.test_rollback_removes_a_rule_the_matrix_was_computed_with)`

#### `CollisionManager.add_temporary_rule`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L185-L189`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L185-L189) (5 LOC)

```python
def add_temporary_rule(self, rule: CollisionRule)
```

**Explanation:** Adds a rule to the temporary collision rules.

**Parameters:**
- `rule`: `CollisionRule`

**Implementation Details:**
- Key calls: `self.temporary_rules.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:88 (robot_in_collision)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:87 (robot_in_collision)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:81 (robot_in_collision)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:490 (test_update_collision_matrix_later)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1884 (test_building_a_rules_node_keeps_the_temporary_rules_in_force)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1943 (test_the_rules_of_a_rules_node_are_out_of_force_once_it_ended)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:126 (TestCollisionRules.test_get_distances)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:1023 (TestOverlappingCollisionRules.test_temporary_rule_overrides_the_distance_of_a_default_rule)` (+2 more)

#### `CollisionManager.extend_temporary_rule`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L191-L195`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L191-L195) (5 LOC)

```python
def extend_temporary_rule(self, rules: list[CollisionRule])
```

**Explanation:** Appends a list of task-scoped `CollisionRule` objects to `self.temporary_rules` without immediately rebuilding the collision matrix. Used cross-package by motion planners and monitors prior to calling `update_collision_matrix`.

**Contract (Docstring):** Adds a list rule to the temporary collision rules.

**Parameters:**
- `rules`: `list[CollisionRule]`

**Implementation Details:**
- Key calls: `self.temporary_rules.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 10)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:561 (SetInitialTemporaryCollisionRules.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:568 (SetInitialTemporaryCollisionRules.build_artifacts)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:342 (test_robot_is_in_collision_reports_a_contact_of_its_own)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:370 (test_robot_is_not_in_collision_while_it_keeps_its_distance)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:403 (test_robot_is_not_in_collision_exactly_at_the_violated_distance)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:420 (test_robot_is_not_in_collision_exactly_at_the_violated_distance)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:441 (test_robot_is_not_in_collision_when_nothing_is_checked)` (+5 more)

#### `CollisionManager.clear_temporary_rules`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L197-L201`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L197-L201) (5 LOC)

```python
def clear_temporary_rules(self)
```

**Explanation:** Empties `self.temporary_rules` in place to reset task-specific collision overrides before starting a new motion goal or plan step.

**Contract (Docstring):** Call this before starting a new task.

**Implementation Details:**
- Key calls: `self.temporary_rules.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:560 (SetInitialTemporaryCollisionRules.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:567 (SetInitialTemporaryCollisionRules.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:80 (robot_in_collision)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:489 (test_update_collision_matrix_later)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:419 (test_robot_is_not_in_collision_exactly_at_the_violated_distance)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:503 (test_robot_is_not_within_a_buffer_zone_exactly_at_its_distance)`

#### `CollisionManager.put_temporary_rules_in_force`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L203-L219`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L203-L219) (17 LOC)

```python
def put_temporary_rules_in_force(self, rules: list[CollisionRule]) -> None
```

**Explanation:** Activates `rules` by appending them to `self.temporary_rules` and rebuilding the matrix via `update_collision_matrix()`. Before mutating state, verifies commutativity against already-active temporary rules by comparing `_checked_distances` under both orderings, raising `TemporaryCollisionRulesDependOnOrder` if the resulting checked distances would differ.

**Contract (Docstring):** Add `rules` to the temporary rules and update the collision matrix.

**Parameters:**
- `rules`: `list[CollisionRule]` — The rules to apply after the temporary rules already in force.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.update_collision_matrix`, `self.temporary_rules.extend`, `self._checked_distances`, `TemporaryCollisionRulesDependOnOrder`, `list`
- Raises: `TemporaryCollisionRulesDependOnOrder` (If applying `rules` before the temporary rules already in force would give another collision matrix.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:191 (Action.on_start)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:531 (UpdateTemporaryCollisionRules.on_start)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:271 (_closest_contact_with)`

#### `CollisionManager.take_temporary_rules_out_of_force`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L221-L233`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L221-L233) (13 LOC)

```python
def take_temporary_rules_out_of_force(self, rules: list[CollisionRule]) -> None
```

**Explanation:** Removes the exact rule instances in `rules` from `self.temporary_rules` using object-identity comparison (`is`), skipping any that are not currently active, and immediately rebuilds the collision matrix via `update_collision_matrix()`.

**Contract (Docstring):** Remove exactly the rule objects in `rules` from the temporary rules and update
the collision matrix.

**Parameters:**
- `rules`: `list[CollisionRule]` — The rules to remove; rules that are not in force are skipped.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.update_collision_matrix`, `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:217 (Action._take_temporary_collision_rules_out_of_force)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:536 (UpdateTemporaryCollisionRules.on_end)`

#### `CollisionManager._checked_distances`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L235-L246`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L235-L246) (12 LOC)

```python
def _checked_distances(self, temporary_rules: list[CollisionRule]) -> dict[tuple[Body, Body], float | None]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `temporary_rules`: `list[CollisionRule]` — The temporary rules to apply, in this order.

**Returns:** `dict[tuple[Body, Body], float | None]` — The distance every body pair would be checked at with `temporary_rules` in force.

**Implementation Details:**
- Key calls: `check.bodies`, `self._collision_matrix_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:213 (CollisionManager.put_temporary_rules_in_force)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:212 (CollisionManager.put_temporary_rules_in_force)`

#### `CollisionManager._collision_matrix_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L248-L264`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L248-L264) (17 LOC)

```python
def _collision_matrix_of(self, temporary_rules: list[CollisionRule]) -> CollisionMatrix
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `temporary_rules`: `list[CollisionRule]` — The temporary rules to apply, in this order.

**Returns:** `CollisionMatrix` — The collision matrix of the default rules, `temporary_rules` and the ignore-collision rules, without a buffer.

**Implementation Details:**
- Key calls: `rule.update`, `rule.apply_to_collision_matrix`, `CollisionMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:245 (CollisionManager._checked_distances)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:299 (CollisionManager.update_collision_matrix)`

#### `CollisionManager.extend_max_avoided_bodies_rules`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L267-L268`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L267-L268) (2 LOC)

```python
@synchronized_attribute_modification
def extend_max_avoided_bodies_rules(self, rules: list[MaxAvoidedCollisionsRule])
```

**Explanation:** Appends `MaxAvoidedCollisionsRule` entries to `self.max_avoided_bodies_rules` to configure per-body caps on simultaneously tracked collision constraints.

**Parameters:**
- `rules`: `list[MaxAvoidedCollisionsRule]`

**Implementation Details:**
- Key calls: `self.max_avoided_bodies_rules.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:781 (PR2._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/unitree_g1.py:539 (UnitreeG1._setup_collision_rules)`

#### `CollisionManager.add_collision_consumer`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L270-L281`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L270-L281) (12 LOC)

```python
def add_collision_consumer(self, consumer: CollisionConsumer)
```

**Explanation:** Appends `consumer` to `self.collision_consumers`, sets its back-reference `consumer.collision_manager = self`, and immediately invokes `consumer.on_world_model_update(self._world)` so the consumer synchronizes with the current kinematic structure.

**Contract (Docstring):** Adds a collision consumer to the list of consumers.

It will be notified when:
- when the collision matrix is updated
- with the world, when its model updates
- with the results of `compute_collisions` when it is called.

**Parameters:**
- `consumer`: `CollisionConsumer`

**Implementation Details:**
- Key calls: `consumer.on_world_model_update`, `self.collision_consumers.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/context.py:59 (MotionControlContext.get_or_create_self_collision_manager)`, `giskardpy/src/giskardpy/motion_statechart/context.py:76 (MotionControlContext.get_or_create_external_collision_manager)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:199 (CollisionVisualizationMarkerPublisher.__post_init__)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1504 (_run_and_count_collision_checks)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:65 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:168 (TestSelfCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:259 (TestSelfCollisionExpressionManager.test_reset)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:576 (test_a_consumer_does_not_have_to_be_serializable)` (+1 more)

#### `CollisionManager.remove_collision_consumer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L283-L287`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L283-L287) (5 LOC)

```python
def remove_collision_consumer(self, consumer: CollisionConsumer)
```

**Explanation:** Removes a collision consumer from the list of consumers.

**Parameters:**
- `consumer`: `CollisionConsumer`

**Implementation Details:**
- Key calls: `self.collision_consumers.remove`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:208 (CollisionVisualizationMarkerPublisher.stop)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1507 (_run_and_count_collision_checks)`

#### `CollisionManager.update_collision_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L289-L304`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L289-L304) (16 LOC)

```python
def update_collision_matrix(self, buffer: float=0.05)
```

**Explanation:** Rebuilds `self.collision_matrix` from default, temporary, and ignore rules via `_collision_matrix_of(self.temporary_rules)`, notifies every registered consumer via `on_collision_matrix_update()`, optionally expands all check thresholds by `buffer` (default `0.05` m) via `apply_buffer`, and clears memoization caches on `self`. Kept separate from `compute_collisions` so hot control loops avoid matrix reconstruction.

**Contract (Docstring):** Creates a new collision matrix based on the current rules and applies it to the
collision detector.

> **Note:** This method is not called in `compute_collisions` because it is potentially expensive
    and you quite often want to compute collisions without updating the collision matrix.

**Parameters:**
- `buffer`: `float` = `0.05` — A buffer is added to the collision matrix distance thresholds. This is useful when you want to react to collisions before they go below the threshold.

**Implementation Details:**
- Mutates state: `self.collision_matrix`
- Key calls: `clear_memoization_cache`, `self.collision_matrix.apply_buffer`, `consumer.on_collision_matrix_update`, `self._collision_matrix_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 3, dynamic: 0, tests: 24)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:101 (MotionControl.after_compile)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:562 (SetInitialTemporaryCollisionRules.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:571 (SetInitialTemporaryCollisionRules.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:219 (CollisionManager.put_temporary_rules_in_force)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:233 (CollisionManager.take_temporary_rules_out_of_force)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:93 (robot_in_collision)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:491 (test_update_collision_matrix_later)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:69 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:176 (TestSelfCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:352 (test_robot_is_in_collision_reports_a_contact_of_its_own)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:380 (test_robot_is_not_in_collision_while_it_keeps_its_distance)` (+19 more)

#### `CollisionManager.set_collision_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L306-L314`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L306-L314) (9 LOC)

```python
def set_collision_matrix(self, collision_matrix: CollisionMatrix)
```

**Explanation:** Directly assigns a precomputed `CollisionMatrix` to `self.collision_matrix` and invalidates memoization caches via `clear_memoization_cache(self)`. Used cross-package when callers manage custom matrices externally.

**Contract (Docstring):** Sets the collision matrix directly and clears caches.

.. warning: if the collision matrix was computed with a different world model version, you may get unexpected results.

**Parameters:**
- `collision_matrix`: `CollisionMatrix` — New collision matrix.

**Implementation Details:**
- Mutates state: `self.collision_matrix`
- Key calls: `clear_memoization_cache`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:577 (SetInitialTemporaryCollisionRules.on_start)`

#### `CollisionManager.compute_collisions`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L316-L328`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L316-L328) (13 LOC)

```python
def compute_collisions(self) -> CollisionCheckingResult
```

**Explanation:** Executes `self.collision_detector.check_collisions(self.collision_matrix)` against the current world state, broadcasts the resulting `CollisionCheckingResult` to every consumer via `consumer.on_compute_collisions`, and returns the result.

**Contract (Docstring):** Computes collisions based on the current collision matrix.

> **Note:** You may want to call `update_collision_matrix` before calling this method if rules or the world model have changed.

**Returns:** `CollisionCheckingResult` — Result of the collision checking.

**Implementation Details:**
- Key calls: `consumer.on_compute_collisions`, `self.collision_detector.check_collisions`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 28)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:109 (MotionControl.before_tick)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:95 (robot_in_collision)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1299 (AbstractRobot.is_in_collision)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1314 (AbstractRobot.is_within_an_external_buffer_zone)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:190 (test_external_collision_avoidance)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:420 (test_external_collision_avoidance_with_weight_above_ca)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:492 (test_update_collision_matrix_later)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:692 (test_self_collision_avoidance)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1380 (test_scaled_buffer_zone_lets_the_bot_come_closer_to_an_obstacle_at_its_goal)` (+23 more)

#### `CollisionManager.get_max_avoided_bodies`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L330-L341`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L330-L341) (12 LOC)

```python
def get_max_avoided_bodies(self, body: Body) -> int
```

**Explanation:** Iterates through `self.max_avoided_bodies_rules` in reverse (last-added wins) and returns the first non-`None` integer limit from `rule.get_max_avoided_collisions(body)`, raising `Exception` if no rule matches `body`. Used cross-package by QP collision-avoidance task builders.

**Contract (Docstring):** Returns the maximum number of collisions `body` should avoid.

**Parameters:**
- `body`: `Body` — The body to check.

**Returns:** `int` — Maximum number of collisions that are allowed between two bodies.

**Implementation Details:**
- Key calls: `Exception`, `reversed`, `rule.get_max_avoided_collisions`
- Raises: `Exception`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 1, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:387 (_ExternalCollisionAvoidanceTask._groups_avoiding_external_collisions)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:85 (CollisionGroup.get_max_avoided_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:88 (CollisionGroup.get_max_avoided_bodies)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:429 (TestCollisionRules.test_pr2_collision_config)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:435 (TestCollisionRules.test_pr2_collision_config)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:441 (TestCollisionRules.test_pr2_collision_config)`

#### `CollisionManager.get_buffer_zone_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L344-L355`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L344-L355) (12 LOC)

```python
@memoize
def get_buffer_zone_distance(self, body_a: Body, body_b: Body) -> float
```

**Explanation:** Returns the buffer-zone distance for the body pair by scanning rules from
highest to lowest priority.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`

**Returns:** `float` — Returns `value`.

**Implementation Details:**
- Key calls: `ValueError`, `reversed`, `isinstance`, `rule.buffer_zone_distance_for`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:240 (CollisionVisualizationMarkerPublisher._classify_proximity)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:304 (ExternalCollisionVariableManager.on_compute_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:559 (SelfCollisionVariableManager.on_compute_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1313 (AbstractRobot.is_within_an_external_buffer_zone)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:114 (TestCollisionRules.test_get_distances)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:118 (TestCollisionRules.test_get_distances)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:128 (TestCollisionRules.test_get_distances)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:142 (TestCollisionRules.test_get_distances_no_rule)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:202 (TestCollisionRules.test_AvoidCollisionBetweenGroups2)` (+2 more)

#### `CollisionManager.get_violated_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L358-L369`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L358-L369) (12 LOC)

```python
@memoize
def get_violated_distance(self, body_a: Body, body_b: Body) -> float
```

**Explanation:** Returns the violated distance for the body pair by scanning rules from highest
to lowest priority.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`

**Returns:** `float` — Returns `value`.

**Implementation Details:**
- Key calls: `ValueError`, `reversed`, `isinstance`, `rule.violated_distance_for`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:236 (CollisionVisualizationMarkerPublisher._classify_proximity)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:307 (ExternalCollisionVariableManager.on_compute_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:562 (SelfCollisionVariableManager.on_compute_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1298 (AbstractRobot.is_in_collision)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:115 (TestCollisionRules.test_get_distances)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:119 (TestCollisionRules.test_get_distances)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:129 (TestCollisionRules.test_get_distances)`

#### `CollisionManager.rules`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L372-L376`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L372-L376) (5 LOC)

```python
@property
def rules(self) -> list[CollisionRule]
```

**Explanation:** Read-only property returning `self.default_rules + self.temporary_rules + self.ignore_collision_rules`.

**Returns:** `list[CollisionRule]` — all rules in the order they are applied.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 8)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:349 (CollisionManager.get_buffer_zone_distance)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:363 (CollisionManager.get_violated_distance)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:281 (test_collision_rules_survive_merge)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:285 (test_collision_rules_survive_merge)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:1266 (TestRolledBackCollisionRules.test_rollback_removes_a_rule_the_matrix_was_computed_with)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:1273 (TestRolledBackCollisionRules.test_rollback_removes_a_rule_the_matrix_was_computed_with)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:301 (test_pr2_collision_rules)` (+3 more)

#### `CollisionManager.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L378-L388`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L378-L388) (11 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes the manager's `id` along with `default_rules`, `temporary_rules`, `ignore_collision_rules`, and `max_avoided_bodies_rules` into a JSON-compatible dictionary extending `super().to_json(**kwargs)`.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.Callback.to_json`, `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.to_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:311 (CallTreeProfile.to_json)`

#### `CollisionManager._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L391-L400`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py#L391-L400) (10 LOC)

```python
@classmethod
def _from_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`):** .. warn::

    This will not work if any of the classes' fields have a type UUID or some container of UUID.
    Whenever this happens, the UUIDs are resolved to WorldEntityWithID objects, which leads to undefined
    behavior.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`

**Returns:** `Self` — Returns `cls(collision_detector=BulletCollisionDetector(), default_rules=from_json(data['default_rules'], **kwargs), temporary_rules=from_json(data['temporary_rules'], **kwargs), ignore_col`.

**Implementation Details:**
- Key calls: `cls`, `BulletCollisionDetector`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json, krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.Callback._from_json`, `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
