[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.collision_checking.collision_variable_managers`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py) (757 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 7 classes, 0 top-level functions, 38 total functions/methods (38 active, 0 test-only, 0 unreferenced)

## Overview

Implements `BaseCollisionVariableManager`, `ExternalCollisionVariableManager`, and `SelfCollisionVariableManager` as `CollisionConsumer` subclasses that pack closest-point witness coordinates, contact normals, distances, buffer zones, and violation thresholds into contiguous `FloatVariable` NumPy buffers for symbolic QP collision-avoidance constraints.

## Contents

- **Classes:** [`AvoidedContact`](#class-avoidedcontact) (0 methods), [`AvoidedExternalContact`](#class-avoidedexternalcontact) (0 methods), [`AvoidedSelfContact`](#class-avoidedselfcontact) (0 methods), [`ViolatedCollision`](#class-violatedcollision) (0 methods), [`BaseCollisionVariableManager`](#class-basecollisionvariablemanager) (12 methods), [`ExternalCollisionVariableManager`](#class-externalcollisionvariablemanager) (12 methods), [`SelfCollisionVariableManager`](#class-selfcollisionvariablemanager) (14 methods)

## Classes

### Class `AvoidedContact`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L28-L37`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L28-L37) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 8 prod, 0 test

A contact that is avoided, named by its rank among the closest contacts of what it
is between.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rank` | `int` | *(required)* | The rank of the contact by distance, 0 for the closest. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AvoidedExternalContact`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L41-L49`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L41-L49) | **Bases:** `AvoidedContact` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 15 prod, 0 test

A contact of a registered collision group with the environment that is avoided.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `group` | `CollisionGroup` | *(required)* | The registered group the contact belongs to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AvoidedSelfContact`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L53-L61`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L53-L61) | **Bases:** `AvoidedContact` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 12 prod, 0 test

A contact between two registered collision groups that is avoided.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `combination` | `CollisionGroupCombination` | *(required)* | The two groups the contact is between. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ViolatedCollision`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L65-L78`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L65-L78) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 4 prod, 0 test

A contact that came closer than its violated distance.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `closest_points` | `ClosestPoints` | *(required)* | The closest points of the two bodies of the contact. |
| `violated_distance` | `float` | *(required)* | The distance below which the contact counts as violated. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BaseCollisionVariableManager`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L85-L216`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L85-L216) | **Bases:** `CollisionGroupConsumer`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

Base class for collision variable managers that handles symbolic caching and data
buffer management.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `float_variable_data` | `FloatVariableData` | `field(default_factory=FloatVariableData)` | Reference to the FloatVariableManager that stores the collision data. |
| `_symbol_cache` | `dict` | `field(default_factory=dict, init=False)` | Cache for symbolic variables. |
| `_block_start_indices` | `list[int]` | `field(default_factory=list, init=False)` | The indices of the collision data blocks in the `float_variable_manager`. |
| `_reset_indices` | `np.ndarray` | `field(default_factory=lambda: np.array([], dtype=int), init=False)` | Indices in the data buffer that need to be reset. |
| `_reset_values` | `np.ndarray` | `field(default_factory=lambda: np.array([]), init=False)` | Values to write to the reset indices. |
| `_single_reset_block` | `np.ndarray` | `field(init=False)` | A block that is used to reset the collision data. |

#### `BaseCollisionVariableManager.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L123-L125`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L123-L125) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Allocates the template `_single_reset_block` NumPy zero vector of length `self.block_size` and initializes its contact-distance slot to `100` meters so unused contact slots appear safely far apart to QP constraints.

**Implementation Details:**
- Mutates state: `self._single_reset_block`
- Key calls: `self.get_contact_distance_offset`, `np.zeros`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BaseCollisionVariableManager._update_reset_indices`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L127-L135`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L127-L135) (9 LOC)

```python
def _update_reset_indices(self, start_idx: int)
```

**Explanation:** Updates the reset indices and values when a new block is registered.

**Parameters:**
- `start_idx`: `int`

**Implementation Details:**
- Mutates state: `self._reset_indices`, `self._reset_values`
- Key calls: `np.concatenate`, `np.arange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:363 (ExternalCollisionVariableManager.register_group_of_body)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:666 (SelfCollisionVariableManager.register_groups_of_body_combination)`

#### `BaseCollisionVariableManager.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L137-L138`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L137-L138) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes the variable manager by object identity (`hash(id(self))`) so instances can be stored in sets or used as cache keys despite holding mutable NumPy buffers.

**Implementation Details:**
- Key calls: `hash`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BaseCollisionVariableManager.block_size`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L142-L146`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L142-L146) (5 LOC)

```python
@property
@abstractmethod
def block_size(self) -> int
```

**Explanation:** The block size in the `float_variable_manager` of all float variables belonging
to a collision.

**Returns:** `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.collision_checking.collision_variable_managers.ExternalCollisionVariableManager.block_size`, `semantic_digital_twin.collision_checking.collision_variable_managers.SelfCollisionVariableManager.block_size`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:124 (BaseCollisionVariableManager.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:131 (BaseCollisionVariableManager._update_reset_indices)`

