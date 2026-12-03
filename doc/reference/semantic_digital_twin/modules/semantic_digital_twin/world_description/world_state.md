[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.world_state`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py) (694 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 59 total functions/methods (51 active, 5 test-only, 3 unreferenced)

## Overview

Implements thread-safe numerical storage for DOF states (`WorldState`, `WorldStateEntryView`, `WorldStateView`) backed by a `4 x N` NumPy array (position, velocity, acceleration, jerk), plus version-checked `WorldStateTrajectory` recording.

## Contents

- **Classes:** [`WorldStateEntryView`](#class-worldstateentryview) (10 methods), [`WorldState`](#class-worldstate) (32 methods), [`WorldStateView`](#class-worldstateview) (6 methods), [`WorldStateTrajectory`](#class-worldstatetrajectory) (11 methods)

## Classes

### Class `WorldStateEntryView`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L30-L87`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L30-L87) | **Decorators:** `@dataclass` | **Class references:** 7 prod, 0 test

Returned if you access members in WorldState.

Provides a more convenient interface to the data of a single DOF.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data` | `np.ndarray` | *(required)* | The data for a single DOF, as a view into the WorldState's data array. |
| `lock` | `threading.RLock` | *(required)* | Lock for thread safety.  This should be the same lock instance as the world has. |

#### `WorldStateEntryView.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L49-L51`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L49-L51) (3 LOC)

```python
def __getitem__(self, item: Derivatives) -> float
```

**Explanation:** Reads the scalar float value for derivative `item` (`Derivatives`) from `self.data[item]` while holding `self.lock` (`World._world_lock`).

**Parameters:**
- `item`: `Derivatives`

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldStateEntryView.__setitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L53-L55`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L53-L55) (3 LOC)

```python
def __setitem__(self, key: Derivatives, value: float) -> None
```

**Explanation:** Writes scalar `value` into `self.data[key]` for derivative `key` (`Derivatives`) while holding `self.lock`, mutating the underlying `WorldState` column in place.

**Parameters:**
- `key`: `Derivatives`
- `value`: `float`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldStateEntryView.position`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L58-L59`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L58-L59) (2 LOC)

```python
@property
def position(self) -> float
```

**Explanation:** Property returning the DOF's current position scalar (`self[Derivatives.position]`) under the world lock.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (11 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 11, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:63 (WorldStateEntryView.position)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:260 (WorldState.to_uuid_position_dict)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:265 (WorldState.to_position_dict)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:292 (WorldState.positions)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:368 (WorldState.add_degree_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:359 (WorldState.add_degree_of_freedom)` (+5 more)

#### `WorldStateEntryView.position[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L62-L63`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L62-L63) (2 LOC)

```python
@position.setter
def position(self, value: float)
```

**Explanation:** Property setter writing `value` to the DOF's position slot (`self[Derivatives.position] = value`) under the world lock.

**Parameters:**
- `value`: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (11 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 11, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:59 (WorldStateEntryView.position)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:260 (WorldState.to_uuid_position_dict)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:265 (WorldState.to_position_dict)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:292 (WorldState.positions)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:368 (WorldState.add_degree_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:359 (WorldState.add_degree_of_freedom)` (+5 more)

#### `WorldStateEntryView.velocity`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L66-L67`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L66-L67) (2 LOC)

```python
@property
def velocity(self) -> float
```

**Explanation:** Property returning the DOF's current velocity scalar (`self[Derivatives.velocity]`) under the world lock.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:71 (WorldStateEntryView.velocity)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:296 (WorldState.velocities)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:389 (WorldState.get_variables)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:449 (WorldState.merge_state)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:499 (WorldStateView.velocities)`

#### `WorldStateEntryView.velocity[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L70-L71`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L70-L71) (2 LOC)

```python
@velocity.setter
def velocity(self, value: float)
```

**Explanation:** Property setter writing `value` to the DOF's velocity slot (`self[Derivatives.velocity] = value`) under the world lock.

**Parameters:**
- `value`: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:67 (WorldStateEntryView.velocity)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:296 (WorldState.velocities)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:389 (WorldState.get_variables)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:449 (WorldState.merge_state)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:499 (WorldStateView.velocities)`

#### `WorldStateEntryView.acceleration`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L74-L75`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L74-L75) (2 LOC)

```python
@property
def acceleration(self) -> float
```

**Explanation:** Property returning the DOF's current acceleration scalar (`self[Derivatives.acceleration]`) under the world lock.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:79 (WorldStateEntryView.acceleration)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:300 (WorldState.accelerations)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:393 (WorldState.get_variables)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:450 (WorldState.merge_state)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:504 (WorldStateView.accelerations)`

#### `WorldStateEntryView.acceleration[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L78-L79`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L78-L79) (2 LOC)

```python
@acceleration.setter
def acceleration(self, value: float)
```

**Explanation:** Property setter writing `value` to the DOF's acceleration slot (`self[Derivatives.acceleration] = value`) under the world lock.

**Parameters:**
- `value`: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:75 (WorldStateEntryView.acceleration)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:300 (WorldState.accelerations)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:393 (WorldState.get_variables)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:450 (WorldState.merge_state)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:504 (WorldStateView.accelerations)`

#### `WorldStateEntryView.jerk`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L82-L83`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L82-L83) (2 LOC)

```python
@property
def jerk(self) -> float
```

**Explanation:** Property returning the DOF's current jerk scalar (`self[Derivatives.jerk]`) under the world lock.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:87 (WorldStateEntryView.jerk)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:304 (WorldState.jerks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:397 (WorldState.get_variables)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:451 (WorldState.merge_state)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:509 (WorldStateView.jerks)`

