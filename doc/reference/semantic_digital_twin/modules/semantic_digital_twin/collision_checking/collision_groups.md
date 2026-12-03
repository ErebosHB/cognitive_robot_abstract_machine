[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.collision_checking.collision_groups`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py) (170 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CollisionGroup` and `CollisionGroupConsumer` to partition a `World` kinematic tree into rigid body groups separated by controlled joints or robot-ownership boundaries, filtering out non-collidable bodies so collision rules and matrices can operate at the group level.

## Contents

- **Classes:** [`CollisionGroup`](#class-collisiongroup) (8 methods), [`CollisionGroupCombination`](#class-collisiongroupcombination) (0 methods), [`CollisionGroupConsumer`](#class-collisiongroupconsumer) (3 methods)

## Classes

### Class `CollisionGroup`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L23-L90`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L23-L90) | **Decorators:** `@dataclass(repr=False, eq=False)` | **Class references:** 15 prod, 6 test

Bodies in this group are viewed as a single entity for collision checking purposes.

A group is a collection of bodies that are connected by fixed or passive
connections.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root` | `Body` | *(required)* | The root kinematic structure entity of the group.  It does not necessarily have to have collision shapes. Can be viewed as the reference frame for this group. |
| `bodies` | `set[Body]` | `field(default_factory=set)` | All bodies belonging to the group.  Derived from the kinematic structure and therefore re-evaluated whenever the world model changes. It is deliberately not part of the group's identity, so that a group stays usable as a dict key across such a change.  .. note: `root` is only in bodies, if it is itself a body. |

#### `CollisionGroup.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L50-L51`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L50-L51) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-init hook that adds `self.root` to `self.bodies` via `self.add_body(self.root)` if the root body has collision geometry.

**Implementation Details:**
- Key calls: `self.add_body`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionGroup.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L53-L54`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L53-L54) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns a debug string showing the group's `root.name` and the list of member body names in `self.bodies`.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionGroup.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L56-L57`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L56-L57) (2 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Returns `str(self.root.name)` as the human-readable identifier for the collision group.

**Returns:** `str`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionGroup.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L59-L62`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L59-L62) (4 LOC)

```python
def __eq__(self, other) -> bool
```

**Explanation:** Compares two `CollisionGroup` instances by `self.root == other.root`, returning `NotImplemented` for non-`CollisionGroup` operands.

**Parameters:**
- `other`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionGroup.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L64-L65`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L64-L65) (2 LOC)

```python
def __contains__(self, item)
```

**Explanation:** Checks membership by returning `True` if `item` equals `self.root` or is present in `self.bodies`.

**Parameters:**
- `item`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionGroup.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L67-L68`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L67-L68) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes a `CollisionGroup` by `hash(self.root)`, consistent with `__eq__` so groups can serve as dict keys and set elements.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionGroup.add_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L70-L72`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L70-L72) (3 LOC)

```python
def add_body(self, body: Body)
```

**Explanation:** Conditionally inserts `body` into `self.bodies` only when `body.has_collision()` is `True`, keeping collision-free links out of the group's active body set.

**Parameters:**
- `body`: `Body`

**Implementation Details:**
- Key calls: `body.has_collision`, `self.bodies.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 16)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:51 (CollisionGroup.__post_init__)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:582 (TestRealWorldUpdatesDuringAMotion.test_a_model_modification_terminates_the_motion_before_it_is_applied)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:754 (TestCollisionGroups.test_hash_is_stable_under_membership_change)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:40 (PipelineTestCase.setUpClass)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:39 (PipelineTestCase.setUpClass)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:362 (test_a_reloaded_world_keeps_the_ones_listening_to_it)` (+11 more)

#### `CollisionGroup.get_max_avoided_bodies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L74-L90`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L74-L90) (17 LOC)

```python
def get_max_avoided_bodies(self, collision_manager: CollisionManager) -> int
```

**Explanation:** Returns the maximum number of collisions `self` should avoid.

It is the maximum of all bodies in the group.

**Parameters:**
- `collision_manager`: `CollisionManager` — collision manager to ask for the max avoided bodies.

**Returns:** `int` — Maximum number of collisions that are allowed for this group.