#### `BaseCollisionVariableManager.get_contact_distance_offset`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L149-L152`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L149-L152) (4 LOC)

```python
@abstractmethod
def get_contact_distance_offset(self) -> int
```

**Explanation:** Offset of the contact_distance variable in the block.

**Returns:** `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.collision_checking.collision_variable_managers.ExternalCollisionVariableManager.get_contact_distance_offset`, `semantic_digital_twin.collision_checking.collision_variable_managers.SelfCollisionVariableManager.get_contact_distance_offset`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:125 (BaseCollisionVariableManager.__post_init__)`

#### `BaseCollisionVariableManager._get_cached_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L154-L165`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L154-L165) (12 LOC)

```python
def _get_cached_symbol(self, method_name: str, identifier: tuple, creator_func: Callable)
```

**Explanation:** Get a symbolic variable from the cache or create it if it doesn't exist.

**Parameters:**
- `method_name`: `str`
- `identifier`: `tuple`
- `creator_func`: `Callable`

**Returns:** Returns `self._symbol_cache[cache_key]`.

**Implementation Details:**
- Key calls: `creator_func`, `self.float_variable_data.register_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:395 (ExternalCollisionVariableManager.get_group_a_P_point_on_a_symbol)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:410 (ExternalCollisionVariableManager.get_root_V_contact_normal_symbol)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:421 (ExternalCollisionVariableManager.get_contact_distance_symbol)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:435 (ExternalCollisionVariableManager.get_buffer_distance_symbol)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:446 (ExternalCollisionVariableManager.get_violated_distance_symbol)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:681 (SelfCollisionVariableManager.get_group_a_P_point_on_a_symbol)` (+5 more)

#### `BaseCollisionVariableManager.reset_collision_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L167-L171`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L167-L171) (5 LOC)

```python
def reset_collision_data(self)
```

**Explanation:** Resets the collision data buffer to the default values.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:271 (ExternalCollisionVariableManager.on_compute_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:516 (SelfCollisionVariableManager.on_compute_collisions)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:269 (TestSelfCollisionExpressionManager.test_reset)`

#### `BaseCollisionVariableManager.on_collision_matrix_update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L173-L174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L173-L174) (2 LOC)

```python
def on_collision_matrix_update(self)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_collision_matrix_update`):** Called when the collision matrix is updated.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_collision_matrix_update`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:301 (CollisionManager.update_collision_matrix)`

#### `BaseCollisionVariableManager.get_contact_distance_symbol`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L177-L180`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L177-L180) (4 LOC)

```python
@abstractmethod
def get_contact_distance_symbol(self, contact: AvoidedContact) -> FloatVariable
```

**Explanation:** Abstract method returning the symbolic `FloatVariable` representing the latest measured signed distance for the specified `AvoidedContact`.

**Parameters:**
- `contact`: `AvoidedContact`

**Returns:** `FloatVariable` — The distance between the bodies of `contact`.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 2, tests: 6)
- Overridden by: `semantic_digital_twin.collision_checking.collision_variable_managers.ExternalCollisionVariableManager.get_contact_distance_symbol`, `semantic_digital_twin.collision_checking.collision_variable_managers.SelfCollisionVariableManager.get_contact_distance_symbol`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:123 (_CollisionAvoidanceTask._none_violated)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:207 (BaseCollisionVariableManager.violated_collisions)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:992 (test_self_collision_avoidance_avoids_the_closest_contacts_of_a_combination)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1213 (_contacts_with_data)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:104 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:106 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:206 (TestSelfCollisionExpressionManager.test_simple)` (+1 more)

#### `BaseCollisionVariableManager.get_violated_distance_symbol`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L183-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L183-L186) (4 LOC)

```python
@abstractmethod
def get_violated_distance_symbol(self, contact: AvoidedContact) -> FloatVariable
```

**Explanation:** Abstract method returning the symbolic `FloatVariable` representing the minimum allowed distance threshold below which `contact` is considered violated.

**Parameters:**
- `contact`: `AvoidedContact`

**Returns:** `FloatVariable` — The distance below which `contact` counts as violated.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Overridden by: `semantic_digital_twin.collision_checking.collision_variable_managers.ExternalCollisionVariableManager.get_violated_distance_symbol`, `semantic_digital_twin.collision_checking.collision_variable_managers.SelfCollisionVariableManager.get_violated_distance_symbol`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:124 (_CollisionAvoidanceTask._none_violated)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:205 (BaseCollisionVariableManager.violated_collisions)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:110 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:112 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:210 (TestSelfCollisionExpressionManager.test_simple)`