#### `WorldStateEntryView.jerk[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L86-L87`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L86-L87) (2 LOC)

```python
@jerk.setter
def jerk(self, value: float)
```

**Explanation:** Property setter writing `value` to the DOF's jerk slot (`self[Derivatives.jerk] = value`) under the world lock.

**Parameters:**
- `value`: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:83 (WorldStateEntryView.jerk)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:304 (WorldState.jerks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:397 (WorldState.get_variables)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:451 (WorldState.merge_state)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:509 (WorldStateView.jerks)`

### Class `WorldState`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L91-L451`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L91-L451) | **Bases:** `MutableMapping[UUID, WorldStateEntryView]` | **Decorators:** `@dataclass` | **Class references:** 16 prod, 5 test

Tracks the state of all DOF in the world.

Data is stored in a 4xN numpy array, such that it can be used as input for compiled
functions without copying.

This class adds a few convenience methods for manipulating this data.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_world` | `World` | `field(default=None)` |  |
| `_data` | `np.ndarray` | `field(default_factory=lambda: np.zeros((4, 0), dtype=float))` |  |
| `_ids` | `list[UUID]` | `field(default_factory=list)` |  |
| `_index` | `dict[UUID, int]` | `field(default_factory=dict)` |  |
| `version` | `int` | `0` | The version of the state.  This increases whenever a change to the state of the kinematic model is made. Mostly triggered by updating connection values. |
| `state_change_callbacks` | `list[StateChangeCallback]` | `field(default_factory=list, repr=False)` | Callbacks to be called when the state of the world changes. |

#### `WorldState._notify_state_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L127-L134`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L127-L134) (8 LOC)

```python
def _notify_state_change(self, **kwargs) -> None
```

**Explanation:** If you have changed the state of the world, call this function to trigger
necessary events and increase the state version.

**Parameters:**
- `**kwargs`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.version`
- Key calls: `list`, `callback.notify_state_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2234 (World.notify_state_change)`

#### `WorldState.clear`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L136-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L136-L141) (6 LOC)

```python
def clear(self)
```

**Explanation:** Resets the entire `WorldState` under `self.world_lock` to an empty `(4, 0)` float array, clears `self._ids` and `self._index`, and increments `self.version`.

**Implementation Details:**
- Mutates state: `self._data`, `self._ids`, `self._index`, `self.version`
- Key calls: `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2677 (World.clear)`

#### `WorldState._add_dof`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L143-L153`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L143-L153) (11 LOC)

```python
def _add_dof(self, uuid: UUID) -> None
```

**Explanation:** Appends a new DOF identified by `uuid` under `self.world_lock`, recording its column index in `self._ids`/`self._index` and horizontally stacking a zero-initialized `(4, 1)` column onto `self._data`.

**Parameters:**
- `uuid`: `UUID`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._data`
- Key calls: `len`, `self._ids.append`, `np.zeros`, `np.hstack`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:367 (WorldState.add_degree_of_freedom)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:859 (test_compute_state_changes_shape_change_full_snapshot)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1022 (test_merge_state_skips_dofs_missing_in_self)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1024 (test_merge_state_skips_dofs_missing_in_self)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1025 (test_merge_state_skips_dofs_missing_in_self)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1052 (test_world_state_equality_is_order_independent)` (+3 more)

#### `WorldState.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L155-L162`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L155-L162) (8 LOC)

```python
def __getitem__(self, dof_id: UUID) -> WorldStateEntryView
```

**Explanation:** Returns a lock-protected `WorldStateEntryView` over the 4-element column `self._data[:, idx]` for `dof_id`, raising `DofNotInWorldStateError` if `dof_id` is not registered.

**Parameters:**
- `dof_id`: `UUID`

**Returns:** `WorldStateEntryView`

**Implementation Details:**
- Key calls: `DofNotInWorldStateError`, `WorldStateEntryView`
- Raises: `DofNotInWorldStateError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.__setitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L164-L176`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L164-L176) (13 LOC)

```python
def __setitem__(self, dof_id: UUID, value: np.ndarray | WorldStateEntryView) -> None
```

**Explanation:** Overwrites all four derivatives `[position, velocity, acceleration, jerk]` for `dof_id` under `self.world_lock` from a 4-element array or `WorldStateEntryView`. Raises `DofNotInWorldStateError` if unknown or `IncorrectWorldStateValueShapeError` if shape is not `(4,)`.

**Parameters:**
- `dof_id`: `UUID`
- `value`: `np.ndarray | WorldStateEntryView`

**Returns:** `None`

**Implementation Details:**
- Key calls: `DofNotInWorldStateError`, `isinstance`, `np.asarray`, `IncorrectWorldStateValueShapeError`
- Raises: `DofNotInWorldStateError`; `IncorrectWorldStateValueShapeError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.__delitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L178-L188`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L178-L188) (11 LOC)

```python
def __delitem__(self, dof_id: UUID) -> None
```

**Explanation:** Removes `dof_id` from `self._index`, `self._ids`, and `self._data` (via `np.delete(..., axis=1)`) under `self.world_lock`, and rebuilds `self._index` for all remaining columns.