**Implementation Details:**
- Key calls: `max`, `max_avoided_bodies.extend`, `collision_manager.get_max_avoided_bodies`, `isinstance`, `max_avoided_bodies.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:386 (ExternalCollisionVariableManager.avoided_contacts_of)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:586 (SelfCollisionVariableManager.avoided_contacts_of)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:585 (SelfCollisionVariableManager.avoided_contacts_of)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:429 (TestCollisionRules.test_pr2_collision_config)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:435 (TestCollisionRules.test_pr2_collision_config)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:441 (TestCollisionRules.test_pr2_collision_config)`

### Class `CollisionGroupCombination`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L94-L108`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L94-L108) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 12 prod, 0 test

Two collision groups whose contacts with each other are considered together, in a
fixed order.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `group_a` | `CollisionGroup` | *(required)* | The group the contact points and distances are measured from. |
| `group_b` | `CollisionGroup` | *(required)* | The group the contact normals point away from. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CollisionGroupConsumer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L112-L170`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L112-L170) | **Bases:** `CollisionConsumer`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

A collision consumer that keeps track of collision groups instead of individual
bodies.

All groups of bodies that are connected by fixed or passive connections are
considered as a single collision group.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collision_groups` | `list[CollisionGroup]` | `field(default_factory=list, init=False)` | Collision groups defined by this post processor. |

#### `CollisionGroupConsumer.on_world_model_update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L126-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L126-L127) (2 LOC)

```python
def on_world_model_update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_world_model_update`):** Called when the world model changes.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — Reference to the updated world.

**Implementation Details:**
- Key calls: `self.update_collision_groups`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_world_model_update`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:168 (CollisionManager.on_model_change)`

#### `CollisionGroupConsumer.update_collision_groups`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L129-L158`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L129-L158) (30 LOC)

```python
def update_collision_groups(self, world: World)
```

**Explanation:** Traverses `world.kinematic_structure` in breadth-first order from `world.root`, starting a new `CollisionGroup` whenever a connection is controlled (`parent_C_child.is_controlled`) or crosses a robot-ownership boundary (`robot_body_to_robot_mapping`), and otherwise merging the child into its parent's group. Finally filters every group's `bodies` against `world.bodies_with_collision` and discards empty groups.

**Contract (Docstring):** Updates the collision groups based on the kinematic structure of the world.

**Parameters:**
- `world`: `World` — Reference to the updated world.

**Implementation Details:**
- Mutates state: `self.collision_groups`
- Key calls: `len`, `set`, `rustworkx.bfs_successors`, `world.get_connection`, `body_to_robot.get`, `self.collision_groups.append`, `CollisionGroup`, `self.get_collision_group`, `collision_group.bodies.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:127 (CollisionGroupConsumer.on_world_model_update)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:782 (TestCollisionGroups.test_group_membership_inspects_each_body_once)`

#### `CollisionGroupConsumer.get_collision_group`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:L160-L170`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py#L160-L170) (11 LOC)

```python
def get_collision_group(self, body: KinematicStructureEntity) -> CollisionGroup
```

**Explanation:** Linearly searches `self.collision_groups` for the unique group containing `body` and returns it, raising a generic `Exception` if no group contains the entity. Used both internally and cross-package to map a body to its rigid collision group.

**Contract (Docstring):** Ever body belongs to at most one collision group.

**Parameters:**
- `body`: `KinematicStructureEntity` — the body for which to get the collision group.

**Returns:** `CollisionGroup` — the collision group for the given body.

**Implementation Details:**
- Key calls: `Exception`
- Raises: `Exception`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 8, dynamic: 1, tests: 5)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:389 (_ExternalCollisionAvoidanceTask._groups_avoiding_external_collisions)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:148 (CollisionGroupConsumer.update_collision_groups)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:275 (ExternalCollisionVariableManager.on_compute_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:274 (ExternalCollisionVariableManager.on_compute_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:355 (ExternalCollisionVariableManager.register_group_of_body)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:521 (SelfCollisionVariableManager.on_compute_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:520 (SelfCollisionVariableManager.on_compute_collisions)` (+2 more)
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:72 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:658 (TestCollisionGroups.test_collision_groups)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:692 (TestCollisionGroups.test_robot_base_and_external_body_connected_to_same_virtual_parent)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:693 (TestCollisionGroups.test_robot_base_and_external_body_connected_to_same_virtual_parent)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:823 (TestCollisionGroups.test_registered_group_survives_membership_change)`