#### `BaseCollisionVariableManager.closest_points_of`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L189-L193`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L189-L193) (5 LOC)

```python
@abstractmethod
def closest_points_of(self, contact: AvoidedContact) -> ClosestPoints
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `contact`: `AvoidedContact`

**Returns:** `ClosestPoints` — The closest points of the bodies of `contact` as of the latest collision check.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.collision_checking.collision_variable_managers.ExternalCollisionVariableManager.closest_points_of`, `semantic_digital_twin.collision_checking.collision_variable_managers.SelfCollisionVariableManager.closest_points_of`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:212 (BaseCollisionVariableManager.violated_collisions)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1215 (_contacts_with_data)`

#### `BaseCollisionVariableManager.violated_collisions`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L195-L216`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L195-L216) (22 LOC)

```python
def violated_collisions(self, contacts: list[AvoidedContact]) -> list[ViolatedCollision]
```

**Explanation:** Evaluates the current distance and violation threshold symbols for each contact in `contacts` and returns a `ViolatedCollision` record (wrapping `closest_points_of(contact)` and `violated_distance`) for every contact whose evaluated distance is strictly less than its violated distance.

**Parameters:**
- `contacts`: `list[AvoidedContact]` — Registered contacts.

**Returns:** `list[ViolatedCollision]` — The collisions of those of `contacts` whose distance is below their violated distance as of the latest collision check.

**Implementation Details:**
- Key calls: `self.get_violated_distance_symbol(contact).evaluate`, `self.get_violated_distance_symbol`, `self.get_contact_distance_symbol(contact).evaluate`, `self.get_contact_distance_symbol`, `violated.append`, `ViolatedCollision`, `self.closest_points_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:170 (_CancelBecauseCollisionViolated.create_exception)`

### Class `ExternalCollisionVariableManager`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L220-L452`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L220-L452) | **Bases:** `BaseCollisionVariableManager` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 4 test

Transforms collision results for registered groups into local frames convenient for
external (registered vs non-registered groups) collision avoidance, saves the data
in a FloatVariableManager, and provides spatial objects that refer to them.

For each registered group, the closest collisions are stored, depending on their
maximum number of avoided collisions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registered_groups` | `dict[CollisionGroup, int]` | `field(default_factory=dict, init=False)` | Maps bodies to the index of point_on_body_a in the collision buffer. |
| `_point_on_a_offset` | `int` | `field(init=False, default=0)` | Offset of the point_on_body_a variable in the block. |
| `_contact_normal_offset` | `int` | `field(init=False, default=3)` | Offset of the contact_normal variable in the block. |
| `_contact_distance_offset` | `int` | `field(init=False, default=6)` | Offset of the contact_distance variable in the block. |
| `_buffer_distance_offset` | `int` | `field(init=False, default=7)` | Offset of the buffer_distance variable in the block. |
| `_violated_distance_offset` | `int` | `field(init=False, default=8)` | Offset of the violated_distance variable in the block. |
| `last_closest_contacts` | `dict[CollisionGroup, list[ClosestPoints]]` | `field(init=False)` |  |

#### `ExternalCollisionVariableManager.block_size`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L238-L239`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L238-L239) (2 LOC)

```python
@property
def block_size(self) -> int
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.block_size`):** The block size in the `float_variable_manager` of all float variables belonging
to a collision.

Read-only property returning `9`.

**Returns:** `int` — Returns `9`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.block_size`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:332 (ExternalCollisionVariableManager.insert_data_block)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:117 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:215 (TestSelfCollisionExpressionManager.test_simple)`

#### `ExternalCollisionVariableManager.get_contact_distance_offset`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L263-L264`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L263-L264) (2 LOC)