**Parameters:**
- `dof_id`: `UUID`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._data`
- Key calls: `DofNotInWorldStateError`, `self._index.pop`, `self._ids.pop`, `np.delete`, `enumerate`
- Raises: `DofNotInWorldStateError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L190-L192`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L190-L192) (3 LOC)

```python
def __iter__(self) -> Iterator[UUID]
```

**Explanation:** Returns an iterator over the registered DOF `UUID`s (`self._ids`) in column order while acquiring `self.world_lock`.

**Returns:** `Iterator[UUID]`

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L194-L196`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L194-L196) (3 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of DOFs stored in this state (`len(self._ids)`) under `self.world_lock`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L198-L219`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L198-L219) (22 LOC)

```python
def __eq__(self, other: Self) -> bool
```

**Explanation:** Compares two `WorldState` instances for numerical equality regardless of DOF column ordering: checks identical DOF ID sets, aligns `other._data` columns to `self._ids`, and evaluates `np.allclose` (`rtol=1e-8`, `atol=1e-12`, `equal_nan=True`) under `self.world_lock`.

**Parameters:**
- `other`: `Self`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `len`, `set`, `np.allclose`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.keys`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L221-L224`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L221-L224) (4 LOC)

```python
def keys(self) -> list[UUID]
```

**Explanation:** Returns a defensive copy (`list(self._ids)`) of all DOF `UUID`s in column order under `self.world_lock` so callers cannot mutate internal bookkeeping.

**Returns:** `list[UUID]`

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 5, dynamic: 0, tests: 2)
- Cross-package callers: `robokudo/src/robokudo/annotators/storage.py:130 (StorageWriter.update)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:96 (FetchWorldServer.get_payload_as_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:363 (WorldSynchronizer.compute_state_changes)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:463 (WorldSynchronizer._check_state_update)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:176 (ResetStateContextManager.__enter__)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:185 (ResetStateContextManager.__exit__)`
- Test references: `test/robokudo_test/test_camera_replay.py:156 (_snapshot)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1500 (test_state_diff_during_concurrent_dof_add_remove_is_consistent)`

#### `WorldState.items`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L226-L231`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L226-L231) (6 LOC)

```python
def items(self) -> list[tuple[UUID, np.ndarray]]
```

**Explanation:** Returns a list of `(dof_id, column_copy)` pairs for all DOFs in column order under `self.world_lock`. Currently only exercised in tests.

**Returns:** `list[tuple[UUID, np.ndarray]]`

**Implementation Details:**
- Key calls: `self._data[:, self._index[dof_id]].copy`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/coraplex_test/world_snapshot.py:44 (WorldSnapshot.capture)`

#### `WorldState.values`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L233-L235`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L233-L235) (3 LOC)

```python
def values(self) -> list[np.ndarray]
```

**Explanation:** Returns a list of copied 4-element derivative arrays for every DOF in column order under `self.world_lock`. Currently unreferenced in production code.

**Returns:** `list[np.ndarray]`

**Implementation Details:**
- Key calls: `self._data[:, self._index[dof_id]].copy`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L237-L244`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L237-L244) (8 LOC)

```python
def __contains__(self, dof_or_uuid: DegreeOfFreedom | UUID) -> bool
```

**Explanation:** Checks membership of a `DegreeOfFreedom` (via `.id`) or raw `UUID` in `self._index` under `self.world_lock`.

**Parameters:**
- `dof_or_uuid`: `DegreeOfFreedom | UUID`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L246-L254`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L246-L254) (9 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Formats a human-readable string showing each DOF UUID alongside its `[position, velocity, acceleration, jerk]` list under `self.world_lock`.

**Returns:** `str`

**Implementation Details:**
- Key calls: `', '.join`, `list`, `enumerate`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.to_uuid_position_dict`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L256-L260`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L256-L260) (5 LOC)

```python
def to_uuid_position_dict(self) -> dict[uuid.UUID, float]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[uuid.UUID, float]` — A dictionary mapping each degree of freedom id to its current position.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:300 (WorldSynchronizer.on_model_change)`
- Test references: `test/coraplex_test/test_world_snapshot.py:24 (test_restore_resets_degree_of_freedom_positions)`, `test/coraplex_test/test_world_snapshot.py:32 (test_restore_resets_degree_of_freedom_positions)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:202 (TestJoiningAServedWorld.test_joined_world_is_the_served_world)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:201 (TestJoiningAServedWorld.test_joined_world_is_the_served_world)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2426 (WorldUpdateSender.announce_whole_state)` (+2 more)

#### `WorldState.to_position_dict`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L262-L269`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L262-L269) (8 LOC)

```python
def to_position_dict(self) -> dict[PrefixedName, float]
```

**Explanation:** Builds a dictionary mapping each DOF's `PrefixedName` to its scalar position value under `self.world_lock`. Currently unreferenced in production code.

**Returns:** `dict[PrefixedName, float]`

**Implementation Details:**
- Key calls: `self._world.get_degree_of_freedom_by_id`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.world_lock`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L272-L273`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L272-L273) (2 LOC)

```python
@property
def world_lock(self) -> threading.RLock
```

**Explanation:** Property exposing the owning world's reentrant lock (`self._world._world_lock`) used to synchronize all state reads and writes.

