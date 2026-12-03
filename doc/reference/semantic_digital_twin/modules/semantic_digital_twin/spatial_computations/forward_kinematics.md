[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.spatial_computations.forward_kinematics`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py) (228 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ForwardKinematicsManager` (a `ModelChangeCallback`) that caches BFS-composed symbolic `root_T_kse` expressions, compiles vectorized forward kinematics for all `World` entities, and serves fast numeric 4x4 relative transforms via `compute_np`.

## Contents

- **Classes:** [`ForwardKinematicsManager`](#class-forwardkinematicsmanager) (8 methods)

## Classes

### Class `ForwardKinematicsManager`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:L30-L228`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py#L30-L228) | **Bases:** `ModelChangeCallback` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 7 prod, 0 test

Visitor class for collection various forward kinematics expressions in a world
model.

This class is designed to traverse a world, compute the forward kinematics transformations in batches for different
use cases.
1. Efficient computation of forward kinematics between any bodies in the world.
2. Efficient computation of forward kinematics for all bodies with collisions for updating collision checkers.
3. Efficient computation of forward kinematics as position and quaternion, useful for ROS tf.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `compiled_all_fks` | `CompiledFunction` | `field(init=False, repr=False)` |  |
| `forward_kinematics_for_all_bodies` | `np.ndarray` | `field(init=False, repr=False)` | A 2D array containing the stacked forward kinematics expressions for all bodies in the world.  Dimensions are ((number of bodies) * 4) x 4. They are computed in batch for efficiency. |
| `body_id_to_forward_kinematics_idx` | `dict[UUID, int]` | `field(init=False, repr=False)` | Given a body id, returns the index of the first row in `forward_kinematics_for_all_bodies` that corresponds to that body. |
| `root_T_kse_expression_cache` | `dict[UUID, HomogeneousTransformationMatrix]` | `field(init=False, repr=False)` |  |
| `body_id_to_all_fk_index` | `dict[UUID, int]` | `field(init=False, repr=False)` |  |
| `compiled_revision` | `ModelRevision \| None` | `field(init=False, default=None, repr=False)` | The kinematic structure the current expressions were compiled against.  `None` until the first compilation. Lets `matches_world_structure` tell a stale set of expressions from an up-to-date one. |

#### `ForwardKinematicsManager.on_model_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:L75-L82`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py#L75-L82) (8 LOC)

```python
def on_model_change(self, **kwargs)
```

**Explanation:** Model-change callback that exits early on an empty world, otherwise rebuilds `root_T_kse_expression_cache`, clears memoization caches, recompiles the vectorized FK evaluator via `self.compile()`, immediately runs `self.recompute()` so downstream model updaters observe valid poses, and records the compiled model revision.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Mutates state: `self.compiled_revision`
- Key calls: `self._world.get_world_model_manager`, `self.recompute`, `self.compile`, `clear_memoization_cache`, `self.update_root_T_kse_expression_cache`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change`

#### `ForwardKinematicsManager.matches_world_structure`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:L85-L93`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py#L85-L93) (9 LOC)

```python
@property
def matches_world_structure(self) -> bool
```

**Explanation:** Read-only property returning `self.compiled_revision is not None and self.compiled_revision == self._world.get_world_model_manager().revision`.

**Returns:** `bool` — Whether the compiled expressions still describe the world's kinematic structure, i.e. whether recompiling them would produce the same result.

**Implementation Details:**
- Key calls: `self._world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2229 (World.notify_state_change)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2608 (World.update_forward_kinematics)`

#### `ForwardKinematicsManager.update_root_T_kse_expression_cache`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:L95-L107`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py#L95-L107) (13 LOC)

```python
def update_root_T_kse_expression_cache(self)
```

**Explanation:** Traverses `world.kinematic_structure` in breadth-first order from `world.root`, initializing `root` to identity and recursively composing `root_T_parent @ parent_C_child.origin_expression` for every child entity into `self.root_T_kse_expression_cache`.

**Implementation Details:**
- Mutates state: `self.root_T_kse_expression_cache`
- Key calls: `rustworkx.bfs_successors`, `self._world.get_connection`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:78 (ForwardKinematicsManager.on_model_change)`

#### `ForwardKinematicsManager.compile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:L109-L131`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py#L109-L131) (23 LOC)

```python
def compile(self) -> None
```

**Explanation:** Compiles forward kinematics expressions for fast evaluation.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.body_id_to_all_fk_index`, `self.compiled_all_fks`
- Key calls: `enumerate`, `self.compiled_all_fks.bind_args_to_memory_view`, `all_fks.compile`, `VariableParameters.from_lists`, `Matrix.vstack`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:80 (ForwardKinematicsManager.on_model_change)`

#### `ForwardKinematicsManager.recompute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:L133-L140`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py#L133-L140) (8 LOC)

```python
def recompute(self) -> None
```

**Explanation:** Clears cache and recomputes all forward kinematics.

Should be called after a state update.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.forward_kinematics_for_all_bodies`
- Key calls: `self.compiled_all_fks.evaluate`, `clear_memoization_cache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:81 (ForwardKinematicsManager.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2231 (World.notify_state_change)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2610 (World.update_forward_kinematics)`

#### `ForwardKinematicsManager.compose_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:L143-L168`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py#L143-L168) (26 LOC)

```python
@copy_memoize
def compose_expression(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> HomogeneousTransformationMatrix
```

**Explanation:** Returns the symbolic `HomogeneousTransformationMatrix` from `root` to `tip`: uses `root_T_kse_expression_cache[tip.id]` in O(1) when `root == world.root`, otherwise splits the path via `compute_split_chain_of_connections(root, tip)` and multiplies inverse `root_chain` expressions followed by `tip_chain` expressions under `CasadiLock()`.

**Parameters:**
- `root`: `KinematicStructureEntity` — The root KinematicStructureEntity in the kinematic chain. It determines the starting point of the forward kinematics calculation.
- `tip`: `KinematicStructureEntity` — The tip KinematicStructureEntity in the kinematic chain. It determines the endpoint of the forward kinematics calculation.

**Returns:** `HomogeneousTransformationMatrix` — An expression representing the computed forward kinematics of the tip KinematicStructureEntity relative to the root KinematicStructureEntity.

**Implementation Details:**
- Key calls: `CasadiLock`, `HomogeneousTransformationMatrix`, `connection.origin_expression.inverse`, `fk.dot`, `self._world.compute_split_chain_of_connections`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2572 (World.compose_forward_kinematics_expression)`

#### `ForwardKinematicsManager.compute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:L170-L188`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py#L170-L188) (19 LOC)

```python
def compute(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> HomogeneousTransformationMatrix
```

**Explanation:** Compute the forward kinematics from the root KinematicStructureEntity to the tip
KinematicStructureEntity.

Calculate the transformation matrix representing the pose of the tip
KinematicStructureEntity relative to the root KinematicStructureEntity.

**Parameters:**
- `root`: `KinematicStructureEntity` — Root KinematicStructureEntity for which the kinematics are computed.
- `tip`: `KinematicStructureEntity` — Tip KinematicStructureEntity to which the kinematics are computed.

**Returns:** `HomogeneousTransformationMatrix` — Transformation matrix representing the relative pose of the tip KinematicStructureEntity with respect to the root KinematicStructureEntity.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `self.compute_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2559 (World.compute_forward_kinematics)`

#### `ForwardKinematicsManager.compute_np`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:L191-L228`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py#L191-L228) (38 LOC)

```python
@memoize
def compute_np(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> NpMatrix4x4
```

**Explanation:** Computes the numeric 4x4 transform `root_T_tip` in O(1) from the pre-evaluated `forward_kinematics_for_all_bodies` buffer indexed by `body_id_to_all_fk_index`, returning `np.eye(4)` when both are world root, direct slices when one is world root, or `invert_numeric_matrix(map_T_root) @ map_T_tip` otherwise.

**Contract (Docstring):** Computes the forward kinematics from the root body to the tip body, root_T_tip.

This method computes the transformation matrix representing the pose of the tip
body relative to the root body, expressed as a numpy ndarray.

**Parameters:**
- `root`: `KinematicStructureEntity` — Root body for which the kinematics are computed.
- `tip`: `KinematicStructureEntity` — Tip body to which the kinematics are computed.

**Returns:** `NpMatrix4x4` — Transformation matrix representing the relative pose of the tip body with respect to the root body.

**Implementation Details:**
- Key calls: `np.eye`, `HomogeneousTransformationMatrix.invert_numeric_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:187 (ForwardKinematicsManager.compute)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2591 (World.compute_forward_kinematics_np)`