```python
def get_contact_distance_offset(self) -> int
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.get_contact_distance_offset`):** Offset of the contact_distance variable in the block.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `int` — Returns `self._contact_distance_offset`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.get_contact_distance_offset) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.get_contact_distance_offset`

#### `ExternalCollisionVariableManager.on_compute_collisions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L266-L310`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L266-L310) (45 LOC)

```python
def on_compute_collisions(self, collision: CollisionCheckingResult)
```

**Explanation:** Resets the float buffer and filters `collision.contacts` to external pairs where exactly one of `(group_a, group_b)` is in `self.registered_groups` (reversing the contact if needed so `group_a` is the registered group). Sorts contacts per group by ascending distance, keeps up to `group_a.get_max_avoided_bodies(collision_manager)`, transforms `root_P_point_on_body_a` into `group_a.root`'s frame, and writes each block via `insert_data_block`.

**Contract (Docstring):** Takes collisions, checks if they are external, and inserts them into the buffer
at the right place.

**Parameters:**
- `collision`: `CollisionCheckingResult`

**Implementation Details:**
- Mutates state: `self.last_closest_contacts`
- Key calls: `self.last_closest_contacts.items`, `sorted`, `range`, `min`, `len`, `group_a.get_max_avoided_bodies`, `group_a.root._world.compute_forward_kinematics_np`, `self.insert_data_block`, `AvoidedExternalContact`, `self.collision_manager.get_buffer_zone_distance` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_compute_collisions`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:327 (CollisionManager.compute_collisions)`

#### `ExternalCollisionVariableManager.insert_data_block`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L312-L349`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L312-L349) (38 LOC)

```python
def insert_data_block(self, contact: AvoidedExternalContact, group_a_P_point_on_a: np.ndarray, root_V_contact_normal: np.ndarray, contact_distance: float, buffer_distance: float, violated_distance: float)
```

**Explanation:** Writes a single external contact's 3D witness point in `group_a`'s frame, 3D world-frame contact normal, contact distance, buffer distance, and violated distance into the contiguous slice of `self.float_variable_data.data` indexed by `registered_groups[contact.group] + contact.rank * block_size`.

**Contract (Docstring):** Inserts a data block into the collision buffer.

**Parameters:**
- `contact`: `AvoidedExternalContact` — The contact the data belongs to.
- `group_a_P_point_on_a`: `np.ndarray` — Point on body A in the contact frame.
- `root_V_contact_normal`: `np.ndarray` — Contact normal in the root frame.
- `contact_distance`: `float` — Distance between the bodies at the contact point.
- `buffer_distance`: `float` — Buffer distance for collision detection.
- `violated_distance`: `float` — Violated distance for collision detection.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:299 (ExternalCollisionVariableManager.on_compute_collisions)`

#### `ExternalCollisionVariableManager.register_group_of_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L351-L368`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L351-L368) (18 LOC)

```python
def register_group_of_body(self, body: Body)
```

**Explanation:** Looks up the `CollisionGroup` of `body` and, if not yet registered, reserves contiguous storage in `self.float_variable_data` for every rank returned by `avoided_contacts_of(group)`. Records block start/reset indices and pre-creates the cached symbolic variables for point on A, contact normal, contact distance, buffer distance, and violated distance.

**Contract (Docstring):** Register the collision group associated with a body.

**Parameters:**
- `body`: `Body`

**Implementation Details:**
- Key calls: `self.avoided_contacts_of`, `len`, `self._block_start_indices.append`, `self._update_reset_indices`, `self.get_group_a_P_point_on_a_symbol`, `self.get_root_V_contact_normal_symbol`, `self.get_contact_distance_symbol`, `self.get_buffer_distance_symbol`, `self.get_violated_distance_symbol`, `self.get_collision_group`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:373 (_ExternalCollisionAvoidanceTask.build)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:68 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:818 (TestCollisionGroups.test_registered_group_survives_membership_change)`

#### `ExternalCollisionVariableManager.closest_points_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L370-L374`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L370-L374) (5 LOC)

```python
def closest_points_of(self, contact: AvoidedExternalContact) -> ClosestPoints
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `contact`: `AvoidedExternalContact`

**Returns:** `ClosestPoints` — The closest points of the bodies of `contact` as of the latest collision check.

**Implementation Details:**
- Key calls: `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.closest_points_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.closest_points_of`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1215 (_contacts_with_data)`

#### `ExternalCollisionVariableManager.avoided_contacts_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L376-L387`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L376-L387) (12 LOC)

```python
def avoided_contacts_of(self, group: CollisionGroup) -> list[AvoidedExternalContact]
```

**Explanation:** Returns `[AvoidedExternalContact(group=group, rank=rank) ...]` for `rank` in `range(group.get_max_avoided_bodies(self.collision_manager))`, representing the ranked slots of simultaneous environment contacts tracked for `group`.

**Parameters:**
- `group`: `CollisionGroup` — A collision group.

**Returns:** `list[AvoidedExternalContact]` — The contacts of `group` with the environment that are avoided at once, closest first.