**Returns:** `threading.RLock`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (21 sites) (cross-pkg: 0, intra-pkg: 21, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:137 (WorldState.clear)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:144 (WorldState._add_dof)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:156 (WorldState.__getitem__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:167 (WorldState.__setitem__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:179 (WorldState.__delitem__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:191 (WorldState.__iter__)` (+15 more)
- Test references: `test/robokudo_test/test_process.py:352 (TestJoiningSharedWorld.test_objects_of_a_pass_are_published_once_the_world_is_released)`

#### `WorldState.data`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L276-L281`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L276-L281) (6 LOC)

```python
@property
def data(self) -> list[float]
```

**Explanation:** Read-only property returning `self._data.ravel().tolist()`.

**Returns:** `list[float]` — The derivatives of all degrees of freedom as one flat list, one derivative after the other.

**Implementation Details:**
- Key calls: `self._data.ravel().tolist`, `self._data.ravel`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 10)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:105 (WorldStateMapping.from_domain_object)`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:163 (test_world_state_data_and_ids_follow_the_stored_state)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1996 (test_world_state_trajectory)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1997 (test_world_state_trajectory)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1998 (test_world_state_trajectory)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2010 (test_world_state_trajectory)` (+5 more)

#### `WorldState.ids`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L284-L288`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L284-L288) (5 LOC)

```python
@property
def ids(self) -> list[UUID]
```

**Explanation:** Property returning the ordered list of DOF `UUID`s (`self._ids`) corresponding to the columns of `self._data`.

**Returns:** `list[UUID]` — The ids of the degrees of freedom, in column order.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 6, tests: 4)
- Cross-package callers: `cramph/src/cramph/run_start_positions.py:123 (RunStartPositionRecording._remember_positions)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:106 (WorldStateMapping.from_domain_object)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:651 (WorldStateTrajectory.records_degrees_of_freedom_of)`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:162 (test_world_state_data_and_ids_follow_the_stored_state)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1238 (test_world_state_update_serialization_round_trip)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2690 (test_a_model_modification_republishes_the_whole_state)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:3329 (test_a_modification_leaves_as_one_update_with_the_state_written_in_it)`

#### `WorldState.positions`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L291-L292`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L291-L292) (2 LOC)

```python
@property
def positions(self) -> np.ndarray
```

**Explanation:** Property returning the 1D NumPy row of all DOF positions via `self.get_derivative(Derivatives.position)`.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `self.get_derivative`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 8, dynamic: 0, tests: 20)
- Cross-package callers: `cramph/src/cramph/run_start_positions.py:123 (RunStartPositionRecording._remember_positions)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:288 (NoMonitoredTaskApproachingItsGoal._compile_errors)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:604 (StillProgressing._error_slopes)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:419 (CartesianPositionTrajectory.compile_current_point_on_tick)`, `robokudo/src/robokudo/annotators/storage.py:131 (StorageWriter.update)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4832 (MujocoSynchronizer._on_state_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:101 (RerunModelCallback._compile_body_fks)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:180 (TfPublisherModelCallback.compile_tf_expression)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:97 (FetchWorldServer.get_payload_as_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:364 (WorldSynchronizer.compute_state_changes)`, `semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:147 (StateChangeCallback.update_previous_world_state)` (+2 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2235 (PositionWhileRunning.after_tick)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2600 (TestDiffDriveBaseGoal.test_the_first_step_only_turns_the_base)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2602 (TestDiffDriveBaseGoal.test_the_first_step_only_turns_the_base)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:178 (StateRecordedWhileNodeRuns.after_tick)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:225 (test_a_joint_at_its_limit_stays_put_until_its_node_runs)` (+15 more)

#### `WorldState.velocities`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L295-L296`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L295-L296) (2 LOC)

```python
@property
def velocities(self) -> np.ndarray
```

**Explanation:** Property returning the 1D NumPy row of all DOF velocities via `self.get_derivative(Derivatives.velocity)`.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `self.get_derivative`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 12)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:199 (StateVelocityReader.velocities)`, `giskardpy/src/giskardpy/motion_control.py:147 (MotionControl.set_velocity_acceleration_jerk_to_zero)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_end_motion_convergence.py:51 (test_end_motion_abruptness)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:179 (StateRecordedWhileNodeRuns.after_tick)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:241 (test_a_joint_is_at_rest_once_its_node_ended)`, `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:148 (test_two_goals)`, `test/giskardpy_test/test_motion_statechart/test_moving_a_branch.py:179 (_fastest_velocity)` (+7 more)

#### `WorldState.accelerations`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L299-L300`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L299-L300) (2 LOC)

```python
@property
def accelerations(self) -> np.ndarray
```

**Explanation:** Property returning the 1D NumPy row of all DOF accelerations via `self.get_derivative(Derivatives.acceleration)`.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `self.get_derivative`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:148 (MotionControl.set_velocity_acceleration_jerk_to_zero)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:149 (test_two_goals)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:49 (_world_state_matrix)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1408 (TestStopClearsCommands.test_derivatives_are_zeroed)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1414 (TestStopClearsCommands.test_derivatives_are_zeroed)`

#### `WorldState.jerks`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L303-L304`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L303-L304) (2 LOC)

```python
@property
def jerks(self) -> np.ndarray
```

**Explanation:** Property returning the 1D NumPy row of all DOF jerks via `self.get_derivative(Derivatives.jerk)`.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `self.get_derivative`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:149 (MotionControl.set_velocity_acceleration_jerk_to_zero)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:150 (test_two_goals)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:49 (_world_state_matrix)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1409 (TestStopClearsCommands.test_derivatives_are_zeroed)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1415 (TestStopClearsCommands.test_derivatives_are_zeroed)`

#### `WorldState.column_indices`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L306-L321`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L306-L321) (16 LOC)

```python
def column_indices(self, dofs: list[DegreeOfFreedom]) -> list[int]
```

**Explanation:** Resolves a list of `DegreeOfFreedom` objects to their integer column indices in `self._data` under `self.world_lock`, raising `DofNotInWorldStateError` if any DOF is absent. Enables fast vectorized row indexing in tight control/simulation loops.

