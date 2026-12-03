[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.collision_checking.trimesh_collision_detector`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py) (141 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FCLCollisionDetector`, a lightweight `CollisionDetector` backend using `python-fcl` signed-distance queries over body meshes synchronized from `World` transforms.

## Contents

- **Classes:** [`FCLCollisionDetector`](#class-fclcollisiondetector) (4 methods)

## Classes

### Class `FCLCollisionDetector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py:L17-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py#L17-L141) | **Bases:** `CollisionDetector` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collision_manager` | `CollisionManager` | `field(default_factory=CollisionManager, init=False)` | The collision manager from trimesh to handle collision detection. |
| `_last_synced_state` | `int \| None` | `field(default=None, init=False)` | Last synced state version of the world. |
| `_last_synced_model` | `int \| None` | `field(default=None, init=False)` | Last synced model version of the world. |
| `_collision_objects` | `dict[Body, fcl.CollisionObject]` | `field(default_factory=dict, init=False)` | The FCL collision objects for each body in the world. |
| `buffer` | `float` | `field(default=0.05, init=False)` |  |

#### `FCLCollisionDetector.sync_world_model`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py:L44-L65`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py#L44-L65) (22 LOC)

```python
def sync_world_model(self) -> None
```

**Explanation:** Synchronize the collision checker with the current world model.

**Returns:** `None`

**Implementation Details:**
- Key calls: `set`, `self._collision_objects.keys`, `fcl.CollisionObject`, `mesh_to_BVH`, `fcl.Transform`, `body.global_transform.to_np`, `self._world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.sync_world_model) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.sync_world_model`

#### `FCLCollisionDetector.sync_world_state`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py:L67-L79`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py#L67-L79) (13 LOC)

```python
def sync_world_state(self) -> None
```

**Explanation:** Synchronize the collision checker with the current world state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._collision_objects.items`, `coll_obj.setTransform`, `fcl.Transform`, `body.global_transform.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.sync_world_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.sync_world_state`

#### `FCLCollisionDetector.check_collisions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py:L81-L138`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py#L81-L138) (58 LOC)

```python
def check_collisions(self, collision_matrix: CollisionMatrix) -> CollisionCheckingResult
```

**Explanation:** Iterates over each `CollisionCheck` in `collision_matrix.collision_checks`, verifies both bodies are registered in `self._collision_objects` (raising `ValueError` otherwise), and runs `fcl.distance` with nearest-points and signed-distance enabled. For pairs within `collision_check.distance`, computes the unit normal from nearest points and appends a homogeneous `ClosestPoints` record to the returned `CollisionCheckingResult`.

**Contract (Docstring):** Checks for collisions in the current world state.

The collision manager from trimesh returns all collisions, which are then
filtered based on the provided collision matrix. If there are multiple contacts
between two bodies, only the first contact is returned.

**Parameters:**
- `collision_matrix`: `CollisionMatrix` — An optional set of CollisionCheck objects to filter the collisions. If None is provided, all collisions are checked.

**Returns:** `CollisionCheckingResult` — A list of Collision objects representing the detected collisions.

**Implementation Details:**
- Key calls: `CollisionCheckingResult`, `ValueError`, `fcl.DistanceRequest`, `fcl.DistanceResult`, `fcl.distance`, `np.linalg.norm`, `result.append`, `ClosestPoints`, `np.append`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.check_collisions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.check_collisions`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_detectors.py:121 (test_all_collisions)`

#### `FCLCollisionDetector.reset_cache`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py:L140-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/trimesh_collision_detector.py#L140-L141) (2 LOC)

```python
def reset_cache(self)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.reset_cache`):** Reset any caches the collision checker may have.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.reset_cache) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.reset_cache`