**Implementation Details:**
- Key calls: `AvoidedExternalContact`, `range`, `group.get_max_avoided_bodies`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 1, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:375 (_ExternalCollisionAvoidanceTask.build)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:360 (ExternalCollisionVariableManager.register_group_of_body)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:932 (test_self_collision_avoidance_avoids_every_checked_combination_in_one_task)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:993 (test_self_collision_avoidance_avoids_the_closest_contacts_of_a_combination)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1017 (test_external_collision_avoidance_avoids_every_closest_object_in_one_task)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:73 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:174 (TestSelfCollisionExpressionManager.test_simple)` (+1 more)

#### `ExternalCollisionVariableManager.get_group_a_P_point_on_a_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L389-L401`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L389-L401) (13 LOC)

```python
def get_group_a_P_point_on_a_symbol(self, contact: AvoidedExternalContact) -> Point3
```

**Explanation:** Returns (creating and caching on first access) the symbolic `Point3` variable for the witness point on `contact.group` expressed in `contact.group.root`'s frame.

**Parameters:**
- `contact`: `AvoidedExternalContact`

**Returns:** `Point3` — The point of `contact` on its group, relative to the root of the group.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `Point3.create_with_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:407 (_ExternalCollisionAvoidanceTask.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:364 (ExternalCollisionVariableManager.register_group_of_body)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:76 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:80 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:84 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:126 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:139 (TestExternalCollisionExpressionManager.test_simple)` (+1 more)

#### `ExternalCollisionVariableManager.get_root_V_contact_normal_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L403-L416`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L403-L416) (14 LOC)

```python
def get_root_V_contact_normal_symbol(self, contact: AvoidedExternalContact) -> Vector3
```

**Explanation:** Returns (creating and caching on first access) the symbolic `Vector3` variable for the external contact normal pointing from the environment to `contact.group` in the world root frame.

**Parameters:**
- `contact`: `AvoidedExternalContact`

**Returns:** `Vector3` — The contact normal of `contact`, pointing from the environment to its group, relative to the root of the world.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `Vector3.create_with_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 4)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:409 (_ExternalCollisionAvoidanceTask.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:365 (ExternalCollisionVariableManager.register_group_of_body)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:90 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:92 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:129 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:138 (TestExternalCollisionExpressionManager.test_simple)`

#### `ExternalCollisionVariableManager.get_contact_distance_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L418-L427`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L418-L427) (10 LOC)

```python
def get_contact_distance_symbol(self, contact: AvoidedExternalContact) -> FloatVariable
```

**Explanation:** Returns (creating and caching on first access) the symbolic `FloatVariable` storing the current signed distance for `contact`.

**Parameters:**
- `contact`: `AvoidedExternalContact`

**Returns:** `FloatVariable` — The distance between the bodies of `contact`.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `FloatVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 2, tests: 6)
- Overrides: `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.get_contact_distance_symbol`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:417 (_ExternalCollisionAvoidanceTask.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:366 (ExternalCollisionVariableManager.register_group_of_body)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:992 (test_self_collision_avoidance_avoids_the_closest_contacts_of_a_combination)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1213 (_contacts_with_data)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:104 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:106 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:206 (TestSelfCollisionExpressionManager.test_simple)` (+1 more)

#### `ExternalCollisionVariableManager.get_buffer_distance_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L429-L441`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L429-L441) (13 LOC)

```python
def get_buffer_distance_symbol(self, contact: AvoidedExternalContact) -> FloatVariable
```

**Explanation:** Returns (creating and caching on first access) the symbolic `FloatVariable` storing the buffer-zone distance below which the QP controller pushes `contact` apart.

**Parameters:**
- `contact`: `AvoidedExternalContact`

**Returns:** `FloatVariable` — The distance below which `contact` is pushed apart.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `FloatVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:439 (_ExternalCollisionAvoidanceTask._buffer_distance)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:367 (ExternalCollisionVariableManager.register_group_of_body)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:98 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:100 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:202 (TestSelfCollisionExpressionManager.test_simple)`

#### `ExternalCollisionVariableManager.get_violated_distance_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L443-L452`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L443-L452) (10 LOC)

```python
def get_violated_distance_symbol(self, contact: AvoidedExternalContact) -> FloatVariable
```

**Explanation:** Returns (creating and caching on first access) the symbolic `FloatVariable` storing the hard violation threshold for `contact`.

**Parameters:**
- `contact`: `AvoidedExternalContact`

**Returns:** `FloatVariable` — The distance below which `contact` counts as violated.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `FloatVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.get_violated_distance_symbol`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:447 (_ExternalCollisionAvoidanceTask._buffer_distance)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:368 (ExternalCollisionVariableManager.register_group_of_body)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:110 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:112 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:210 (TestSelfCollisionExpressionManager.test_simple)`

### Class `SelfCollisionVariableManager`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L456-L757`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L456-L757) | **Bases:** `BaseCollisionVariableManager` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 3 test

Transforms collision results for registered groups into local frames convenient for
self (registered vs registered groups) collision avoidance, saves the data in a
FloatVariableManager, and provides spatial objects that refer to them.

For each combination of registered groups, the closest collisions are stored, as
many as the more demanding of the two groups avoids, see
`avoided_contacts_of`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registered_group_combinations` | `dict[CollisionGroupCombination, int]` | `field(default_factory=dict, init=False)` | Maps group combinations to the index of point_on_body_a of their first contact in the collision buffer; the blocks of their further contacts follow it. |
| `last_closest_contacts` | `dict[CollisionGroupCombination, list[ClosestPoints]]` | `field(init=False)` |  |
| `_point_on_a_offset` | `int` | `field(init=False, default=0)` | Offset of the point_on_body_a variable in the block. |
| `_point_on_b_offset` | `int` | `field(init=False, default=3)` | Offset of the point_on_body_b variable in the block. |
| `_contact_normal_offset` | `int` | `field(init=False, default=6)` | Offset of the contact_normal variable in the block. |
| `_contact_distance_offset` | `int` | `field(init=False, default=9)` | Offset of the contact_distance variable in the block. |
| `_buffer_distance_offset` | `int` | `field(init=False, default=10)` | Offset of the buffer_distance variable in the block. |
| `_violated_distance_offset` | `int` | `field(init=False, default=11)` | Offset of the violated_distance variable in the block. |

#### `SelfCollisionVariableManager.block_size`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L480-L481`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L480-L481) (2 LOC)