**Contract (Docstring):** Retrieve the columns of the given degrees of freedom in the state data.

Lets callers that repeatedly read the same degrees of freedom fetch a whole
derivative row and index into it, instead of looking every dof up by id.

> **Note:** The columns are only valid until a degree of freedom is added to or
    removed from the state, which re-lays-out the data.

**Parameters:**
- `dofs`: `list[DegreeOfFreedom]`

**Returns:** `list[int]`

**Implementation Details:**
- Key calls: `DofNotInWorldStateError`
- Raises: `DofNotInWorldStateError` (If a degree of freedom is not part of the state.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 8)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:206 (StateVelocityReader.bind_to_state)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:422 (test_group_publisher_follows_its_joints_through_a_model_change)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:427 (test_group_publisher_follows_its_joints_through_a_model_change)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:697 (test_drive_publisher_follows_its_dofs_through_a_model_change)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:702 (test_drive_publisher_follows_its_dofs_through_a_model_change)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3157 (test_column_indices_locate_the_requested_degrees_of_freedom)` (+3 more)

#### `WorldState.get_derivative`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L323-L328`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L323-L328) (6 LOC)

```python
def get_derivative(self, derivative: Derivatives) -> np.ndarray
```

**Explanation:** Retrieve the data for a whole derivative row.

**Parameters:**
- `derivative`: `Derivatives`

**Returns:** `np.ndarray` — Returns `self._data[derivative, :]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5062 (MujocoSim.take_snapshot)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:292 (WorldState.positions)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:296 (WorldState.velocities)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:300 (WorldState.accelerations)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:304 (WorldState.jerks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:433 (WorldState._apply_control_commands)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:230 (test_a_base_turns_as_fast_towards_a_far_away_yaw_as_towards_a_close_one)`

#### `WorldState.set_derivative`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L330-L337`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L330-L337) (8 LOC)

```python
def set_derivative(self, derivative: Derivatives, new_state: np.ndarray)
```

**Explanation:** Overwrite the data for a whole derivative row.

Assums that the order of the DOFs is consistent.

**Parameters:**
- `derivative`: `Derivatives`
- `new_state`: `np.ndarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4643 (MujocoSynchronizer.restore_world_state)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:431 (WorldState._apply_control_commands)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:428 (WorldState._apply_control_commands)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:236 (test_a_base_turns_as_fast_towards_a_far_away_yaw_as_towards_a_close_one)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:509 (TestCartesianPositionTrajectory.compare_trajectories)`

#### `WorldState.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L339-L348`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L339-L348) (10 LOC)

```python
def __deepcopy__(self, memo)
```

**Explanation:** Create a deep copy of the WorldState.

**Parameters:**
- `memo`

**Returns:** Returns `new_state`.

**Implementation Details:**
- Key calls: `WorldState`, `self._data.copy`, `self._ids.copy`, `self._index.copy`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldState.add_degree_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L350-L368`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L350-L368) (19 LOC)

```python
def add_degree_of_freedom(self, dof: DegreeOfFreedom)
```

**Explanation:** Adds a degree of freedom to the world state, initializing its position to 0 or
the nearest limit.

**Parameters:**
- `dof`: `DegreeOfFreedom`

**Implementation Details:**
- Key calls: `dof.create_variables`, `max`, `min`, `self._add_dof`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1103 (World._add_degree_of_freedom)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:975 (test_spawn_body_with_connections.spawn_shoulder_bodies)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1010 (test_spawn_body_with_connections.spawn_shoulder_bodies)`, `test/semantic_digital_twin_test/test_worlds/test_modification_block_lifecycle.py:44 (test_nested_block_keeps_degree_of_freedom_of_outer_block)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1082 (test_world_state_item_not_set_yet)`

#### `WorldState.get_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L370-L400`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L370-L400) (31 LOC)

```python
def get_variables(self) -> list[FloatVariable]
```

**Explanation:** Collects and returns all symbolic `FloatVariable`s in `positions + velocities + accelerations + jerks` order matching the flattened `WorldState` layout, under `self.world_lock`. Used by `giskardpy` and symbolic expression evaluators.

**Contract (Docstring):** Constructs and returns a list of variables representing the state of the system.

The state is defined in terms of positions, velocities, accelerations, and jerks
for each degree of freedom specified in the current state.

**Returns:** `list[FloatVariable]` — A combined list of variables corresponding to the positions, velocities, accelerations, and jerks for each degree of freedom in the state.