```python
@property
def block_size(self) -> int
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.block_size`):** The block size in the `float_variable_manager` of all float variables belonging
to a collision.

Read-only property returning `12`.

**Returns:** `int` — Returns `12`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.block_size`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:616 (SelfCollisionVariableManager.insert_data_block)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:117 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:215 (TestSelfCollisionExpressionManager.test_simple)`

#### `SelfCollisionVariableManager.get_contact_distance_offset`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L508-L509`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L508-L509) (2 LOC)

```python
def get_contact_distance_offset(self) -> int
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.get_contact_distance_offset`):** Offset of the contact_distance variable in the block.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `int` — Returns `self._contact_distance_offset`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.get_contact_distance_offset) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.get_contact_distance_offset`

#### `SelfCollisionVariableManager.on_compute_collisions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L511-L565`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L511-L565) (55 LOC)

```python
def on_compute_collisions(self, collision_result: CollisionCheckingResult)
```

**Explanation:** Resets the float buffer and filters `collision_result.contacts` to pairs matching a registered `CollisionGroupCombination` (reversing contacts whose groups appear in opposite order). Sorts contacts per group pair by distance, computes inverse root transforms `group_a_T_root` and `group_b_T_root`, transforms witness points and the contact normal into their respective group frames, and writes up to `len(avoided_contacts_of(combination))` blocks via `insert_data_block`.

**Contract (Docstring):** Takes collisions, checks if they are external, and inserts them into the buffer
at the right place.

**Parameters:**
- `collision_result`: `CollisionCheckingResult`

**Implementation Details:**
- Mutates state: `self.last_closest_contacts`
- Key calls: `self.last_closest_contacts.items`, `group_a.root._world.compute_forward_kinematics_np`, `group_b.root._world.compute_forward_kinematics_np`, `zip`, `self.avoided_contacts_of`, `self.insert_data_block`, `self.collision_manager.get_buffer_zone_distance`, `self.collision_manager.get_violated_distance`, `sorted`, `CollisionGroupCombination` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_compute_collisions`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:327 (CollisionManager.compute_collisions)`

#### `SelfCollisionVariableManager.closest_points_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L567-L568`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L567-L568) (2 LOC)

```python
def closest_points_of(self, contact: AvoidedSelfContact) -> ClosestPoints
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `contact`: `AvoidedSelfContact`

**Returns:** `ClosestPoints` — The closest points of the bodies of `contact` as of the latest collision check.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.closest_points_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.closest_points_of`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1215 (_contacts_with_data)`

#### `SelfCollisionVariableManager.avoided_contacts_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L570-L591`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L570-L591) (22 LOC)

```python
def avoided_contacts_of(self, combination: CollisionGroupCombination) -> list[AvoidedSelfContact]
```

**Explanation:** Returns ranked `AvoidedSelfContact` slots for `combination`, with count equal to `max(group_a.get_max_avoided_bodies(...), group_b.get_max_avoided_bodies(...))` so multiple near-equal contacts are avoided simultaneously without chattering across control cycles.

**Contract (Docstring):** The contacts between two groups that are avoided at once, as many as the maximum
number of avoided bodies of the more demanding group.

Avoiding only the closest one leaves the next closest free to close the gap
within a single control cycle, and which one is closest flips back and forth
while two of them are almost equally close.

**Parameters:**
- `combination`: `CollisionGroupCombination` — The two groups.

**Returns:** `list[AvoidedSelfContact]` — The avoided contacts, closest first.

**Implementation Details:**
- Key calls: `AvoidedSelfContact`, `range`, `max`, `combination.group_a.get_max_avoided_bodies`, `combination.group_b.get_max_avoided_bodies`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 1, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:666 (_SelfCollisionAvoidanceTask.build)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:548 (SelfCollisionVariableManager.on_compute_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:663 (SelfCollisionVariableManager.register_groups_of_body_combination)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:932 (test_self_collision_avoidance_avoids_every_checked_combination_in_one_task)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:993 (test_self_collision_avoidance_avoids_the_closest_contacts_of_a_combination)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1017 (test_external_collision_avoidance_avoids_every_closest_object_in_one_task)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:73 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:174 (TestSelfCollisionExpressionManager.test_simple)` (+1 more)

#### `SelfCollisionVariableManager.insert_data_block`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L593-L639`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L593-L639) (47 LOC)

```python
def insert_data_block(self, contact: AvoidedSelfContact, group_a_P_point_on_a: np.ndarray, group_b_P_point_on_b: np.ndarray, group_b_V_contact_normal: np.ndarray, contact_distance: float, buffer_distance: float, violated_distance: float)
```

**Explanation:** Writes a single self-collision contact's witness point in `group_a`'s frame, witness point in `group_b`'s frame, contact normal in `group_b`'s frame, contact distance, buffer distance, and violated distance into `self.float_variable_data.data` at `registered_group_combinations[contact.combination] + contact.rank * block_size`.

**Contract (Docstring):** Inserts a data block into the collision buffer.

**Parameters:**
- `contact`: `AvoidedSelfContact` — The contact the data belongs to.
- `group_a_P_point_on_a`: `np.ndarray` — Point on body A in the contact frame.
- `group_b_P_point_on_b`: `np.ndarray` — Point on body B in the contact frame.
- `group_b_V_contact_normal`: `np.ndarray` — Contact normal in the root frame.
- `contact_distance`: `float` — Distance between the bodies at the contact point.
- `buffer_distance`: `float` — Buffer distance for collision detection.
- `violated_distance`: `float` — Violated distance for collision detection.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:550 (SelfCollisionVariableManager.on_compute_collisions)`

#### `SelfCollisionVariableManager.body_pair_to_group_pair`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L641-L652`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L641-L652) (12 LOC)

```python
def body_pair_to_group_pair(self, body_a: Body, body_b: Body) -> CollisionGroupCombination
```

**Explanation:** Maps `body_a` and `body_b` to their owning `CollisionGroup`s and returns a `CollisionGroupCombination` ordered canonically by ascending `root.id` so symmetric queries resolve to the same key.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`

**Returns:** `CollisionGroupCombination` — The combination of the groups of `body_a` and `body_b`, ordered by the ids of their roots so that both orders of the bodies give the same one.

**Implementation Details:**
- Key calls: `CollisionGroupCombination`, `self.get_collision_group`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 1, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:659 (_SelfCollisionAvoidanceTask.build)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:658 (SelfCollisionVariableManager.register_groups_of_body_combination)`

#### `SelfCollisionVariableManager.register_groups_of_body_combination`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L654-L672`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L654-L672) (19 LOC)

```python
def register_groups_of_body_combination(self, body_a: Body, body_b: Body)
```

**Explanation:** Registers the canonical `CollisionGroupCombination` for `(body_a, body_b)` if not already present, allocating contiguous float-buffer slots and pre-creating cached symbolic variables for both witness points, the `group_b`-frame normal, and distance thresholds across all ranked contacts.

**Contract (Docstring):** Register a combination of bodies for self collision avoidance.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`

**Implementation Details:**
- Key calls: `self.avoided_contacts_of`, `len`, `self._block_start_indices.append`, `self._update_reset_indices`, `self.get_group_a_P_point_on_a_symbol`, `self.get_group_b_P_point_on_b_symbol`, `self.get_group_b_V_contact_normal_symbol`, `self.get_contact_distance_symbol`, `self.get_buffer_distance_symbol`, `self.get_violated_distance_symbol` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:655 (_SelfCollisionAvoidanceTask.build)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:171 (TestSelfCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:262 (TestSelfCollisionExpressionManager.test_reset)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:267 (TestSelfCollisionExpressionManager.test_reset)`

#### `SelfCollisionVariableManager.get_group_a_P_point_on_a_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L674-L687`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L674-L687) (14 LOC)

```python
def get_group_a_P_point_on_a_symbol(self, contact: AvoidedSelfContact) -> Point3
```