**Implementation Details:**
- Key calls: `self._world.get_degree_of_freedom_by_id`
- Raises: `KeyError` (If a degree of freedom defined in the state does not exist in the `degrees_of_freedom`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `cramph/src/cramph/compiled_tick.py:286 (CompiledTick._compile_pass)`, `giskardpy/src/giskardpy/motion_control.py:193 (MotionControl._compile_qp_controller)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:509 (test_qp_data_symbolic)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:563 (test_two_sided_factory_evaluate_returns_fresh_object)`

#### `WorldState.position_float_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L403-L404`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L403-L404) (2 LOC)

```python
@property
def position_float_variables(self) -> list[FloatVariable]
```

**Explanation:** Property returning the list of position `FloatVariable`s for every DOF in `self._world.degrees_of_freedom`. Used by forward-kinematics compilation and QP motion controllers.

**Returns:** `list[FloatVariable]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 4, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:282 (NoMonitoredTaskApproachingItsGoal._compile_errors)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:597 (StillProgressing._error_slopes)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:413 (CartesianPositionTrajectory.compile_current_point_on_tick)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:96 (RerunModelCallback._compile_body_fks)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:174 (TfPublisherModelCallback.compile_tf_expression)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:163 (CollisionDetectorModelUpdater.compile_collision_fks)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:122 (ForwardKinematicsManager.compile)`

#### `WorldState._apply_control_commands`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L406-L434`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L406-L434) (29 LOC)

```python
def _apply_control_commands(self, commands: np.ndarray, dt: float, derivative: Derivatives)
```

**Explanation:** Writes `commands` into derivative row `derivative` (validating length against `len(self._ids)` and raising `MismatchingCommandLengthError` on mismatch) and Euler-integrates downward from `derivative - 1` to `0` (`state[i] += state[i + 1] * dt`) under `self.world_lock`.

**Contract (Docstring):** Apply control commands to the specified derivative level, and integrate down to
lower derivatives.

**Parameters:**
- `commands`: `np.ndarray` — Control commands to be applied at the specified derivative level. The array length must match the number of free variables in the system.
- `dt`: `float` — Time step used for the integration of lower derivatives.
- `derivative`: `Derivatives` — The derivative level to which the control commands are applied.

**Implementation Details:**
- Key calls: `len`, `MismatchingCommandLengthError`, `self.set_derivative`, `range`, `self.get_derivative`
- Raises: `MismatchingCommandLengthError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2934 (World.apply_control_commands)`

#### `WorldState.merge_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L436-L451`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L436-L451) (16 LOC)

```python
def merge_state(self, other: WorldState)
```

**Explanation:** Copies all four derivative values (`position`, `velocity`, `acceleration`, `jerk`) for every DOF present in `other` into `self`, raising `DofNotInWorldStateError` if `other` contains any DOF missing from `self`.

**Contract (Docstring):** Merges another WorldState into this one, overwriting values for any DOFs that
are present in both states.

If a DOF only exists in the other state, a DofNotInWorldStateError is raised.

**Parameters:**
- `other`: `WorldState`

**Implementation Details:**
- Key calls: `DofNotInWorldStateError`
- Raises: `DofNotInWorldStateError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:622 (ActionTrial._catch_up)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1942 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2765 (World.__deepcopy__)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:1030 (test_merge_state_skips_dofs_missing_in_self)`

### Class `WorldStateView`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L455-L509`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L455-L509) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

A lightweight view on a single time step of the trajectory that offers the same
convenience interface as `WorldState` for per-DOF access.

> **Warning:** It does not own memory; mutation writes through to the parent trajectory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_data` | `np.ndarray` | *(required)* | Multidimensional array containing the recorded world state data.  shape (4, N), view into trajectory. |
| `_ids` | `list[UUID]` | *(required)* | List of DOF ids in column order. |
| `_index` | `dict[UUID, int]` | *(required)* | Maps DOF ids to column indices. |
| `lock` | `threading.RLock` | *(required)* |  |

#### `WorldStateView.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L482-L485`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L482-L485) (4 LOC)

```python
def __getitem__(self, dof_id: UUID) -> WorldStateEntryView
```

**Explanation:** Returns a `WorldStateEntryView` over the 4-element column of a snapshot `WorldStateView` for `dof_id`.

**Parameters:**
- `dof_id`: `UUID`

**Returns:** `WorldStateEntryView`

**Implementation Details:**
- Key calls: `WorldStateEntryView`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldStateView.data`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L488-L489`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L488-L489) (2 LOC)

```python
@property
def data(self) -> np.ndarray
```

**Explanation:** Property returning the underlying `(4, N)` NumPy array of this `WorldStateView` snapshot.

**Returns:** `np.ndarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:51 (WorldStateEntryView.__getitem__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:55 (WorldStateEntryView.__setitem__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:171 (WorldState.__setitem__)`

#### `WorldStateView.positions`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L492-L494`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L492-L494) (3 LOC)

```python
@property
def positions(self) -> np.ndarray
```

**Explanation:** Property returning the position row (`self._data[Derivatives.position, :]`) of this trajectory state view under `self.lock`. Currently only exercised in tests.

**Returns:** `np.ndarray`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (18 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 18)
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2235 (PositionWhileRunning.after_tick)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2600 (TestDiffDriveBaseGoal.test_the_first_step_only_turns_the_base)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2602 (TestDiffDriveBaseGoal.test_the_first_step_only_turns_the_base)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:178 (StateRecordedWhileNodeRuns.after_tick)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:225 (test_a_joint_at_its_limit_stays_put_until_its_node_runs)` (+13 more)

#### `WorldStateView.velocities`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L497-L499`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L497-L499) (3 LOC)

```python
@property
def velocities(self) -> np.ndarray
```

**Explanation:** Property returning the velocity row (`self._data[Derivatives.velocity, :]`) of this trajectory state view under `self.lock`. Currently only exercised in tests.

**Returns:** `np.ndarray`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (8 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Test references: `test/giskardpy_test/test_motion_statechart/test_motion_control.py:179 (StateRecordedWhileNodeRuns.after_tick)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:241 (test_a_joint_is_at_rest_once_its_node_ended)`, `test/giskardpy_test/test_qp/test_position_limits.py:388 (test_joint_driven_to_upper_limit_comes_to_rest_only_on_it)`, `test/giskardpy_test/test_qp/test_position_limits.py:494 (JointMotionRecording.peak_jerk)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:336 (RecordingCommandPublisher.publish)` (+3 more)

#### `WorldStateView.accelerations`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L502-L504`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L502-L504) (3 LOC)

```python
@property
def accelerations(self) -> np.ndarray
```

**Explanation:** Property returning the acceleration row (`self._data[Derivatives.acceleration, :]`) of this trajectory state view under `self.lock`. Currently only exercised in tests.

**Returns:** `np.ndarray`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1408 (TestStopClearsCommands.test_derivatives_are_zeroed)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1414 (TestStopClearsCommands.test_derivatives_are_zeroed)`

#### `WorldStateView.jerks`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L507-L509`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L507-L509) (3 LOC)

```python
@property
def jerks(self) -> np.ndarray
```

**Explanation:** Property returning the jerk row (`self._data[Derivatives.jerk, :]`) of this trajectory state view under `self.lock`. Currently only exercised in tests.

**Returns:** `np.ndarray`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1409 (TestStopClearsCommands.test_derivatives_are_zeroed)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1415 (TestStopClearsCommands.test_derivatives_are_zeroed)`

### Class `WorldStateTrajectory`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L513-L694`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L513-L694) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 14 test

Represents a trajectory of world states over time in a given world.

This class is used to track and manage a sequence of world states at various
timestamps. It provides functionality to append new states to the trajectory, and to
retrieve states or their timing information.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world instance associated with this trajectory. |
| `_ids` | `list[UUID]` | `field(default_factory=list)` | List of DOF ids in column order. |
| `_index` | `dict[UUID, int]` | `field(default_factory=dict)` | Maps DOF ids to column indices. |
| `_times` | `list[float]` | `field(default_factory=list, repr=False)` | List of timestamps corresponding to the recorded world states. |
| `_data` | `list[np.ndarray]` | `field(default_factory=list, repr=False)` | List containing the recorded world state data as numpy arrays.  Each array has shape (4, N). |
| `_times_cache` | `np.ndarray \| None` | `field(default=None, init=False, repr=False)` | Cache for the numpy array of timestamps. |
| `_data_cache` | `np.ndarray \| None` | `field(default=None, init=False, repr=False)` | Cache for the numpy array of world state data. |
| `_world_version` | `int` | `field(init=False)` | The version of the world model at the time of trajectory creation.  All states appended to this trajectory must have the same version as this value. |

#### `WorldStateTrajectory.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L566-L567`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L566-L567) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that captures the current `WorldModelManager.version` into `self._world_version` so subsequent `append` calls can verify structural compatibility.

**Implementation Details:**
- Mutates state: `self._world_version`
- Key calls: `self.world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldStateTrajectory.times`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L570-L577`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L570-L577) (8 LOC)

```python
@property
def times(self) -> np.ndarray
```

**Explanation:** Array of timestamps corresponding to the recorded world states.

**Returns:** `np.ndarray` — Returns `self._times_cache`.

**Implementation Details:**
- Mutates state: `self._times_cache`
- Key calls: `self.world_lock`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 17)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:452 (WorldStateTrajectoryPlotter.has_trajectory_to_plot)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:465 (WorldStateTrajectoryPlotter.plot_trajectory)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_recording_across_recompiles.py:143 (test_the_world_state_recorded_before_a_node_joined_is_kept)`, `test/giskardpy_test/test_motion_statechart/test_recording_across_recompiles.py:164 (test_the_world_state_recorded_before_a_branch_moved_is_kept)`, `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:162 (ErrorTrace.record)`, `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:211 (BalanceRun.translation_settling_time)`, `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:219 (BalanceRun.rotation_settling_time)` (+12 more)

#### `WorldStateTrajectory.data`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L580-L593`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L580-L593) (14 LOC)

```python
@property
def data(self) -> np.ndarray
```

**Explanation:** Multidimensional array containing the recorded world state data.

The first dimension indexes time steps. The second dimension indexes the
derivatives. The third dimension indexes the DOFs.

**Returns:** `np.ndarray`

**Implementation Details:**
- Mutates state: `self._data_cache`
- Key calls: `self.world_lock`, `np.zeros`, `len`, `np.stack`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 12)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:308 (WorldStateTrajectoryPlotter._is_drawn)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:430 (WorldStateTrajectoryPlotter._plot_derivatives)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:509 (TestCartesianPositionTrajectory.compare_trajectories)`, `test/giskardpy_test/test_motion_statechart/test_recording_across_recompiles.py:144 (test_the_world_state_recorded_before_a_node_joined_is_kept)`, `test/giskardpy_test/test_motion_statechart/test_recording_across_recompiles.py:165 (test_the_world_state_recorded_before_a_branch_moved_is_kept)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1996 (test_world_state_trajectory)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1997 (test_world_state_trajectory)` (+7 more)

#### `WorldStateTrajectory.from_world_state`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L596-L613`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L596-L613) (18 LOC)

```python
@classmethod
def from_world_state(cls, state: WorldState, time: float)
```

**Explanation:** Creates an instance of the class using the given world state and timestamp.

**Parameters:**
- `state`: `WorldState` — The current state of the world. Represents the state as an object of type `WorldState`.
- `time`: `float` — The timestamp associated with the state. This represents the specific time as a floating-point value.

**Returns:** An instance of the class created using the provided world state and timestamp.

**Implementation Details:**
- Key calls: `cls`, `state._ids.copy`, `state._index.copy`, `state._data.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:181 (WorldStateTrajectoryPlotter.reset)`
- Test references: `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:84 (_record_trajectory)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:131 (_record_a_few_of_many_joints_moving)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1989 (test_world_state_trajectory)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2056 (test_world_state_trajectory_goes_on_after_adopting_a_model_with_its_degrees_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2070 (test_world_state_trajectory_rejects_a_model_with_other_degrees_of_freedom)`