**Explanation:** Returns (creating and caching on first access) the symbolic `Point3` variable for the self-collision witness point on `group_a` relative to `group_a.root`.

**Parameters:**
- `contact`: `AvoidedSelfContact`

**Returns:** `Point3` — The point of `contact` on its first group, relative to the root of that group.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `Point3.create_with_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:684 (_SelfCollisionAvoidanceTask.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:667 (SelfCollisionVariableManager.register_groups_of_body_combination)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:76 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:80 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:84 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:126 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:139 (TestExternalCollisionExpressionManager.test_simple)` (+1 more)

#### `SelfCollisionVariableManager.get_group_b_P_point_on_b_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L689-L702`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L689-L702) (14 LOC)

```python
def get_group_b_P_point_on_b_symbol(self, contact: AvoidedSelfContact) -> Point3
```

**Explanation:** Returns (creating and caching on first access) the symbolic `Point3` variable for the self-collision witness point on `group_b` relative to `group_b.root`.

**Parameters:**
- `contact`: `AvoidedSelfContact`

**Returns:** `Point3` — The point of `contact` on its second group, relative to the root of that group.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `Point3.create_with_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:687 (_SelfCollisionAvoidanceTask.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:668 (SelfCollisionVariableManager.register_groups_of_body_combination)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:194 (TestSelfCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:224 (TestSelfCollisionExpressionManager.test_simple)`

#### `SelfCollisionVariableManager.get_group_b_V_contact_normal_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L704-L719`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L704-L719) (16 LOC)

```python
def get_group_b_V_contact_normal_symbol(self, contact: AvoidedSelfContact) -> Vector3
```

**Explanation:** Returns (creating and caching on first access) the symbolic `Vector3` variable for the self-collision contact normal pointing from `group_b` to `group_a`, expressed in `group_b.root`'s frame.

**Parameters:**
- `contact`: `AvoidedSelfContact`

**Returns:** `Vector3` — The contact normal of `contact`, pointing from its second group to its first, relative to the root of the second group.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `Vector3.create_with_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:689 (_SelfCollisionAvoidanceTask.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:669 (SelfCollisionVariableManager.register_groups_of_body_combination)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:198 (TestSelfCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:225 (TestSelfCollisionExpressionManager.test_simple)`

#### `SelfCollisionVariableManager.get_contact_distance_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L721-L730`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L721-L730) (10 LOC)

```python
def get_contact_distance_symbol(self, contact: AvoidedSelfContact) -> FloatVariable
```

**Explanation:** Returns (creating and caching on first access) the symbolic `FloatVariable` storing the signed distance between `group_a` and `group_b` for the ranked self-collision contact.

**Parameters:**
- `contact`: `AvoidedSelfContact`

**Returns:** `FloatVariable` — The distance between the bodies of `contact`.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `FloatVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 2, tests: 6)
- Overrides: `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.get_contact_distance_symbol`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:697 (_SelfCollisionAvoidanceTask.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:670 (SelfCollisionVariableManager.register_groups_of_body_combination)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:992 (test_self_collision_avoidance_avoids_the_closest_contacts_of_a_combination)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1213 (_contacts_with_data)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:104 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:106 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:206 (TestSelfCollisionExpressionManager.test_simple)` (+1 more)

#### `SelfCollisionVariableManager.get_buffer_distance_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L732-L744`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L732-L744) (13 LOC)

```python
def get_buffer_distance_symbol(self, contact: AvoidedSelfContact) -> FloatVariable
```

**Explanation:** Returns (creating and caching on first access) the symbolic `FloatVariable` storing the buffer-zone distance for the ranked self-collision contact.

**Parameters:**
- `contact`: `AvoidedSelfContact`

**Returns:** `FloatVariable` — The distance below which `contact` is pushed apart.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `FloatVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:696 (_SelfCollisionAvoidanceTask.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:671 (SelfCollisionVariableManager.register_groups_of_body_combination)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:98 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:100 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:202 (TestSelfCollisionExpressionManager.test_simple)`

#### `SelfCollisionVariableManager.get_violated_distance_symbol`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:L746-L757`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py#L746-L757) (12 LOC)

```python
def get_violated_distance_symbol(self, contact: AvoidedSelfContact) -> FloatVariable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `contact`: `AvoidedSelfContact`

**Returns:** `FloatVariable` — The distance below which `contact` counts as violated.

**Implementation Details:**
- Key calls: `self._get_cached_symbol`, `FloatVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.collision_checking.collision_variable_managers.BaseCollisionVariableManager.get_violated_distance_symbol`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:672 (SelfCollisionVariableManager.register_groups_of_body_combination)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:110 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:112 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:210 (TestSelfCollisionExpressionManager.test_simple)`