#### `WorldStateTrajectory.world_lock`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L615-L616`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L615-L616) (2 LOC)

```python
def world_lock(self)
```

**Explanation:** Returns the owning world's reentrant lock (`self.world._world_lock`) for thread-safe trajectory recording and iteration.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:574 (WorldStateTrajectory.times)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:587 (WorldStateTrajectory.data)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:628 (WorldStateTrajectory.append)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:650 (WorldStateTrajectory.records_degrees_of_freedom_of)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:662 (WorldStateTrajectory.adopt_world_model_of)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:672 (WorldStateTrajectory.keys)` (+2 more)

#### `WorldStateTrajectory.append`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L618-L642`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L618-L642) (25 LOC)

```python
def append(self, state: WorldState, time: float)
```

**Explanation:** Appends a copy of `state._data` at timestamp `time` under `self.world_lock`, validating that `state`'s world model version matches `self._world_version` (raising `WrongWorldModelVersion`) and that `time` strictly increases (raising `NonMonotonicTimeError`), then invalidates cached NumPy arrays.

**Contract (Docstring):** Appends a new state and corresponding time to the internal data structure,
ensuring that the time values are monotonically increasing and world model
version consistency is maintained.

**Parameters:**
- `state`: `WorldState` — The current state of the world to append.
- `time`: `float` — The time corresponding to the new state to append. Must be greater than the last time in the series.

**Implementation Details:**
- Mutates state: `self._data_cache`, `self._times_cache`
- Key calls: `self.world_lock`, `state._world.get_world_model_manager`, `WrongWorldModelVersion`, `NonMonotonicTimeError`, `float`, `self._times.append`, `self._data.append`, `state._data.copy`
- Raises: `NonMonotonicTimeError`; `WrongWorldModelVersion`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:277 (WorldStateTrajectoryRecording.after_tick)`

#### `WorldStateTrajectory.records_degrees_of_freedom_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L644-L651`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L644-L651) (8 LOC)

```python
def records_degrees_of_freedom_of(self, state: WorldState) -> bool
```

**Explanation:** Returns `True` iff `state.ids == self._ids` (exact same DOFs in the same column order) under `self.world_lock`.

**Parameters:**
- `state`: `WorldState` — The state to compare the recorded states with.

**Returns:** `bool` — Whether `state` holds the degrees of freedom of the recorded states, in the same order.

**Implementation Details:**
- Key calls: `self.world_lock`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:273 (WorldStateTrajectoryRecording.after_tick)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:664 (WorldStateTrajectory.adopt_world_model_of)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:2059 (test_world_state_trajectory_goes_on_after_adopting_a_model_with_its_degrees_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2080 (test_world_state_trajectory_rejects_a_model_with_other_degrees_of_freedom)`

#### `WorldStateTrajectory.adopt_world_model_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L653-L669`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L653-L669) (17 LOC)

```python
def adopt_world_model_of(self, state: WorldState) -> None
```

**Explanation:** Updates `self._world_version` to match `state._world`'s current model version after verifying `self.records_degrees_of_freedom_of(state)` (raising `WrongWorldModelVersion` otherwise). Allows trajectory recording to continue across non-DOF structural world edits.

**Contract (Docstring):** Take the current model of the world of `state` as the one every appended state
must have.

**Parameters:**
- `state`: `WorldState` — A state of the world model to record from now on.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._world_version`
- Key calls: `self.world_lock`, `state._world.get_world_model_manager`, `self.records_degrees_of_freedom_of`, `WrongWorldModelVersion`
- Raises: `WrongWorldModelVersion` (If `state` does not hold the degrees of freedom of the recorded states, see `records_degrees_of_freedom_of`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:276 (WorldStateTrajectoryRecording.after_tick)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:2060 (test_world_state_trajectory_goes_on_after_adopting_a_model_with_its_degrees_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2082 (test_world_state_trajectory_rejects_a_model_with_other_degrees_of_freedom)`

#### `WorldStateTrajectory.keys`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L671-L673`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L671-L673) (3 LOC)

```python
def keys(self) -> Iterator[float]
```

**Explanation:** Generator yielding recorded timestamps from `self._times` under `self.world_lock`.

**Returns:** `Iterator[float]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.world_lock`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:694 (WorldStateTrajectory.items)`

#### `WorldStateTrajectory.values`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L675-L690`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L675-L690) (16 LOC)

```python
def values(self) -> Iterator[WorldStateView]
```

**Explanation:** Yields state views for every time step.

This method iterates over the available time steps and generates a
`WorldStateView` object for each one. The yielded views represent the state at
that specific time step.

:yield: An iterator of `WorldStateView` objects representing the data at each
    time step.

**Returns:** `Iterator[WorldStateView]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.world_lock`, `range`, `len`, `WorldStateView`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:694 (WorldStateTrajectory.items)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:506 (TestCartesianPositionTrajectory.compare_trajectories)`

#### `WorldStateTrajectory.items`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L692-L694`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py#L692-L694) (3 LOC)

```python
def items(self) -> Iterator[tuple[float, WorldStateView]]
```

**Explanation:** Generator yielding `(time, WorldStateView)` pairs by zipping `self.keys()` and `self.values()` under `self.world_lock`. Currently unreferenced in production code.

**Returns:** `Iterator[tuple[float, WorldStateView]]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.world_lock`, `zip`, `self.keys`, `self.values`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
