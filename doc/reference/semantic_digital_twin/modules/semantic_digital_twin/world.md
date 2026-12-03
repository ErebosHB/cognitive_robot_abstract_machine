[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.world`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py) (2941 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 6 classes, 1 top-level functions, 152 total functions/methods (136 active, 6 test-only, 10 unreferenced)

## Overview

Core `World` container and orchestration module managing the kinematic tree (`rustworkx.PyDAG`), forward kinematics (`ForwardKinematicsManager`), transactional structural edits (`WorldModelManager` / `modify_world()`), DOF state (`WorldState`), collision detection hooks, semantic annotations, and state/model change callbacks.

> **Module docstring:** The world: its kinematic structure, its state and the modifications made to it.

## Contents

- **Top-Level Functions:** [`atomic_world_modification`](#atomic_world_modification)
- **Classes:** [`ResetStateContextManager`](#class-resetstatecontextmanager) (2 methods), [`WorldStateBatchContextManager`](#class-worldstatebatchcontextmanager) (2 methods), [`WorldModelUpdateContextManager`](#class-worldmodelupdatecontextmanager) (2 methods), [`ModelRevision`](#class-modelrevision) (0 methods), [`WorldModelManager`](#class-worldmodelmanager) (5 methods), [`World`](#class-world) (138 methods)

## Top-Level Functions

### `atomic_world_modification`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L387-L445`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L387-L445) (59 LOC)

```python
def atomic_world_modification(func=None, modification: type[WorldModification]=None)
```

**Explanation:** Decorator factory that wraps primitive `World` structural mutation methods so each invocation is enforced as atomic and recorded as a `WorldModification` instance of type `modification`. Supports both bare (`@atomic_world_modification`) and parameterized (`@atomic_world_modification(modification=...)`) invocation by returning `_decorate` when `func` is `None`.

**Contract (Docstring):** Decorator for ensuring atomicity in world modification operations.

This decorator ensures that no other atomic world modification is in progress when the decorated function is executed.
It records the function call along with its arguments for potential replay or tracking purposes.
If an operation is attempted when the world is locked, it raises an appropriate exception.

Raises:
    AtomicWorldModificationNotAtomic: If the world is already locked during the execution of another atomic operation.

**Parameters:**
- `func` = `None`
- `modification`: `type[WorldModification]` = `None`

**Implementation Details:**
- Key calls: `_decorate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1020 (World._add_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1061 (World._add_kinematic_structure_entity)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1089 (World._add_degree_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1165 (World._add_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1192 (World._add_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1240 (World._remove_connection)` (+7 more)

#### `atomic_world_modification.<locals>._decorate`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L399-L440`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L399-L440) (42 LOC)

```python
def _decorate(func)
```

**Explanation:** Inspects the signature of the wrapped `World` mutation method `func` via `inspect.signature` and constructs the `functools.wraps`-preserved `wrapper` closure that enforces atomicity and records calls into the active `WorldModelModificationBlock`.

**Parameters:**
- `func`

**Returns:** `func`, wrapped so that each call is recorded as a `modification`.

**Implementation Details:**
- Key calls: `inspect.signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `atomic_world_modification` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `atomic_world_modification._decorate.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L406-L438`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L406-L438) (33 LOC)

```python
@wraps(func)
def wrapper(current_world: World, *args, **kwargs)
```

**Explanation:** Guards and records a single atomic structural mutation on `current_world`. It verifies that no other atomic modification is already active (else raises `AtomicWorldModificationNotAtomic`) and that a `modify_world()` context is open (else raises `MissingWorldModificationContextError`), sets `_current_active_atomic_world_modification`, binds positional/keyword/default arguments via `sig.bind_partial` to instantiate `modification.from_kwargs(...)`, executes `func` inside a `try/finally` that clears the active flag, and appends the recorded modification to `current_model_modification_block` only if `func` succeeded.

**Contract (Docstring):** Call `func` on `current_world` and record the call as a modification of
that world.

**Parameters:**
- `current_world`: `World`
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `current_world.get_world_model_manager().current_model_modification_block.append`, `current_world.get_world_model_manager`, `func`, `modification.from_kwargs`, `bound_args.pop`, `dict`, `bound.apply_defaults`, `sig.bind_partial`, `MissingWorldModificationContextError`, `AtomicWorldModificationNotAtomic`
- Raises: `AtomicWorldModificationNotAtomic`; `MissingWorldModificationContextError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `atomic_world_modification._decorate` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `ResetStateContextManager`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L147-L196`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L147-L196) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A context manager for resetting the state of a given `World` instance.

On leaving the context, even through an exception, every degree of freedom still in
the world gets back the state it had on entering, and the state change is notified.
A degree of freedom added inside the context keeps its state, having none to go back
to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world whose state is reset. |
| `degree_of_freedom_ids_on_entering` | `list[UUID]` | `field(default_factory=list, init=False, repr=False)` | The degrees of freedom of the world when the context was entered, in the order of the columns of `state_on_entering`. |
| `state_on_entering` | `npt.NDArray[np.float64]` | `field(init=False, repr=False)` | The state of every degree of freedom when the context was entered, one column each. |

#### `ResetStateContextManager.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L175-L177`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L175-L177) (3 LOC)

```python
def __enter__(self) -> None
```

**Explanation:** Captures a snapshot of the world's current degree-of-freedom ordering and numerical state array on context entry. It stores `self.world.state.keys()` in `degree_of_freedom_ids_on_entering` and copies the 2D NumPy array `self.world.state._data` into `state_on_entering` so mutations inside the `with` block can later be rolled back without aliasing.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.degree_of_freedom_ids_on_entering`, `self.state_on_entering`
- Key calls: `self.world.state._data.copy`, `self.world.state.keys`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ResetStateContextManager.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L179-L196`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L179-L196) (18 LOC)

```python
def __exit__(self, exc_type: type | None, exc_val: Exception | None, exc_tb: type | None) -> None
```

**Explanation:** Restores the saved numerical state of every degree of freedom that was present on context entry and triggers `self.world.notify_state_change()`, even if an exception occurred inside the block. If the DOF key ordering is unchanged, it overwrites `self.world.state._data[:]` in place in one slice assignment; if the kinematic model changed inside the context and shifted column indices, it falls back to restoring each surviving DOF column by UUID while leaving newly added DOFs untouched.

**Parameters:**
- `exc_type`: `type | None`
- `exc_val`: `Exception | None`
- `exc_tb`: `type | None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.world.notify_state_change`, `self.world.state.keys`, `enumerate`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `WorldStateBatchContextManager`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L200-L249`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L200-L249) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Context manager collapsing many state changes of a `World` into a single
notification.

Writing a whole configuration one degree of freedom at a time otherwise recomputes
the forward kinematics and notifies every observer once per degree of freedom, which
turns one logical change into a burst of individual ones.

A batch interrupted by an error still announces what it wrote before the error,
because that state is already live and staying silent would leave the forward
kinematics and every observer stale.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `publish_changes` | `bool` | `True` | Whether the single notification of this batch publishes the changes it collected. |
| `world` | `World` | `field(kw_only=True, repr=False)` | The world whose state changes are collected. |

#### `WorldStateBatchContextManager.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L224-L232`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L224-L232) (9 LOC)

```python
def __enter__(self) -> WorldStateBatchContextManager
```

**Explanation:** Opens or nests a state-change notification batch on `self.world` by incrementing `_state_change_batch_depth`. On outermost entry (`depth == 0`), it records `self.publish_changes` on `_state_change_batch_publishes_changes`; nested entries must match that flag or `MismatchingPublishChangesAttribute` is raised to prevent conflicting publication semantics within one coalesced batch.

**Returns:** `WorldStateBatchContextManager`

**Implementation Details:**
- Key calls: `MismatchingPublishChangesAttribute`
- Raises: `MismatchingPublishChangesAttribute`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldStateBatchContextManager.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L234-L249`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L234-L249) (16 LOC)

```python
def __exit__(self, exc_type: type | None, exc_val: Exception | None, exc_tb: type | None) -> None
```

**Explanation:** Decrements `_state_change_batch_depth` and, upon exiting the outermost batch (`depth == 0`), resets the batch tracking flags and emits a single coalesced `self.world.notify_state_change(publish_changes=...)` if any state update was recorded during the block. This flush runs even when the block terminates with an exception because mutated state values are already live in `WorldState` and leaving forward kinematics or observers stale would corrupt downstream queries.

**Parameters:**
- `exc_type`: `type | None`
- `exc_val`: `Exception | None`
- `exc_tb`: `type | None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.world.notify_state_change`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `WorldModelUpdateContextManager`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L253-L384`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L253-L384) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Context manager for updating the state of a given `World` instance.

This class manages that updates to the world within the context of this class only
trigger recomputations after all desired updates have been performed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `publish_changes` | `bool` | `True` | Whether to publish the changes made to the world after exiting the context. |
| `world` | `World` | `field(kw_only=True, repr=False)` | The world to manage updates for. |
| `_id` | `UUID` | `field(default_factory=uuid.uuid4)` | Unique identifier for this context manager instance, used to track active world model updates. |

#### `WorldModelUpdateContextManager.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L277-L297`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L277-L297) (21 LOC)

```python
def __enter__(self)
```

**Explanation:** Acquires the reentrant `self.world._world_lock` and registers this context manager's unique `_id` in `self.world._model_manager._active_world_model_update_context_manager_ids`, enabling nested `modify_world()` blocks. It enforces consistent `publish_changes` flags across nested contexts (raising `MismatchingPublishChangesAttribute` on mismatch) and sets `world.world_is_being_modified = True` so atomic world modifications are permitted.

**Implementation Details:**
- Key calls: `model_manager._active_world_model_update_context_manager_ids.append`, `MismatchingPublishChangesAttribute`, `self.world._world_lock.acquire`
- Raises: `MismatchingPublishChangesAttribute`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldModelUpdateContextManager.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L299-L384`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L299-L384) (86 LOC)

```python
def __exit__(self, exc_type, exc_val, exc_tb)
```

**Explanation:** Completes or aborts a `modify_world()` transaction while preserving publication ordering across threads. On exception, it unregisters `_id`, invalidates `World` memoization caches, and at the outermost level discards pending publications and any partially recorded `current_model_modification_block`, wrapping non-empty partial mutations in `PartiallyAppliedWorldModificationError` so callers know structural rollback did not occur. On normal outermost exit, it prunes orphaned DOFs via `delete_orphaned_dofs()`, either notifies state changes (for empty modification blocks) or commits the `WorldModelModificationBlock` and invokes `_notify_model_change()`, and finally acquires `publishing_in_order()` before releasing `_world_lock` and flushing deferred network publications.

**Parameters:**
- `exc_type`
- `exc_val`
- `exc_tb`

**Implementation Details:**
- Key calls: `model_manager._active_world_model_update_context_manager_ids.remove`, `clear_memoization_cache`, `model_manager.pending_publications.clear`, `WorldModelModificationBlock`, `len`, `PartiallyAppliedWorldModificationError`, `self.world.delete_orphaned_dofs`, `self.world.notify_state_change`, `model_manager.model_modification_blocks.append`, `self.world._notify_model_change` (+3 more)
- Raises: `PartiallyAppliedWorldModificationError`; `exc_val`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ModelRevision`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L449-L470`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L449-L470) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 7 prod, 0 test

Identifies one state of the kinematic structure.

Two revisions comparing equal mean the structure has not changed in between, so
anything derived from it - compiled forward kinematics, for example - is still
valid.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `version` | `int` | *(required)* | `WorldModelManager.version`, which only advances when a modification block ends. |
| `modifications_in_open_block` | `int` | *(required)* | How many modifications the currently open block has recorded so far.  Distinguishes revisions *within* a still-open block, where `version` cannot yet have advanced. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldModelManager`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L474-L608`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L474-L608) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Manages the world model version and modification blocks.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `version` | `int` | `0` | The version of the model.  This increases whenever a change to the kinematic model is made. Mostly triggered by adding/removing bodies and connections. |
| `model_modification_blocks` | `list[WorldModelModificationBlock]` | `field(default_factory=list, repr=False, kw_only=True)` | All atomic modifications applied to the world.  Tracked by @atomic_world_modification. The field itself is a list of lists. The outer lists indicates when to trigger the model/state change callbacks. The inner list is a block of modifications where change callbacks must not be called in between. |
| `version_at_last_clear` | `int \| None` | `field(default=None, kw_only=True)` | The version the world was at when `World.clear` last emptied the history, or `None` if it never did.  The history cannot roll back to it or any earlier version. |
| `current_model_modification_block` | `WorldModelModificationBlock` | `field(default_factory=WorldModelModificationBlock, repr=False, init=False)` | The current modification block called within one context of @atomic_world_modification. |
| `model_change_callbacks` | `list[ModelChangeCallback]` | `field(default_factory=list, repr=False, init=False)` | Callbacks to be called when the model of the world changes. |
| `_active_world_model_update_context_manager_ids` | `list[UUID]` | `field(init=False, default_factory=list, repr=False)` | List of active world model managers currently modifying this world. |
| `_current_modifications_will_be_published` | `bool \| None` | `field(init=False, default=None)` | Indicates if the current modifications will be published via a synchronizer.  If None, then there are no active contexts. |
| `pending_publications` | `list[Callable[[], None]]` | `field(init=False, default_factory=list, repr=False)` | Network publications deferred while the world is being modified.  They are flushed (executed) only after `_world_lock` has been released, so that what they describe is complete by the time it leaves this process. |
| `_publication_order_lock` | `threading.RLock` | `field(init=False, default_factory=threading.RLock, repr=False)` | Serializes the publications leaving this world.  Reentrant, because flushing the deferred publications holds it while each of them publishes. |

#### `WorldModelManager.publishing_in_order`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L559-L568`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L559-L568) (10 LOC)

```python
@contextmanager
def publishing_in_order(self) -> Iterator[None]
```

**Explanation:** Claim the turn of the caller in the stream of publications of this world.

A modification claims its turn before it releases `_world_lock`, so a thread
that was waiting for that lock cannot announce the state it then reads before
the model change it belongs to has been published.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:93 (FetchWorldServer.get_payload_as_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:78 (Synchronizer.publishing_in_order)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:378 (WorldModelUpdateContextManager.__exit__)`

#### `WorldModelManager.has_open_modification`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L571-L575`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L571-L575) (5 LOC)

```python
@property
def has_open_modification(self) -> bool
```

**Explanation:** Whether a `World.modify_world` block of this world has not ended yet.

**Returns:** `bool` — Returns `bool(self._active_world_model_update_context_manager_ids)`.

**Implementation Details:**
- Key calls: `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2225 (World.notify_state_change)`

#### `WorldModelManager.revision`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L578-L585`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L578-L585) (8 LOC)

```python
@property
def revision(self) -> ModelRevision
```

**Explanation:** Returns a `ModelRevision` value object combining the committed `self.version` counter with the number of modifications currently buffered in `self.current_model_modification_block`. Downstream caches such as `cramph.compiler.StatechartCompiler` and forward-kinematics managers compare revisions to detect structural changes both across committed blocks and mid-transaction inside an open `modify_world()` block.

**Returns:** `ModelRevision` — An identifier for the current state of the kinematic structure.

**Implementation Details:**
- Key calls: `ModelRevision`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 5, tests: 0)
- Cross-package callers: `cramph/src/cramph/compiler.py:260 (StatechartCompiler._world_revision)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:82 (ForwardKinematicsManager.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:92 (ForwardKinematicsManager.matches_world_structure)`

#### `WorldModelManager.update_model_version_and_notify_callbacks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L587-L595`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L587-L595) (9 LOC)

```python
def update_model_version_and_notify_callbacks(self, **kwargs) -> None
```

**Explanation:** Notifies the system of a model change and updates necessary states, caches, and
forward kinematics expressions while also triggering registered callbacks for
model changes.

**Parameters:**
- `**kwargs`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.version`
- Key calls: `list`, `callback.notify_model_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2244 (World._notify_model_change)`

#### `WorldModelManager.flush_pending_publications`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L597-L608`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L597-L608) (12 LOC)

```python
def flush_pending_publications(self) -> None
```

**Explanation:** Execute and clear all publications that were deferred during a world
modification.

Must be called *after* `_world_lock` is released, so that the modification the
publications describe is complete.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.pending_publications`
- Key calls: `publish`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:384 (WorldModelUpdateContextManager.__exit__)`

### Class `World`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L615-L2941`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L615-L2941) | **Bases:** `HasSimulatorProperties` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 50 test

A class representing the world.

The world manages a set of kinematic structure entities and connections represented
as a tree-like graph. The nodes represent kinematic structure entities in the world,
and the edges represent joins between them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kinematic_structure` | `rx.PyDAG[KinematicStructureEntity]` | `field(default_factory=lambda: rx.PyDAG(multigraph=False), kw_only=True, repr=False)` | The kinematic structure of the world.  The kinematic structure is a tree shaped directed graph where the nodes represent kinematic structure entities  in the world, and the edges represent connections between them. |
| `semantic_annotations` | `list[SemanticAnnotation]` | `field(default_factory=list, repr=False)` | All semantic annotations the world is aware of. |
| `degrees_of_freedom` | `list[DegreeOfFreedom]` | `field(default_factory=list)` | All degrees of freedom in the world. |
| `actuators` | `list[Actuator]` | `field(default_factory=list)` | All actuators in the world. |
| `state` | `WorldState` | `field(init=False)` | 2d array where rows are derivatives and columns are dof values for that derivative. |
| `world_is_being_modified` | `bool` | `False` | Is set to True, when a world.modify_world context is used. |
| `_state_change_batch_depth` | `int` | `field(default=0, init=False, repr=False)` | How many nested `batch_state_changes` contexts are currently open. |
| `_state_change_batch_has_collected_change` | `bool` | `field(default=False, init=False, repr=False)` | Whether a state change was notified while the current batch is open. |
| `_state_change_batch_publishes_changes` | `bool` | `field(default=True, init=False, repr=False)` | The `publish_changes` the currently open batch was entered with. |
| `name` | `str \| None` | `None` | Name of the world.  May act as default namespace for all bodies and semantic annotations in the world which do not have a prefix. |
| `collision_manager` | `CollisionManager` | `field(init=False)` | Class that manages collision detection related stuff for this world. |
| `mesh_decomposer` | `MeshDecomposer \| None` | `field(default_factory=VHACDMeshDecomposer, kw_only=True)` | Decomposer used by the Bullet collision detector to split non-convex meshes into convex parts.  Defaults to VHACD; pass `None` to skip decomposition (non-convex meshes will then be treated as their convex hulls). |
| `_current_active_atomic_world_modification` | `Callable \| None` | `field(init=False, default=None)` | The function that is currently atomically modifying the world and hence locking it.  This acts like a flag that indicates if an atomic world operation is currently being executed. See `atomic_world_modification` for more information. |
| `_id` | `UUID` | `field(init=False, default_factory=uuid.uuid4)` | Unique identifier for this world instance. |
| `_model_manager` | `WorldModelManager` | `field(default_factory=WorldModelManager, repr=False)` | Manages the world model version and modification blocks. |
| `_forward_kinematic_manager` | `ForwardKinematicsManager` | `field(init=False, default=None, repr=False)` | Manages forward kinematics computations for the world. |
| `_world_entity_hash_table` | `dict` | `field(init=False, default_factory=dict)` | Lookup table to get a world entity by its hash. |
| `_world_lock` | `threading.RLock` | `field(default_factory=threading.RLock, init=False, repr=False)` | Lock used to prevent multiple threads from modifying the world at the same time. |

#### `World.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L746-L755`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L746-L755) (10 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the core runtime subsystems attached to a newly constructed `World` dataclass: creates an empty `WorldState(_world=self)`, constructs `ForwardKinematicsManager(_world=self)`, creates a `CollisionManager` backed by `BulletCollisionDetector` (configured with `self.mesh_decomposer`, defaulting to VHACD), and registers the collision manager with the world via `add_to_world()`.

**Implementation Details:**
- Mutates state: `self._forward_kinematic_manager`, `self.collision_manager`, `self.state`
- Key calls: `self.collision_manager.add_to_world`, `CollisionManager`, `BulletCollisionDetector`, `ForwardKinematicsManager`, `WorldState`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2687 (World.clear)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:83 (PR2Tester.__post_init__)`

#### `World.create_with_root_body`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L758-L771`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L758-L771) (14 LOC)

```python
@classmethod
def create_with_root_body(cls, root_body_name: str='map', prefix: str | None=None) -> World
```

**Explanation:** Creates a new instance of the World class with a root body.

**Parameters:**
- `root_body_name`: `str` = `'map'` — The root body's name.
- `prefix`: `str | None` = `None` — Optional namespace prefix for the root body's name.

**Returns:** `World` — Returns `world`.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_body`, `World`, `Body`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 93)
- Intra-package callers: `semantic_digital_twin/scripts/new_robot_integration_helper.py:22 (<module>)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:279 (GraspClutter6DScene.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:603 (USDStageParser._create_world_with_root_body)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:57 (ApartmentEnvironment.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:773 (KitchenEnvironment.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:164 (WorldSpecification.create_world)`
- Test references: `test/conftest.py:940 (building_floor)`, `test/conftest.py:948 (multi_story_building)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1210 (test_elevator_navigation_needs_doors_that_can_open)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1232 (test_elevator_navigation_needs_a_cabin_that_can_move)`, `test/experiments_test/confidence_aware_eql/test_confidence_model.py:22 (familiar_kitchen_objects)` (+88 more)

#### `World.force_root_name`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L773-L780`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L773-L780) (8 LOC)

```python
def force_root_name(self, name: PrefixedName) -> None
```

**Explanation:** Rename the world's root body.

**Parameters:**
- `name`: `PrefixedName` — The new name for the root body.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.modify_world`, `self.root.update_name`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:111 (test_force_root_name_renames_the_root_body)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:120 (test_force_root_name_preserves_root_identity_and_children)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:132 (test_force_root_name_records_an_attribute_update_modification)`

#### `World.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L782-L783`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L782-L783) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash combining `id(self)` and `self._model_manager.version`. Including the model version in the hash allows `krrood.patterns.caching.memoize` caches on `World` methods to key naturally on structural revisions while keeping distinct `World` instances separate.

**Implementation Details:**
- Key calls: `hash`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L785-L786`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L785-L786) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Formats a concise human-readable summary of the world displaying its class name, structural model version, and numerical state version as `World v{model_version}.{state_version}.` for logging and diagnostics.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L788-L802`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L788-L802) (15 LOC)

```python
def validate(self) -> bool
```

**Explanation:** Validate the world.

The world must be a tree.

**Returns:** `bool` — True if the world is valid, raises a WorldValidationError otherwise.

**Implementation Details:**
- Key calls: `self._validate_dofs`, `rx.is_weakly_connected`, `WorldIsNotATreeError`, `len`, `self.is_empty`
- Raises: `WorldIsNotATreeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 15)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2252 (World._notify_model_change)`
- Test references: `test/conftest.py:934 (kitchen_world)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:195 (TestSingleModelParsing.test_body_is_named_after_model_and_link)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:248 (TestJointParsing.test_revolute_joint_becomes_revolute_connection)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:309 (TestJointParsing.test_prismatic_joint_becomes_prismatic_connection)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:334 (TestWorldParsing.test_world_has_a_root_of_its_own)` (+10 more)

#### `World._validate_dofs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L804-L809`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L804-L809) (6 LOC)

```python
def _validate_dofs(self)
```

**Explanation:** Verifies kinematic graph integrity by checking that `self.used_degrees_of_freedom` (the union of DOFs referenced by all connections and actuators) matches `set(self.degrees_of_freedom)`. Raises `WorldContainsOrphanedDegreeOfFreedom` if any registered DOF is unreferenced or if a referenced DOF is missing from `degrees_of_freedom`.

**Implementation Details:**
- Key calls: `set`, `WorldContainsOrphanedDegreeOfFreedom`
- Raises: `WorldContainsOrphanedDegreeOfFreedom`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:801 (World.validate)`

#### `World.used_degrees_of_freedom`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L813-L819`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L813-L819) (7 LOC)

```python
@property
def used_degrees_of_freedom(self) -> set[DegreeOfFreedom]
```

**Explanation:** The degrees of freedom a connection uses or an actuator drives.

**Returns:** `set[DegreeOfFreedom]` — Returns `{dof for connection in self.connections for dof in connection.dofs} | {dof for actuator in self.actuators for dof in actuator.dofs}`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:805 (World._validate_dofs)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2259 (World.delete_orphaned_dofs)`

#### `World.root`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L823-L840`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L823-L840) (18 LOC)

```python
@property
@memoize
def root(self) -> KinematicStructureEntity | None
```

**Explanation:** Returns the unique root `KinematicStructureEntity` of the world's kinematic tree (the single node in `self.kinematic_structure` with `in_degree == 0`), or `None` when the world is empty. Raises `WorldHasNoUniqueRootError` if zero or multiple rootless nodes exist; this is the single most heavily used cross-package `World` property across `coraplex`, `giskardpy`, `cramph`, `robokudo`, `segmind`, and `experiments` for anchoring reference frames and building transforms.

**Contract (Docstring):** The root of the world is the unique node with in-degree 0.

**Returns:** `KinematicStructureEntity | None` — The root of the world.

**Implementation Details:**
- Key calls: `len`, `WorldHasNoUniqueRootError`, `self.kinematic_structure.in_degree`, `self.is_empty`
- Raises: `WorldHasNoUniqueRootError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (154 sites) (cross-pkg: 154, intra-pkg: 110, dynamic: 307, tests: 1501)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:214 (PlaceSettingObject.target_location)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:456 (FailureHandlingDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:329 (GarmiCleanUpDemonstration.populate_scene)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:471 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:387 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:254 (MilkTransportDemonstration._milk_pose_on)` (+148 more)
- Intra-package callers: `semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:33 (load_non_convex_mesh)`, `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:70 (remove_root_and_move_children_into_new_worlds)`, `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:68 (remove_root_and_move_children_into_new_worlds)`, `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:130 (parse_fbx_file_to_world_mapping_daos)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:143 (ArtVipDatasetLoader.load)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:377 (GazeboParser.merge_at_pose)` (+104 more)
- Test references: `test/conftest.py:343 (cylinder_bot_world)`, `test/conftest.py:519 (cylinder_bot_diff_world)`, `test/conftest.py:552 (world_with_urdf_factory)`, `test/conftest.py:693 (_apartment_world_setup)`, `test/conftest.py:699 (_apartment_world_setup)` (+1496 more)

#### `World.active_degrees_of_freedom`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L843-L852`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L843-L852) (10 LOC)

```python
@property
def active_degrees_of_freedom(self) -> list[DegreeOfFreedom]
```

**Explanation:** Collects and returns a deduplicated, insertion-ordered list of all active `DegreeOfFreedom` instances by iterating through `connection.active_dofs` across `self.connections` using `dict.fromkeys`. Used cross-package by `giskardpy` (`MotionControl` / `QPController`) and `coraplex` to determine the controllable DOF set.

**Contract (Docstring):** The deduplicated, order-preserving list of active degrees of freedom across all
connections.

**Returns:** `list[DegreeOfFreedom]`

**Implementation Details:**
- Key calls: `list`, `dict.fromkeys`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 10, tests: 37)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:179 (MotionControl._compile_qp_controller)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:277 (velocity_convergence_expression)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:565 (EndMotion.build_artifacts)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:911 (TestCartesianTasks.test_end_motion_waits_for_convergence)`, `test/giskardpy_test/test_motion_statechart/test_moving_a_branch.py:284 (test_the_speed_at_rest_given_to_a_motion_control_decides_when_the_robot_is_at_rest)`, `test/giskardpy_test/test_qp/test_dof_limits.py:54 (_single_dof)`, `test/giskardpy_test/test_qp/test_dof_limits.py:226 (test_braking_that_does_not_fit_the_horizon_raises)`, `test/giskardpy_test/test_qp/test_dof_limits.py:475 (test_degree_of_freedom_with_jerk_limit_has_no_jerk_cost_by_default)` (+32 more)

#### `World.passive_degrees_of_freedom`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L855-L866`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L855-L866) (12 LOC)

```python
@property
def passive_degrees_of_freedom(self) -> list[DegreeOfFreedom]
```

**Explanation:** The deduplicated, order-preserving list of passive degrees of freedom across all
connections.

**Returns:** `list[DegreeOfFreedom]` — Returns `list(dict.fromkeys((dof for connection in self.connections for dof in connection.passive_dofs)))`.

**Implementation Details:**
- Key calls: `list`, `dict.fromkeys`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World.regions`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L869-L873`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L869-L873) (5 LOC)

```python
@property
def regions(self) -> list[Region]
```

**Explanation:** Read-only property returning `self.get_kinematic_structure_entity_by_type(Region)`.

**Returns:** `list[Region]` — A list of all regions in the world.

**Implementation Details:**
- Key calls: `self.get_kinematic_structure_entity_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 5, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2670 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:271 (VizMarkerPublisher.on_model_change)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:67 (test_placement_sampler_regions_are_annotated_and_attached_at_their_resolved_pose)`, `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:101 (test_gripper_exclusion_zone_is_annotated_and_attached_at_the_bodys_resolved_position)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:606 (TestFactories.test_calculate_supporting_surface)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_polygons.py:134 (TestGraphOfConvexPolygons.test_from_world_grows_at_least_one_region)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_polygons.py:141 (TestGraphOfConvexPolygons.test_no_region_contains_the_obstacle)` (+2 more)

#### `World.robot_bodies_with_collision`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L876-L883`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L876-L883) (8 LOC)

```python
@property
def robot_bodies_with_collision(self) -> list[Body]
```

**Explanation:** Queries all `AbstractRobot` semantic annotations registered in the world (imported lazily to avoid circular dependencies) and flattens their `bodies_with_collision` lists into a single `list[Body]`. Used by collision avoidance and scene reasoning components that distinguish robot collision geometry from environment geometry.

**Returns:** `list[Body]`

**Implementation Details:**
- Key calls: `self.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 1)
- Cross-package callers: `segmind/src/segmind/detectors/base.py:283 (AbstractDetector.bodies_left_out)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:374 (AllowNonRobotCollisions._update)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2623 (SemanticEnvironmentAnnotation.obstacle_entities)`
- Test references: `test/segmind_test/test_detectors/test_robot_bodies.py:279 (test_an_object_is_not_contained_in_the_robot)`

#### `World.robot_body_to_robot_mapping`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L886-L893`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L886-L893) (8 LOC)

```python
@property
def robot_body_to_robot_mapping(self) -> dict[Body, AbstractRobot]
```

**Explanation:** Builds a dictionary mapping every `Body` belonging to an `AbstractRobot` semantic annotation in the world back to its owning `AbstractRobot` instance. Lazily imports `AbstractRobot` to keep `world.py` decoupled from `robots.robot_parts` at module load time.

**Returns:** `dict[Body, AbstractRobot]`

**Implementation Details:**
- Key calls: `self.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3448 (MujocoBuilder._build_contact_exclusions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:135 (CollisionGroupConsumer.update_collision_groups)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_apartment_reasoning.py:536 (test_a_robot_in_the_apartment_is_left_alone)`

#### `World.bodies`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L896-L900`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L896-L900) (5 LOC)

```python
@property
def bodies(self) -> list[Body]
```

**Explanation:** Returns all `Body` entities currently in the kinematic graph by delegating to `self.get_kinematic_structure_entity_by_type(Body)`. Widely queried across `experiments`, `robokudo`, and `segmind` for scene summaries, ROS frame resolution, and event detection.

**Returns:** `list[Body]` — A list of all bodies in the world.

**Implementation Details:**
- Key calls: `self.get_kinematic_structure_entity_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 17, dynamic: 40, tests: 199)
- Cross-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:147 (KitchenSceneSummary.from_world)`, `robokudo/src/robokudo/utils/ros_frames.py:50 (find_bodies_for_ros_frame)`, `robokudo/src/robokudo/utils/ros_frames.py:55 (find_bodies_for_ros_frame)`, `segmind/src/segmind/detectors/base.py:166 (AbstractDetector.on_tick)`, `segmind/src/segmind/episode_segmenter.py:58 (EpisodeSegmentation.detect_holes)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2652 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2645 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2634 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:80 (RerunModelCallback._compile_body_fks)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:120 (RerunModelCallback._log_model)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:235 (RerunAdapter._log_state)` (+11 more)
- Test references: `test/conftest.py:1319 (kitchen_environment_fixture)`, `test/conftest.py:1308 (kitchen_environment_fixture)`, `test/conftest.py:1297 (kitchen_environment_fixture)`, `test/conftest.py:1286 (kitchen_environment_fixture)`, `test/conftest.py:1275 (kitchen_environment_fixture)` (+194 more)

#### `World.bodies_with_collision`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L903-L904`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L903-L904) (2 LOC)

```python
@property
def bodies_with_collision(self) -> list[Body]
```

**Explanation:** Filters `self.bodies` to those whose `has_collision()` method returns `True`, yielding all bodies that carry collision geometry. Used across `coraplex` demos, `experiments`, `giskardpy`'s `SelfCollisionMatrixInterface`, and `segmind` detectors.

**Returns:** `list[Body]`

**Implementation Details:**
- Key calls: `b.has_collision`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 16, dynamic: 6, tests: 49)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:321 (MontessoriScene.build_world)`, `experiments/src/experiments/robocasa_kitchen_demo.py:329 (_spawn_robot_and_prepare_pick_up)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:129 (SelfCollisionMatrixInterface.dye_all_bodies_white_transparent)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:142 (SelfCollisionMatrixInterface.bodies)`, `segmind/src/segmind/detectors/base.py:274 (AbstractDetector.bodies_outside_end_effectors)`, `segmind/src/segmind/detectors/base.py:306 (AbstractDetector.get_relation)` (+1 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3460 (MujocoBuilder._build_contact_exclusions)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:683 (RoboCasaDatasetLoader._apply_object_semantics)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:151 (CollisionDetectorModelUpdater.compile_collision_fks)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:152 (CollisionGroupConsumer.update_collision_groups)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:181 (CollisionMatrix.create_all_checks)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:164 (AvoidAllCollisions._update)` (+10 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:2113 (test_attached_self_collision_avoid_stick)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:2178 (test_avoid_self_collision_specific_link)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:2386 (test_avoid_collision_box_between_3_boxes)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:276 (_closest_contact_with)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:319 (test_buffer_zone_scaling_sent_to_the_server_shrinks_the_buffer_zone_near_the_goal)` (+44 more)

#### `World.bodies_topologically_sorted`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L907-L912`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L907-L912) (6 LOC)

```python
@property
def bodies_topologically_sorted(self) -> list[Body]
```

**Explanation:** Filters `self.kinematic_structure_entities_topologically_sorted` to retain only `Body` instances in parent-before-child kinematic tree order. Used when exporting or processing rigid bodies in an order where every parent link precedes its children.

**Returns:** `list[Body]`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2667 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2930 (MujocoBuilder._end_build)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:89 (CenterLocalGeometryAndPreserveWorldPose._apply)`

#### `World.connections_topologically_sorted`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L915-L919`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L915-L919) (5 LOC)

```python
@property
def connections_topologically_sorted(self) -> list[Connection]
```

**Explanation:** Returns all `Connection` edges in parent-before-child topological order by taking `kse.parent_connection` for every node after the root in `self.kinematic_structure_entities_topologically_sorted[1:]`. Useful for kinematic traversals and forward-pass serialization that require ancestor joints before descendant joints.

**Returns:** `list[Connection]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2673 (MultiSimBuilder.build_world)`

#### `World.kinematic_structure_entities`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L922-L926`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L922-L926) (5 LOC)

```python
@property
def kinematic_structure_entities(self) -> list[KinematicStructureEntity]
```

**Explanation:** Returns a list of every `KinematicStructureEntity` node (such as `Body` and `Region` instances) stored in the `rustworkx.PyDAG` `self.kinematic_structure` via `list(self.kinematic_structure.nodes())`. Used across packages to enumerate all spatial frames present in the world.

**Returns:** `list[KinematicStructureEntity]` — A list of all bodies in the world.

**Implementation Details:**
- Key calls: `list`, `self.kinematic_structure.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 14, dynamic: 14, tests: 128)
- Cross-package callers: `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:175 (WorldDescriptorBootstrapAnnotator._remove_merged_descriptor_entities)`, `robokudo/src/robokudo/annotators/world_updating.py:64 (WorldUpdatingAnnotator.update)`
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:59 (remove_root_and_move_children_into_new_worlds)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:373 (TFPublisher.create_with_ignore_existing_tf)`, `semantic_digital_twin/src/semantic_digital_twin/exceptions.py:442 (WorldIsNotATreeError.error_message)`, `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:69 (WorldMapping.from_domain_object)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:76 (ForwardKinematicsManager.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:116 (ForwardKinematicsManager.compile)` (+8 more)
- Test references: `test/coraplex_test/test_demonstrations.py:262 (test_real_run_does_not_merge_the_scene_into_a_world_that_has_it)`, `test/coraplex_test/test_demonstrations.py:270 (test_real_run_does_not_merge_the_scene_into_a_world_that_has_it)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1405 (test_a_search_leaves_the_world_as_it_found_it)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1416 (test_a_search_leaves_the_world_as_it_found_it)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:478 (control_loop)` (+123 more)

#### `World.kinematic_structure_entities_topologically_sorted`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L929-L937`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L929-L937) (9 LOC)

```python
@property
def kinematic_structure_entities_topologically_sorted(self) -> list[KinematicStructureEntity]
```

**Explanation:** Return a list of all kinematic_structure_entities in the world, sorted
topologically.

**Returns:** `list[KinematicStructureEntity]` — Returns `[self.kinematic_structure[index] for index in indices]`.

**Implementation Details:**
- Key calls: `rx.topological_sort`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:910 (World.bodies_topologically_sorted)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:918 (World.connections_topologically_sorted)`

#### `World.connections`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L940-L944`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L940-L944) (5 LOC)

```python
@property
def connections(self) -> list[Connection]
```

**Explanation:** Returns a list of all `Connection` edges stored in `self.kinematic_structure` via `list(self.kinematic_structure.edges())`. Frequently traversed across `giskardpy`, `coraplex`, and `semantic_digital_twin` adapters to inspect joints, DOFs, and kinematic links.

**Returns:** `list[Connection]` — A list of all connections in the world.

**Implementation Details:**
- Key calls: `list`, `self.kinematic_structure.edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 35, dynamic: 19, tests: 124)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:407 (Giskard._controlled_joints_sanity_check)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:199 (MotionStatechartNode.compute_world_access)`, `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:167 (WorldDescriptorBootstrapAnnotator._remove_merged_descriptor_entities)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2064 (MujocoSingleJoint._mimicked_joint_name)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3349 (MujocoBuilder._transmission_for_degree_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4069 (MujocoActuatorSpawner._spawn_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4340 (MujocoSynchronizer._joint_backed_connections)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4435 (MujocoSynchronizer._read_measured_positions)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4542 (MujocoSynchronizer._actuator_controls)` (+29 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:431 (test_park_arms_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:196 (test_park_arms_multi)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:114 (gripper_open_check)`, `test/coraplex_test/test_plan/test_failure_recovery.py:134 (GripperIsOpen.on_tick)`, `test/giskardpy_test/test_motion_statechart/test_gripper.py:218 (test_gripper_speed_cap_limits_the_finger_joints)` (+119 more)

#### `World.controlled_connections`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L947-L953`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L947-L953) (7 LOC)

```python
@property
def controlled_connections(self) -> list[ActiveConnection]
```

**Explanation:** A subset of the robot's connections that are controlled by a controller.

**Returns:** `list[ActiveConnection]` — Returns `[connection for connection in self.connections if connection.is_controlled]`.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/giskardpy_test/test_motion_statechart/test_motion_control.py:215 (test_a_joint_at_its_limit_stays_put_until_its_node_runs)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:229 (test_a_joint_is_at_rest_once_its_node_ended)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:254 (test_a_goal_that_depends_on_no_degree_of_freedom_is_an_empty_problem)`, `test/giskardpy_test/test_qp/test_dof_limits.py:74 (_directional_bounds_at)`, `test/giskardpy_test/test_qp/test_dof_limits.py:277 (_peak_acceleration_moving_to)` (+4 more)

#### `World.semantic_annotations_topologically_sorted`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L956-L961`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L956-L961) (6 LOC)

```python
@property
def semantic_annotations_topologically_sorted(self) -> list[SemanticAnnotation]
```

**Explanation:** Return a list of all semantic annotations in the world, sorted topologically
based on their dependencies.

**Returns:** `list[SemanticAnnotation]` — Returns `self._topologically_sort_semantic_annotations(self.semantic_annotations)`.

**Implementation Details:**
- Key calls: `self._topologically_sort_semantic_annotations`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World._topologically_sort_semantic_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L963-L1005`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L963-L1005) (43 LOC)

```python
def _topologically_sort_semantic_annotations(self, annotations: list[SemanticAnnotation]) -> list[SemanticAnnotation]
```

**Explanation:** Orders a list of `SemanticAnnotation` objects so that any annotation referenced by another appears before its dependent using Kahn's in-degree topological sorting algorithm over each annotation's `_referenced_semantic_annotations()` intersected with the input set. Raises `SemanticAnnotationCircularDependencyError` if a dependency cycle prevents all annotations from being emitted; used during world merging and serialization replay.

**Contract (Docstring):** Sort semantic annotations in topological order based on their dependencies.
Annotations with no dependencies come first, followed by annotations that depend
on them.

**Parameters:**
- `annotations`: `list[SemanticAnnotation]` — List of semantic annotations to sort.

**Returns:** `list[SemanticAnnotation]` — Sorted list of semantic annotations in dependency order.

**Implementation Details:**
- Key calls: `len`, `SemanticAnnotationCircularDependencyError`, `no_dependency_queue.pop`, `sorted_annotations.append`, `dependency_map[annotation].remove`, `no_dependency_queue.append`, `annotation._referenced_semantic_annotations`, `set`
- Raises: `SemanticAnnotationCircularDependencyError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:961 (World.semantic_annotations_topologically_sorted)`

#### `World.add_connection`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1008-L1018`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1008-L1018) (11 LOC)

```python
def add_connection(self, connection: Connection) -> None
```

**Explanation:** Adds a `Connection` and its endpoint `parent` and `child` entities to the world inside an active `modify_world()` context. First validates via `_raise_error_if_belongs_to_other_world` that the connection does not belong to another `World`, then—if not already present—ensures both `parent` and `child` are added via `add_kinematic_structure_entity` before invoking the atomic `_add_connection` helper. Extensively used across `coraplex`, `experiments`, and `robokudo` to assemble kinematic trees.

**Contract (Docstring):** Add a connection and the entities it connects to the world.

**Parameters:**
- `connection`: `Connection` — The connection to add.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.is_connection_in_world`, `self.add_kinematic_structure_entity`, `self._add_connection`, `self._raise_error_if_belongs_to_other_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (14 sites) (cross-pkg: 14, intra-pkg: 49, dynamic: 12, tests: 408)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:366 (MontessoriScene._stand_the_board)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:404 (MontessoriScene._stand_piece)`, `coraplex/src/coraplex/training_environments/training_environment.py:207 (MoveToReachTrainingEnvironment.setup_world)`, `coraplex/src/coraplex/training_environments/training_environment.py:200 (MoveToReachTrainingEnvironment.setup_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:64 (_build_hsrb_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:62 (_build_hsrb_world)` (+8 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:238 (FBXParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:549 (GazeboParser.attach_unjointed_link)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:562 (GazeboParser.attach_unjointed_link)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:338 (GraspClutter6DScene._add_world_frame)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:409 (GraspClutter6DScene._create_object_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2657 (MultiSimBuilder.build_world)` (+43 more)
- Test references: `test/conftest.py:285 (mini_world)`, `test/conftest.py:340 (cylinder_bot_world)`, `test/conftest.py:327 (cylinder_bot_world)`, `test/conftest.py:458 (self_collision_bot_world)`, `test/conftest.py:445 (self_collision_bot_world)` (+403 more)

#### `World._add_connection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1021-L1034`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1021-L1034) (14 LOC)

```python
@atomic_world_modification(modification=AddConnectionModification)
def _add_connection(self, connection: Connection)
```

**Explanation:** Adds a connection to the kinematic structure.

The method updates the connection instance to associate it with the current
world instance and reflects the connection in the kinematic structure. Do not
call this function directly, use add_connection instead.

**Parameters:**
- `connection`: `Connection` — The connection to be added to the kinematic structure.

**Implementation Details:**
- Key calls: `self.kinematic_structure.add_edge`, `connection.add_to_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1018 (World.add_connection)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:358 (test_design_09_failed_atomic_modification_is_not_recorded)`

#### `World.add_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1036-L1040`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1036-L1040) (5 LOC)

```python
def add_body(self, body: KinematicStructureEntity)
```

**Explanation:** Convenience wrapper around `add_kinematic_structure_entity(body)` that registers a `Body` (or any `KinematicStructureEntity`) node in the kinematic graph. Widely called across `experiments`, `giskardpy` tools, and `robokudo` camera mounts when constructing scenes.

**Parameters:**
- `body`: `KinematicStructureEntity`

**Implementation Details:**
- Key calls: `self.add_kinematic_structure_entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 15, dynamic: 4, tests: 166)
- Cross-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:196 (RelationalCircuitExperimentObject2D.spawn)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:109 (SelfCollisionMatrixInterface.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:116 (SelfCollisionMatrixInterface.load_urdf)`, `robokudo/src/robokudo/io/camera_interface.py:258 (CameraInterface._standalone_mount)`, `robokudo/src/robokudo/io/camera_interface.py:255 (CameraInterface._standalone_mount)`, `robokudo/src/robokudo/io/camera_interface.py:418 (CameraInterface._register_camera)` (+3 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:211 (FBXParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:337 (GraspClutter6DScene._add_world_frame)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:408 (GraspClutter6DScene._create_object_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2654 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2636 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:473 (Sage10kObject.create_in_world)` (+9 more)
- Test references: `test/conftest.py:309 (cylinder_bot_world)`, `test/conftest.py:498 (cylinder_bot_diff_world)`, `test/conftest.py:760 (_elevator_world_setup)`, `test/conftest.py:832 (_simple_apartment_setup)`, `test/cramph_test/test_executor/test_pacer.py:101 (test_stepped_simulation_pacer_advances_the_physics_one_cycle_per_sleep)` (+161 more)

#### `World.add_region`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1042-L1046`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1042-L1046) (5 LOC)

```python
def add_region(self, region: KinematicStructureEntity)
```

**Explanation:** Convenience wrapper around `add_kinematic_structure_entity(region)` for adding a `Region` entity (a spatial volume without rigid-body dynamics) to the world's kinematic structure.

**Parameters:**
- `region`: `KinematicStructureEntity`

**Implementation Details:**
- Key calls: `self.add_kinematic_structure_entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:837 (HasSupportingSurface.calculate_supporting_surface)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1092 (HasSupportingSurface.spawn_bounding_boxes_as_region)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:233 (test_tf_publisher_with_Regions)`, `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:188 (test_visualization_marker_regions_are_transparent)`, `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:407 (test_region_markers_are_stamped_like_the_frames_they_share_a_name_with)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:690 (test_planar_free_space_uses_the_supporting_surface_as_search_space)`

#### `World.add_kinematic_structure_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1048-L1059`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1048-L1059) (12 LOC)

```python
def add_kinematic_structure_entity(self, kinematic_structure_entity: KinematicStructureEntity)
```

**Explanation:** Registers a `KinematicStructureEntity` node in the world if it is not already present, after verifying via `_raise_error_if_belongs_to_other_world` that it is not owned by a different `World`. Delegates the actual graph insertion, ID registration, and modification-history recording to the atomic `_add_kinematic_structure_entity` method.

**Contract (Docstring):** Add a kinematic_structure_entity to the world if it does not exist already.

**Parameters:**
- `kinematic_structure_entity`: `KinematicStructureEntity` — The kinematic_structure_entity to add.

**Implementation Details:**
- Key calls: `self.is_kinematic_structure_entity_in_world`, `self._add_kinematic_structure_entity`, `self._raise_error_if_belongs_to_other_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 28, dynamic: 5, tests: 251)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:365 (MontessoriScene._stand_the_board)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:403 (MontessoriScene._stand_piece)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_world.py:106 (attach_sponge)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:269 (GazeboParser.parse_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:490 (GazeboParser.parse_model)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py:41 (MeshParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:674 (ProcTHORParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py:51 (create_hsrb_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:241 (URDFParser.create_world)` (+22 more)
- Test references: `test/conftest.py:1219 (kitchen_environment_fixture)`, `test/coraplex_test/conftest.py:368 (simulated_hsrb)`, `test/coraplex_test/test_bowl_and_cup.py:139 (add_cylinder)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2080 (add_cup)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2167 (cup_held_tilted)` (+246 more)

#### `World._add_kinematic_structure_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1062-L1075`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1062-L1075) (14 LOC)

```python
@atomic_world_modification(modification=AddKinematicStructureEntityModification)
def _add_kinematic_structure_entity(self, kinematic_structure_entity: KinematicStructureEntity)
```

**Explanation:** Add a kinematic_structure_entity to the world.

Do not call this function directly, use add_kinematic_structure_entity instead.

**Parameters:**
- `kinematic_structure_entity`: `KinematicStructureEntity` — The kinematic_structure_entity to add.

**Implementation Details:**
- Key calls: `self.kinematic_structure.add_node`, `kinematic_structure_entity.add_to_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1059 (World.add_kinematic_structure_entity)`

#### `World.add_degree_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1077-L1087`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1077-L1087) (11 LOC)

```python
def add_degree_of_freedom(self, dof: DegreeOfFreedom) -> None
```

**Explanation:** Adds degree of freedom in the world.

This is used to register DoFs that are not created by the world, but are part of
the world model.

**Parameters:**
- `dof`: `DegreeOfFreedom` — The degree of freedom to register.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.is_degree_of_freedom_in_world`, `self._add_degree_of_freedom`, `self._raise_error_if_belongs_to_other_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (29 sites) (cross-pkg: 0, intra-pkg: 29, dynamic: 2, tests: 35)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:322 (URDFParser.parse_joint)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:239 (SoftTrunk.build_piecewise_constant_curvature)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:238 (SoftTrunk.build_piecewise_constant_curvature)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:360 (SoftTrunk.build_cosserat)`, `semantic_digital_twin/src/semantic_digital_twin/testing.py:98 (world_setup)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2195 (World.move_branch_to_new_world)` (+23 more)
- Test references: `test/giskardpy_test/conftest.py:296 (_make_prismatic_world)`, `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:160 (test_joint_goal)`, `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:147 (test_joint_goal)`, `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:465 (world_with_revolute_joints)`, `test/giskardpy_test/test_motion_statechart/test_json_parsing.py:134 (test_executing_json_parsed_statechart)` (+30 more)

#### `World._add_degree_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1090-L1104`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1090-L1104) (15 LOC)

```python
@atomic_world_modification(modification=AddDegreeOfFreedomModification)
def _add_degree_of_freedom(self, dof: DegreeOfFreedom) -> None
```

**Explanation:** Adds a degree of freedom to the current system and initializes its state.

This method modifies the internal state of the system by adding a new degree of
freedom (DOF). It sets the initial position of the DOF based on its configured
lower and upper position limits, ensuring it respects both constraints. The DOF
is then added to the list of degrees of freedom in the system.

**Parameters:**
- `dof`: `DegreeOfFreedom` — The degree of freedom to be added to the system.

**Returns:** `None` — None

**Implementation Details:**
- Key calls: `self.degrees_of_freedom.append`, `self.state.add_degree_of_freedom`, `dof.add_to_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1087 (World.add_degree_of_freedom)`

#### `World.add_semantic_annotation`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1106-L1117`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1106-L1117) (12 LOC)

```python
def add_semantic_annotation(self, semantic_annotation: SemanticAnnotation) -> None
```

**Explanation:** Adds a `SemanticAnnotation` to the world's annotation registry if not already present, guarding against cross-world ownership with `_raise_error_if_belongs_to_other_world` and delegating mutation and history recording to `_add_semantic_annotation`. Heavily used across `coraplex`, `experiments`, and `robokudo` to attach domain-level semantics (robots, cameras, furniture, objects) to kinematic entities.

**Contract (Docstring):** Adds a semantic annotation to the current list of semantic annotations if it
doesn't already exist.

**Parameters:**
- `semantic_annotation`: `SemanticAnnotation` — The semantic annotation instance to be added. Its name must be unique within the current context.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._add_semantic_annotation`, `self.is_semantic_annotation_in_world`, `self._raise_error_if_belongs_to_other_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 19, dynamic: 6, tests: 90)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:117 (build_world)`, `coraplex/src/coraplex/testing.py:139 (setup_world)`, `experiments/src/experiments/robocasa_kitchen_demo.py:365 (_spawn_robot_and_prepare_pick_up)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:209 (RelationalCircuitExperimentObject2D.spawn)`, `robokudo/src/robokudo/io/camera_interface.py:430 (CameraInterface._register_camera)`, `robokudo/src/robokudo/io/sensor_world.py:128 (RecordedCameraWorld._create_world)` (+2 more)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:130 (parse_fbx_file_to_world_mapping_daos)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:141 (ArtVipDatasetLoader.load)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:412 (GraspClutter6DScene._create_object_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:122 (PartNetMobilityDatasetLoader._apply_semantics_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:213 (ProcthorDoor._add_double_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:529 (ProcthorRoom.add_to_world)` (+13 more)
- Test references: `test/conftest.py:802 (_elevator_world_setup)`, `test/conftest.py:987 (multi_story_building.add_level)`, `test/coraplex_test/test_approach_sequence.py:71 (boxed_pr2_world)`, `test/coraplex_test/test_approach_sequence.py:174 (test_a_body_without_collision_is_approached_from_the_clearance_alone)`, `test/coraplex_test/test_bowl_grasping.py:63 (bowl)` (+85 more)

#### `World.add_semantic_annotation_recursively`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1119-L1146`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1119-L1146) (28 LOC)

```python
def add_semantic_annotation_recursively(self, semantic_annotation: SemanticAnnotation) -> None
```

**Explanation:** Introspects a `SemanticAnnotation`'s dataclass fields using `DataclassOnlyIntrospector`, recursively adding any nested `SemanticAnnotation` instances (both single fields and `CollectionKind.ELEMENT_SEQUENCE` containers) before adding the parent annotation itself. Adding child dependencies first guarantees that the recorded `WorldModelModificationBlock` replays cleanly without dangling references.

**Contract (Docstring):** Recursively adds a semantic annotation to the current list of semantic
annotations if it doesn't already exist. Recursively traverses the semantic
annotation's fields and adds any nested semantic annotations as well. Fields are
added to the world first to ensure a valid modification history.

**Parameters:**
- `semantic_annotation`: `SemanticAnnotation` — The semantic annotation instance to be added. Its name must be unique within the current context.

**Returns:** `None`

**Implementation Details:**
- Recursive implementation.
- Key calls: `self._add_semantic_annotation`, `introspector.discover`, `getattr`, `isinstance`, `self.add_semantic_annotation_recursively`, `DataclassOnlyIntrospector`, `self.is_semantic_annotation_in_world`, `self._raise_error_if_belongs_to_other_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 5, dynamic: 0, tests: 5)
- Cross-package callers: `experiments/src/experiments/querying.py:201 (build_executor)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:295 (SoftTrunk.build_piecewise_constant_curvature)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:423 (SoftTrunk.build_cosserat)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:96 (WorldReasoner._hold_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:52 (MinimalRobot.from_branch_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1408 (AbstractRobot.from_branch_in_world)`
- Test references: `test/conftest.py:741 (_apartment_world_setup)`, `test/coraplex_test/test_container_actions.py:56 (pr2_at_drawer)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:222 (_handle_annotation)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:125 (FurnitureUnderTest.annotate)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:136 (FurnitureUnderTest.apply)`

#### `World.add_semantic_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1148-L1163`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1148-L1163) (16 LOC)

```python
def add_semantic_annotations(self, semantic_annotations: list[SemanticAnnotation]) -> None
```

**Explanation:** Batch helper that iterates over a list of `SemanticAnnotation` instances and registers each one by calling `self.add_semantic_annotation()`. Used across `coraplex` demos and `experiments` scripts to bulk-register scene semantics within a single `modify_world()` block.

**Contract (Docstring):** Adds a list of semantic annotations to the current list of semantic annotations
if they don't already exist.

**Parameters:**
- `semantic_annotations`: `list[SemanticAnnotation]` — The list of semantic annotations to be added.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_semantic_annotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 1, dynamic: 1, tests: 16)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:316 (GarmiCleanUpDemonstration.populate_scene)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:423 (MontessoriScene._stand_piece)`, `experiments/src/experiments/querying.py:200 (build_executor)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:66 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:58 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:64 (main)` (+1 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2630 (KitchenEnvironment._build_environment_rooms)`
- Test references: `test/conftest.py:735 (_apartment_world_setup)`, `test/coraplex_test/test_bowl_and_cup.py:186 (kitchen_with_filled_drawer)`, `test/coraplex_test/test_bowl_grasping.py:146 (pr2_and_bowl)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:134 (robot_setup)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:442 (physically_simulated_block_context)` (+11 more)

#### `World._add_semantic_annotation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1166-L1173`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1166-L1173) (8 LOC)

```python
@atomic_world_modification(modification=AddSemanticAnnotationModification)
def _add_semantic_annotation(self, semantic_annotation: SemanticAnnotation)
```

**Explanation:** The atomic method that adds a semantic annotation to the current list of
semantic annotations.

**Parameters:**
- `semantic_annotation`: `SemanticAnnotation`

**Implementation Details:**
- Key calls: `hash`, `self.semantic_annotations.append`, `semantic_annotation.add_to_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1117 (World.add_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1146 (World.add_semantic_annotation_recursively)`

#### `World.add_actuator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1175-L1190`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1175-L1190) (16 LOC)

```python
def add_actuator(self, actuator: Actuator) -> None
```

**Explanation:** Adds an actuator in the world.

This is used to register Actuators that are not created by the world, but are
part of the world model.

**Parameters:**
- `actuator`: `Actuator` — The actuator to register.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._add_actuator`, `AlreadyBelongsToAWorldError`
- Raises: `AlreadyBelongsToAWorldError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 12)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:481 (AbstractRobotPart._add_servo)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:552 (AddActuatorModification.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:583 (RemoveActuatorModification.revert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:68 (_servoed_rover)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:167 (add_pendulum)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_servos.py:173 (_servoed_pendulum_world)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:299 (test_world_multi_sim_with_change)`, `test/semantic_digital_twin_test/test_orm/test_orm.py:548 (test_an_actuator_keeps_the_degree_of_freedom_it_drives_through_a_round_trip)` (+7 more)

#### `World._add_actuator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1193-L1204`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1193-L1204) (12 LOC)

```python
@atomic_world_modification(modification=AddActuatorModification)
def _add_actuator(self, actuator: Actuator) -> None
```

**Explanation:** Adds an actuator to the current system.

This method modifies the internal state of the system by adding a new actuator.
The actuator is then added to the list of actuators in the system.

**Parameters:**
- `actuator`: `Actuator` — The actuator to be added to the system.

**Returns:** `None` — None

**Implementation Details:**
- Key calls: `self.actuators.append`, `actuator.add_to_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1190 (World.add_actuator)`

#### `World._raise_error_if_belongs_to_other_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1206-L1216`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1206-L1216) (11 LOC)

```python
def _raise_error_if_belongs_to_other_world(self, world_entity: WorldEntity)
```

**Explanation:** Raises an AlreadyBelongsToAWorldError if the world_entity already belongs to
another world.

**Parameters:**
- `world_entity`: `WorldEntity`

**Implementation Details:**
- Key calls: `AlreadyBelongsToAWorldError`, `type`
- Raises: `AlreadyBelongsToAWorldError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1014 (World.add_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1057 (World.add_kinematic_structure_entity)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1085 (World.add_degree_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1114 (World.add_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1131 (World.add_semantic_annotation_recursively)`

#### `World.remove_connection`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1219-L1238`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1219-L1238) (20 LOC)

```python
def remove_connection(self, connection: Connection) -> None
```

**Explanation:** Removes a `Connection` edge from the world if `connection._world is self`, delegating the atomic graph mutation and modification recording to `_remove_connection`. Calling it on a connection not owned by this world (including one already detached when its parent/child was removed) is a silent no-op so modification histories never record spurious removals.

**Contract (Docstring):** Removes a connection.

Might create disconnected entities, so make sure to add a new connection or delete the child kinematic_structure_entity.

Removing a connection this world does not own does nothing and is not
recorded, so a history can never open with the removal of a connection
nothing added.

> **Note:**

    A connection whose parent or child was removed first has already left the
    world with it, so removing it afterwards does nothing.

**Parameters:**
- `connection`: `Connection` — The connection to be removed

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._remove_connection`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 13, dynamic: 0, tests: 20)
- Cross-package callers: `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:169 (WorldDescriptorBootstrapAnnotator._remove_merged_descriptor_entities)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:169 (ConnectionSpecification.reconnect)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:150 (ConnectionSpecification.reconnect)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1274 (World.remove_kinematic_structure_entity)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1399 (World.remove_branch_from_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2013 (World.move_branch_with_fixed_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2143 (World.move_branch)` (+7 more)
- Test references: `test/coraplex_test/test_bullet_world_demo_place_setting.py:69 (test_the_place_setting_rests_where_it_starts_and_where_it_is_laid)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:148 (remove_joint)`, `test/robokudo_test/test_perception_beliefs.py:721 (TestObjectsSeenAgain.test_object_another_process_attached_rigidly_stays_where_it_is)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:159 (test_tf_publisher_kitchen)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:176 (test_tf_publisher_kitchen)` (+15 more)

#### `World._remove_connection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1241-L1249`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1241-L1249) (9 LOC)

```python
@atomic_world_modification(modification=RemoveConnectionModification)
def _remove_connection(self, connection: Connection) -> None
```

**Explanation:** Atomic mutation helper (decorated with `@atomic_world_modification(modification=RemoveConnectionModification)`) that deletes the directed edge `(parent.index, child.index)` from `self.kinematic_structure` (ignoring `NoEdgeBetweenNodes` if already gone) and clears the connection's back-reference via `connection.remove_from_world()`.

**Parameters:**
- `connection`: `Connection`

**Returns:** `None`

**Implementation Details:**
- Key calls: `connection.remove_from_world`, `self.kinematic_structure.remove_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1238 (World.remove_connection)`

#### `World.remove_kinematic_structure_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1251-L1275`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1251-L1275) (25 LOC)

```python
def remove_kinematic_structure_entity(self, kinematic_structure_entity: KinematicStructureEntity) -> None
```

**Explanation:** Removes a `KinematicStructureEntity` node from the world after first explicitly removing every incoming and outgoing `Connection` incident on `kinematic_structure_entity.index` via `self.remove_connection()`. Detaching each edge individually ensures every connection removal is recorded in the modification history before `_remove_kinematic_structure_entity` deletes the node itself; silently returns if the entity does not belong to this world.

**Contract (Docstring):** Removes a kinematic_structure_entity from the world, together with the
connections still attached to it, each recorded as its own removal.

Removing a kinematic_structure_entity this world does not own does nothing and
is not recorded, so a history can never open with the removal of a
kinematic_structure_entity nothing added.

**Parameters:**
- `kinematic_structure_entity`: `KinematicStructureEntity` — The kinematic_structure_entity to remove.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._remove_kinematic_structure_entity`, `self.remove_connection`, `list`, `chain`, `self.kinematic_structure.in_edges`, `self.kinematic_structure.out_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 11, dynamic: 0, tests: 18)
- Cross-package callers: `experiments/src/experiments/sage_10k/demos.py:128 (Sage10kAbstractDemoHSRB.remove_rooted_annotations)`, `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:180 (WorldDescriptorBootstrapAnnotator._remove_merged_descriptor_entities)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:72 (BodyFilter._apply)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:177 (BodyFactoryReplace._apply)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:175 (BodyFactoryReplace._apply)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:1213 (TiagoMujoco.from_description)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1401 (World.remove_branch_from_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2175 (World.move_branch_to_new_world)` (+5 more)
- Test references: `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:149 (remove_joint)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:189 (test_tf_publisher_kitchen)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:548 (test_removing_a_body_leaves_the_frame_name_of_the_other_one_alone)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:58 (remove_body)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1489 (test_state_diff_during_concurrent_dof_add_remove_is_consistent.shape_flapper)` (+13 more)

#### `World._remove_kinematic_structure_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1278-L1290`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1278-L1290) (13 LOC)

```python
@atomic_world_modification(modification=RemoveKinematicStructureEntityModification)
def _remove_kinematic_structure_entity(self, kinematic_structure_entity: KinematicStructureEntity) -> None
```

**Explanation:** Removes a kinematic_structure_entity from the world.

Do not call this function directly, use `remove_kinematic_structure_entity`
instead.

**Parameters:**
- `kinematic_structure_entity`: `KinematicStructureEntity` — The kinematic_structure_entity to remove.

**Returns:** `None`

**Implementation Details:**
- Key calls: `kinematic_structure_entity.remove_from_world`, `self.kinematic_structure.remove_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1275 (World.remove_kinematic_structure_entity)`

#### `World.remove_degree_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1292-L1305`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1292-L1305) (14 LOC)

```python
def remove_degree_of_freedom(self, dof: DegreeOfFreedom) -> None
```

**Explanation:** Removes a `DegreeOfFreedom` from the world if owned by `self`, delegating to `_remove_degree_of_freedom` and immediately invalidating `World` memoization caches via `clear_memoization_cache(self)`. Silently no-ops if `dof._world is not self` so foreign or already-removed DOFs do not pollute modification history.

**Contract (Docstring):** Removes a degree of freedom from the world.

Removing a degree of freedom this world does not own does nothing and is not
recorded, so a history can never open with the removal of a degree of freedom
nothing added.

**Parameters:**
- `dof`: `DegreeOfFreedom` — The degree of freedom to remove.

**Returns:** `None`

**Implementation Details:**
- Key calls: `clear_memoization_cache`, `self._remove_degree_of_freedom`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 5, dynamic: 0, tests: 3)
- Cross-package callers: `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:173 (WorldDescriptorBootstrapAnnotator._remove_merged_descriptor_entities)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2194 (World.move_branch_to_new_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2262 (World.delete_orphaned_dofs)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2715 (World._clear_world_entities)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:300 (AddDegreeOfFreedomModification.revert)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:340 (RemoveDegreeOfFreedomModification.apply)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:150 (remove_joint)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3088 (test_world_does_not_record_removing_a_degree_of_freedom_it_does_not_hold)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:540 (test_revert_remove_degree_of_freedom)`

#### `World._remove_degree_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1308-L1311`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1308-L1311) (4 LOC)

```python
@atomic_world_modification(modification=RemoveDegreeOfFreedomModification)
def _remove_degree_of_freedom(self, dof: DegreeOfFreedom) -> None
```

**Explanation:** Atomic mutation helper (recorded as `RemoveDegreeOfFreedomModification`) that clears the DOF's world binding via `dof.remove_from_world()`, removes `dof` from `self.degrees_of_freedom`, and deletes its column from `self.state` via `del self.state[dof.id]`.

**Parameters:**
- `dof`: `DegreeOfFreedom`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.degrees_of_freedom.remove`, `dof.remove_from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1304 (World.remove_degree_of_freedom)`

#### `World.remove_semantic_annotation`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1313-L1328`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1313-L1328) (16 LOC)

```python
def remove_semantic_annotation(self, semantic_annotation: SemanticAnnotation) -> None
```

**Explanation:** Removes a `SemanticAnnotation` from the world if `semantic_annotation._world is self`, delegating to the atomic `_remove_semantic_annotation` method. Returns early without recording a modification if the annotation is not currently owned by this world; used across packages when tearing down transient semantic views.

**Contract (Docstring):** Removes a semantic annotation from the current list of semantic annotations if
it exists.

Removing a semantic annotation this world does not own does nothing and is not
recorded, so a history can never open with the removal of a semantic annotation
nothing added.

**Parameters:**
- `semantic_annotation`: `SemanticAnnotation` — The semantic annotation instance to be removed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._remove_semantic_annotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 3, dynamic: 0, tests: 6)
- Cross-package callers: `experiments/src/experiments/sage_10k/demos.py:129 (Sage10kAbstractDemoHSRB.remove_rooted_annotations)`, `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:165 (WorldDescriptorBootstrapAnnotator._remove_merged_descriptor_entities)`, `robokudo/src/robokudo/perception_beliefs.py:283 (PerceptionBelief._replace_unknown_object)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2699 (World._clear_world_entities)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:388 (AddSemanticAnnotationModification.revert)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:432 (RemoveSemanticAnnotationModification.apply)`
- Test references: `test/segmind_test/conftest.py:250 (milk_annotated_in_the_apartment)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:179 (test_a_field_of_many_handles_gets_every_handle_split_off)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:367 (test_semantic_annotation_serialization_deserialization_once)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3105 (test_world_does_not_record_removing_a_semantic_annotation_it_does_not_hold)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3127 (test_removing_a_semantic_annotation_keeps_an_equal_one)` (+1 more)

#### `World._remove_semantic_annotation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1331-L1342`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1331-L1342) (12 LOC)

```python
@atomic_world_modification(modification=RemoveSemanticAnnotationModification)
def _remove_semantic_annotation(self, semantic_annotation: SemanticAnnotation)
```

**Explanation:** The atomic method that removes a semantic annotation from the current list of
semantic annotations.

**Parameters:**
- `semantic_annotation`: `SemanticAnnotation`

**Implementation Details:**
- Key calls: `semantic_annotation.remove_from_world`, `next`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1328 (World.remove_semantic_annotation)`

#### `World.remove_actuator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1344-L1355`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1344-L1355) (12 LOC)

```python
def remove_actuator(self, actuator: Actuator) -> None
```

**Explanation:** Removes an actuator from the current list of actuators if it exists.

Removing an actuator this world does not own does nothing and is not recorded,
so a history can never open with the removal of an actuator nothing added.

**Parameters:**
- `actuator`: `Actuator` — The actuator instance to be removed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._remove_actuator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1397 (World.remove_branch_from_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2712 (World._clear_world_entities)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:555 (AddActuatorModification.revert)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:580 (RemoveActuatorModification.apply)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:165 (test_a_drive_without_servos_keeps_the_base_where_it_is_built)`, `test/semantic_digital_twin_test/test_robots/test_pr2_mujoco.py:246 (test_a_drive_without_servos_keeps_the_base_where_it_is_built)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3145 (test_world_does_not_record_removing_an_actuator_it_does_not_hold)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:629 (test_revert_remove_actuator)`

#### `World._remove_actuator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1358-L1363`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1358-L1363) (6 LOC)

```python
@atomic_world_modification(modification=RemoveActuatorModification)
def _remove_actuator(self, actuator: Actuator) -> None
```

**Explanation:** The atomic method that removes an actuator from the current list of actuators.

**Parameters:**
- `actuator`: `Actuator`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.actuators.remove`, `actuator.remove_from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1355 (World.remove_actuator)`

#### `World.remove_branch_from_world`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1365-L1401`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1365-L1401) (37 LOC)

```python
def remove_branch_from_world(self, root: KinematicStructureEntity)
```

**Explanation:** Atomically removes an entire kinematic subtree rooted at `root` inside a `with self.modify_world():` block. Collects all descendant `KinematicStructureEntity` nodes, all internal branch connections plus `root.parent_connection`, and every `Actuator` driving any DOF in those connections, then removes actuators, connections, and entities in dependency-safe order (currently only exercised in tests).

**Contract (Docstring):** Removes the subtree rooted at `root` from the world.

Removes `root` together with all of its descendant kinematic structure
entities, every connection within the branch, the branch's connection to its
parent, and every actuator driving a degree of freedom of those connections. The
removals are performed atomically.

> **Note:** An actuator that drives only degrees of freedom no connection uses,
    such as a MuJoCo tendon's, belongs to no branch; remove it explicitly.

**Parameters:**
- `root`: `KinematicStructureEntity` — The root entity of the branch to be removed.

**Implementation Details:**
- Key calls: `self.modify_world`, `self.remove_actuator`, `self.remove_connection`, `self.remove_kinematic_structure_entity`, `any`, `self.get_connections_of_branch`, `self.get_kinematic_structure_entities_of_branch`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_copies_keep_simulator_properties.py:125 (test_removing_a_branch_removes_the_actuators_of_its_joints)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:923 (test_remove_branch_from_world)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:772 (test_world_model_modification_block_revert_restores_removed_branch)`

#### `World.add_simulator_property`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1405-L1412`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1405-L1412) (8 LOC)

```python
@atomic_world_modification(modification=AddWorldSimulatorPropertyModification)
def add_simulator_property(self, simulator_property: SimulatorAdditionalProperty) -> None
```

**Explanation:** `HasSimulatorProperties.add_simulator_property`, recorded as a
modification of the world, so that it is published and can be rolled back.

**Parameters:**
- `simulator_property`: `SimulatorAdditionalProperty` — The property to attach.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().add_simulator_property`, `super`
- Raises: `DuplicateSimulatorPropertyError` (If the property is a `UniqueSimulatorProperty` and one of its type is attached already.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 12, tests: 24)
- Overrides: `semantic_digital_twin.mixin.HasSimulatorProperties.add_simulator_property`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:474 (AddWorldSimulatorPropertyModification.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:499 (RemoveWorldSimulatorPropertyModification.revert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:307 (test_a_camera_is_built_into_the_body_it_is_attached_to)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:286 (test_world_multi_sim_with_change)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:467 (test_builder_writes_a_light_attached_to_a_body)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:556 (test_builder_writes_a_geoms_contact_bitmasks)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:644 (test_contact_declarations_and_gravity_compensation_survive_a_round_trip)` (+19 more)

#### `World.remove_simulator_property`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1415-L1423`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1415-L1423) (9 LOC)

```python
@atomic_world_modification(modification=RemoveWorldSimulatorPropertyModification)
def remove_simulator_property(self, simulator_property: SimulatorAdditionalProperty) -> None
```

**Explanation:** Detach a property from the world itself, recorded as a modification.

**Parameters:**
- `simulator_property`: `SimulatorAdditionalProperty` — The property to detach, or one equal to it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.simulator_additional_properties.remove`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:477 (AddWorldSimulatorPropertyModification.revert)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:496 (RemoveWorldSimulatorPropertyModification.apply)`

#### `World.set_dofs_has_hardware_interface`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1426-L1445`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1426-L1445) (20 LOC)

```python
@atomic_world_modification(modification=SetDofHasHardwareInterface)
def set_dofs_has_hardware_interface(self, dofs: Iterable[DegreeOfFreedom], value: bool)
```

**Explanation:** Atomic world modification (recorded as `SetDofHasHardwareInterface`) that iterates through `dofs` and sets each DOF's `has_hardware_interface` flag to `value`. Actively used across `giskardpy` ROS 2 command publishers (`JointGroupVelocityCommandPublisher`, `DriveVelocityCommandPublisher`, `ClosedLoopRobotInterfaceConfig`), `coraplex` training environments, and `experiments` to mark which joints are actuated by external hardware or simulation controllers.

**Contract (Docstring):** Sets whether the specified degrees of freedom (DOFs) have a hardware interface
or not.

This method allows controlling the presence of a hardware interface for multiple
DOFs at once. The modification is atomic, ensuring that all DOFs are updated as
a single operation and the state remains consistent. The method iterates through
the given DOFs and updates their `has_hardware_interface` attribute to the
provided value.

**Parameters:**
- `dofs`: `Iterable[DegreeOfFreedom]` — An iterable collection of DegreeOfFreedom instances whose `has_hardware_interface` attribute is to be updated.
- `value`: `bool` — A boolean value indicating whether the DOFs should have a hardware interface (True) or not (False).

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 24, dynamic: 0, tests: 15)
- Cross-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:208 (MoveToReachTrainingEnvironment.setup_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:65 (_build_hsrb_world)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:455 (JointGroupVelocityCommandPublisher.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:550 (DriveVelocityCommandPublisher.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:153 (ClosedLoopRobotInterfaceConfig.connect)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:232 (GarmiNeck.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:404 (GarmiLeftGripper.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:464 (GarmiRightGripper.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:521 (GarmiLeftArm.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:577 (GarmiRightArm.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:635 (GarmiTorso.setup_hardware_interfaces)` (+18 more)
- Test references: `test/conftest.py:346 (cylinder_bot_world)`, `test/conftest.py:522 (cylinder_bot_diff_world)`, `test/conftest.py:567 (world_with_urdf_factory)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2480 (TestDiffDriveBaseGoal.test_a_base_moved_onto_a_lift_drives_relative_to_the_lift)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:296 (test_external_collision_avoidance_battle)` (+10 more)

#### `World.get_connection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1448-L1455`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1448-L1455) (8 LOC)

```python
def get_connection(self, parent: KinematicStructureEntity, child: KinematicStructureEntity) -> Connection
```

**Explanation:** Retrieves the connection between a parent and child kinematic_structure_entity
in the kinematic structure.

**Parameters:**
- `parent`: `KinematicStructureEntity`
- `child`: `KinematicStructureEntity`

**Returns:** `Connection` — Returns `self.kinematic_structure.get_edge_data(parent.index, child.index)`.

**Implementation Details:**
- Key calls: `self.kinematic_structure.get_edge_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 74)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:142 (CollisionGroupConsumer.update_collision_groups)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:104 (ForwardKinematicsManager.update_root_T_kse_expression_cache)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2349 (World.compute_chain_of_connections)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2426 (World.compute_split_chain_of_connections)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2431 (World.compute_split_chain_of_connections)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:264 (RemoveConnectionModification.apply)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:606 (test_pick_up_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:657 (test_place_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:316 (test_pick_up_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:362 (test_place_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:495 (test_a_pick_in_physics_leaves_the_box_to_the_grip)` (+69 more)

#### `World.get_connections_by_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1458-L1469`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1458-L1469) (12 LOC)

```python
@memoize
def get_connections_by_type(self, connection_type: type[GenericConnection]) -> list[GenericConnection]
```

**Explanation:** Returns all `Connection` instances in `self.connections` that are instances of `connection_type` by delegating to `_get_world_entity_by_type_from_iterable`. Actively used cross-package by `giskardpy` (`Giskard._controlled_joints_sanity_check`, `ClosedLoopRobotInterfaceConfig`, HSR configs) and `coraplex` counterfactual failure diagnosis to locate drive, active, or fixed joints.

**Contract (Docstring):** Retrieves the connections of a given type.

**Parameters:**
- `connection_type`: `type[GenericConnection]` — The type of connection to retrieve.

**Returns:** `list[GenericConnection]` — A list of connections of the given type.

**Implementation Details:**
- Key calls: `self._get_world_entity_by_type_from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (13 sites) (cross-pkg: 13, intra-pkg: 0, dynamic: 0, tests: 48)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:147 (TaskWithJointsUnwound.find_blocked_joint)`, `giskardpy/src/giskardpy/middleware/ros2/giskard.py:404 (Giskard._controlled_joints_sanity_check)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:276 (ClosedLoopRobotInterfaceConfig.add_drive_velocity_command_topic)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:21 (HSRVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:28 (HSRVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:42 (StretchVelocityInterface.setup)` (+7 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2465 (TestDiffDriveBaseGoal.test_a_base_moved_onto_a_lift_drives_relative_to_the_lift)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2529 (TestDiffDriveBaseGoal.test_a_goal_bound_to_the_base_stays_where_it_was_bound_when_the_base_is_moved)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2578 (TestDiffDriveBaseGoal.test_the_first_step_only_turns_the_base)`, `test/giskardpy_test/test_motion_statechart/test_node_json_round_trips.py:216 (_driven_base_node)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:201 (TestStallDetection.test_a_task_jittering_in_place_stalls)` (+43 more)

#### `World.get_semantic_annotations_by_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1472-L1484`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1472-L1484) (13 LOC)

```python
@memoize
def get_semantic_annotations_by_type(self, semantic_annotation_type: type[GenericSemanticAnnotation]) -> list[GenericSemanticAnnotation]
```

**Explanation:** Returns all registered `SemanticAnnotation` instances matching `semantic_annotation_type` via `_get_world_entity_by_type_from_iterable`. One of the highest-traffic cross-package APIs in `World`, used heavily across `coraplex` demos, plans, and context builders to discover robots, cameras, containers, and domain objects in the scene.

**Contract (Docstring):** Retrieves all semantic annotations of a specific type from the world.

**Parameters:**
- `semantic_annotation_type`: `type[GenericSemanticAnnotation]` — The class (type) of the semantic annotations to search for.

**Returns:** `list[GenericSemanticAnnotation]` — A list of `SemanticAnnotation` objects that match the given type.

**Implementation Details:**
- Key calls: `self._get_world_entity_by_type_from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (47 sites) (cross-pkg: 47, intra-pkg: 10, dynamic: 5, tests: 444)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:36 (<module>)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:320 (BulletWorldDemonstration.build_context_extensions)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:427 (FailureHandlingDemonstration.build_context_extensions)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:447 (FailureHandlingDemonstration.build_statechart)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:526 (main)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:334 (GarmiCleanUpDemonstration.build_context_extensions)` (+41 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2276 (MujocoWheeledDriveJoints.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:681 (Sage10kDoor._create_handle_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:355 (AllowCollisionBetweenEndEffectorsAndHeldBodies._update)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py:43 (FindParts._apply)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py:66 (SplitPartFromShape._apply)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:208 (is_pose_free_for_robot)` (+4 more)
- Test references: `test/conftest.py:820 (apartment_world_pr2_copy_with_context)`, `test/conftest.py:819 (apartment_world_pr2_copy_with_context)`, `test/conftest.py:1038 (simple_pr2_world_setup)`, `test/conftest.py:1050 (hsr_apartment_world)`, `test/coraplex_test/conftest.py:126 (pr2_apartment_context)` (+439 more)

#### `World.get_kinematic_structure_entity_by_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1487-L1499`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1487-L1499) (13 LOC)

```python
@memoize
def get_kinematic_structure_entity_by_type(self, entity_type: type[GenericKinematicStructureEntity]) -> list[GenericKinematicStructureEntity]
```

**Explanation:** Filters `self.kinematic_structure_entities` to those matching `entity_type` (such as `Body` or `Region`) via `_get_world_entity_by_type_from_iterable`. Serves as the underlying implementation for `World.bodies` and is invoked across packages when selecting typed kinematic nodes.

**Contract (Docstring):** Retrieves all kinematic structure entities of a specific type from the world.

**Parameters:**
- `entity_type`: `type[GenericKinematicStructureEntity]` — The class (type) of the kinematic structure entities to search for.

**Returns:** `list[GenericKinematicStructureEntity]` — A list of `KinematicStructureEntity` objects that match the given type.

**Implementation Details:**
- Key calls: `self._get_world_entity_by_type_from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 2, dynamic: 0, tests: 2)
- Cross-package callers: `robokudo/src/robokudo/annotators/location.py:146 (LocationAnnotator.compute)`, `robokudo/src/robokudo/annotators/region_filter.py:101 (RegionFilter.compute)`, `robokudo/src/robokudo/annotators/world_visualizer.py:111 (WorldVisualizer.compute)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:873 (World.regions)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:900 (World.bodies)`
- Test references: `test/robokudo_test/test_utils_region.py:45 (TestUtilsRegion.world_and_region)`, `test/robokudo_test/test_world_descriptor_bootstrap.py:86 (TestWorldDescriptorBootstrapAnnotator.test_augment_world_keeps_existing_frame_references)`

#### `World._get_world_entity_by_type_from_iterable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1502-L1514`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1502-L1514) (13 LOC)

```python
@staticmethod
def _get_world_entity_by_type_from_iterable(world_entity_type: type[GenericWorldEntity], iterable: Iterable[WorldEntity]) -> list[GenericWorldEntity]
```

**Explanation:** Helper function to retrieve all world entities of a specific type from an
iterable.

**Parameters:**
- `world_entity_type`: `type[GenericWorldEntity]` — The type of the world entity.
- `iterable`: `Iterable[WorldEntity]` — The iterable to search for the world entity, for example self.connections or self.kinematic_structure_entities.

**Returns:** `list[GenericWorldEntity]` — A list of `WorldEntity` objects that match the given type.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1467 (World.get_connections_by_type)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1482 (World.get_semantic_annotations_by_type)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1497 (World.get_kinematic_structure_entity_by_type)`

#### `World.get_semantic_annotation_by_name`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1517-L1525`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1517-L1525) (9 LOC)

```python
@memoize
def get_semantic_annotation_by_name(self, name: str | PrefixedName) -> SemanticAnnotation
```

**Explanation:** Looks up a single `SemanticAnnotation` by `str` bare name or `PrefixedName` via `_get_world_entity_by_name_from_iterable`, raising `WorldEntityNotFoundError` (with close-match suggestions) or `DuplicateWorldEntityError` if zero or multiple matches exist. Currently referenced only in test suites.

**Parameters:**
- `name`: `str | PrefixedName`

**Returns:** `SemanticAnnotation`

**Implementation Details:**
- Key calls: `self._get_world_entity_by_name_from_iterable`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (49 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 49)
- Test references: `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:148 (PipelineTestCase.test_body_replace)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:151 (PipelineTestCase.test_body_replace)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:666 (test_door_joint_is_the_revolute_connection_it_hangs_from_its_whole_on)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:669 (test_door_joint_is_the_revolute_connection_it_hangs_from_its_whole_on)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:681 (test_drawer_joint_is_the_prismatic_connection_it_hangs_from_its_whole_on)` (+44 more)

#### `World.get_kinematic_structure_entity_by_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1528-L1533`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1528-L1533) (6 LOC)

```python
@memoize
def get_kinematic_structure_entity_by_name(self, name: str | PrefixedName) -> KinematicStructureEntity
```

**Explanation:** Looks up a unique `KinematicStructureEntity` (either `Body` or `Region`) in `self.kinematic_structure_entities` matching `name` (`str` bare name or `PrefixedName`), raising `WorldEntityNotFoundError` or `DuplicateWorldEntityError` on non-unique matches. Used cross-package by `coraplex` perception, `experiments` benchmarks, and `giskardpy` ROS 2 tools (`GiskardTester`, `InteractiveMarkerNode`).

**Parameters:**
- `name`: `str | PrefixedName`

**Returns:** `KinematicStructureEntity`

**Implementation Details:**
- Key calls: `self._get_world_entity_by_name_from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 12, dynamic: 4, tests: 340)
- Cross-package callers: `coraplex/src/coraplex/perception.py:435 (RoboKudoPerception._to_detection)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:235 (BenchmarkRobot.get_kinematic_structure_entity)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:166 (GiskardTester.add_urdf_to_world)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:210 (InteractiveMarkerNode._initialize_markers)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:207 (InteractiveMarkerNode._initialize_markers)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:80 (TransformStampedToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:84 (TransformStampedToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:106 (PoseStampedToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:140 (PointStampedToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:158 (Vector3StampedToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:177 (QuaternionToSemDTConverter.convert)` (+6 more)
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:669 (tracy_turning_its_tool)`, `test/cramph_test/test_statechart/test_json_parsing.py:453 (_root_body)`, `test/cramph_test/test_statechart/test_node_json_round_trips.py:145 (_cases)`, `test/cramph_test/test_statechart/test_node_json_round_trips.py:144 (_cases)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_monitors.py:64 (test_position_reached)` (+335 more)

#### `World.get_kinematic_structure_entity_in_branch_by_name`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1536-L1544`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1536-L1544) (9 LOC)

```python
@memoize
def get_kinematic_structure_entity_in_branch_by_name(self, branch_root: KinematicStructureEntity, name: str | PrefixedName) -> KinematicStructureEntity
```

**Explanation:** Restricts a unique name lookup to the kinematic subtree rooted at `branch_root` by fetching `get_kinematic_structure_entities_of_branch(branch_root)` and passing it to `_get_world_entity_by_name_from_iterable`. Currently statically unreferenced in production and tests.

**Parameters:**
- `branch_root`: `KinematicStructureEntity`
- `name`: `str | PrefixedName`

**Returns:** `KinematicStructureEntity`

**Implementation Details:**
- Key calls: `self._get_world_entity_by_name_from_iterable`, `self.get_kinematic_structure_entities_of_branch`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World.get_body_by_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1547-L1548`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1547-L1548) (2 LOC)

```python
@memoize
def get_body_by_name(self, name: str | PrefixedName) -> Body
```

**Explanation:** Retrieves the unique `Body` matching `name` (`str` bare name or `PrefixedName`) from `self.bodies` via `_get_world_entity_by_name_from_iterable`, raising `WorldEntityNotFoundError` or `DuplicateWorldEntityError` if not uniquely matched. Heavily used across `coraplex` demos, plans, `giskardpy`, and `experiments` to fetch named scene and robot links.

**Parameters:**
- `name`: `str | PrefixedName`

**Returns:** `Body`

**Implementation Details:**
- Key calls: `self._get_world_entity_by_name_from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (28 sites) (cross-pkg: 28, intra-pkg: 11, dynamic: 2, tests: 269)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:183 (PlaceSettingObject.spawn)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:349 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:350 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:186 (MilkTransportDemonstration.populate_scene)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:207 (MilkTransportDemonstration.build_statechart)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:211 (MilkTransportDemonstration.build_statechart)` (+22 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:229 (FBXParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:228 (FBXParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:115 (PartNetMobilityDatasetLoader._apply_semantics_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:767 (RoboCasaDatasetLoader._find_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:110 (PlacementSamplerRegion.attach_to)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:246 (GripperExclusionZoneData.attach_to)` (+5 more)
- Test references: `test/conftest.py:705 (_apartment_world_setup)`, `test/conftest.py:744 (_apartment_world_setup)`, `test/conftest.py:743 (_apartment_world_setup)`, `test/conftest.py:738 (_apartment_world_setup)`, `test/conftest.py:737 (_apartment_world_setup)` (+264 more)

#### `World.get_bodies_by_global_position`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1550-L1558`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1550-L1558) (9 LOC)

```python
def get_bodies_by_global_position(self, world_P_body: Point3, maximum_distance: float=1e-06) -> list[Body]
```

**Explanation:** Searches all `self.bodies` and returns every `Body` whose `global_pose.position` is within Euclidean distance `maximum_distance` (default `1e-6` meters) of `world_P_body`. Used cross-package to spatially locate bodies placed at a known world coordinate.

**Parameters:**
- `world_P_body`: `Point3`
- `maximum_distance`: `float` = `1e-06`

**Returns:** `list[Body]`

**Implementation Details:**
- Key calls: `body.global_pose.position.euclidean_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/sage_10k/demos.py:222 (Sage10kGymDemo.plan)`

#### `World.get_body_in_branch_by_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1561-L1569`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1561-L1569) (9 LOC)

```python
@memoize
def get_body_in_branch_by_name(self, branch_root: KinematicStructureEntity, name: str | PrefixedName) -> Body
```

**Explanation:** Finds a unique `Body` by `name` within the kinematic subtree rooted at `branch_root` by filtering `get_kinematic_structure_entities_of_branch(branch_root)` to `Body` instances and delegating to `_get_world_entity_by_name_from_iterable`. Heavily invoked inside `semantic_digital_twin` robot definitions and semantic factories to resolve link names scoped to a specific robot or furniture branch.

**Parameters:**
- `branch_root`: `KinematicStructureEntity`
- `name`: `str | PrefixedName`

**Returns:** `Body`

**Implementation Details:**
- Key calls: `self._get_world_entity_by_name_from_iterable`, `self.get_kinematic_structure_entities_of_branch`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (308 sites) (cross-pkg: 0, intra-pkg: 308, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:108 (Armar7LeftThumb.setup_default_configuration_in_world_below_robot_root)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:105 (Armar7LeftThumb.setup_default_configuration_in_world_below_robot_root)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:130 (Armar7LeftRingFinger.setup_default_configuration_in_world_below_robot_root)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:127 (Armar7LeftRingFinger.setup_default_configuration_in_world_below_robot_root)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:152 (Armar7LeftPinkyFinger.setup_default_configuration_in_world_below_robot_root)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:149 (Armar7LeftPinkyFinger.setup_default_configuration_in_world_below_robot_root)` (+302 more)

#### `World.get_degree_of_freedom_by_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1572-L1577`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1572-L1577) (6 LOC)

```python
@memoize
def get_degree_of_freedom_by_name(self, name: str | PrefixedName) -> DegreeOfFreedom
```

**Explanation:** Retrieves the unique `DegreeOfFreedom` matching `name` (`str` bare name or `PrefixedName`) from `self.degrees_of_freedom` via `_get_world_entity_by_name_from_iterable`, raising `WorldEntityNotFoundError` or `DuplicateWorldEntityError` when zero or multiple DOFs match.

**Parameters:**
- `name`: `str | PrefixedName`

**Returns:** `DegreeOfFreedom`

**Implementation Details:**
- Key calls: `self._get_world_entity_by_name_from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 18)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:324 (URDFParser.parse_joint)`
- Test references: `test/coraplex_test/test_perception.py:357 (test_world_perception_follows_the_robots_head)`, `test/coraplex_test/test_plan/test_language.py:124 (test_perform_execute_single)`, `test/coraplex_test/test_plan/test_language.py:135 (test_perform_single_designator)`, `test/coraplex_test/test_plan/test_language.py:183 (test_perform_repeat_runs_a_succeeding_motion_once)`, `test/coraplex_test/test_plan/test_language.py:324 (_torso_position)` (+13 more)

#### `World.get_connection_by_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1580-L1581`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1580-L1581) (2 LOC)

```python
@memoize
def get_connection_by_name(self, name: str | PrefixedName) -> Connection
```

**Explanation:** Retrieves the unique `Connection` matching `name` (`str` bare name or `PrefixedName`) from `self.connections` via `_get_world_entity_by_name_from_iterable`. Used across `semantic_digital_twin` robot factories, parsers, and cross-package consumers to look up joints by name.

**Parameters:**
- `name`: `str | PrefixedName`

**Returns:** `Connection`

**Implementation Details:**
- Key calls: `self._get_world_entity_by_name_from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 54, dynamic: 1, tests: 121)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:247 (BenchmarkRobot.teleport_to_configuration)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:324 (ClosedLoopRobotInterfaceConfig.add_joint_group_velocity_command_topic)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:79 (JointStateInputSynchronizer.apply_message)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:127 (JointState.from_str_dict)`, `semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:226 (DAiSyLeftGripper.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:301 (DAiSyRightGripper.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:233 (GarmiNeck.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:405 (GarmiLeftGripper.setup_hardware_interfaces)` (+48 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:745 (test_open)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:756 (test_close)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:781 (test_close)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:335 (test_a_task_stalled_by_another_driving_its_joint_is_blamed_on_it)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:366 (test_tasks_on_different_joints_at_once_are_not_in_conflict)` (+116 more)

#### `World._get_world_entity_by_name_from_iterable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1583-L1614`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1583-L1614) (32 LOC)

```python
def _get_world_entity_by_name_from_iterable(self, name: str | PrefixedName, world_entity_iterable: list[GenericWorldEntity]) -> GenericWorldEntity
```

**Explanation:** Core unique-match lookup helper shared by all `get_*_by_name` methods. Delegates filtering to `_get_world_entities_by_name_from_iterable`, then pattern-matches on the resulting list: returning the single match, raising `WorldEntityNotFoundError` populated with `_suggest_world_entity_names` candidates when empty, or raising `DuplicateWorldEntityError` when ambiguous.

**Contract (Docstring):** If more than one world entity matches the specified name, or if no world entity
is found, an exception is raised.

**Parameters:**
- `name`: `str | PrefixedName` — The name of the entity to retrieve. Can be a string or a `PrefixedName` instance.
- `world_entity_iterable`: `list[GenericWorldEntity]`

**Returns:** `GenericWorldEntity` — The `WorldEntity` object that matches the given name.

**Implementation Details:**
- Key calls: `WorldEntityNotFoundError`, `self._suggest_world_entity_names`, `DuplicateWorldEntityError`, `self._get_world_entities_by_name_from_iterable`
- Raises: `DuplicateWorldEntityError` (If multiple world entities with the given name exist.); `WorldEntityNotFoundError` (If no world entity with the given name exists.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1521 (World.get_semantic_annotation_by_name)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1531 (World.get_kinematic_structure_entity_by_name)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1542 (World.get_kinematic_structure_entity_in_branch_by_name)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1548 (World.get_body_by_name)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1569 (World.get_body_in_branch_by_name)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1575 (World.get_degree_of_freedom_by_name)` (+1 more)

#### `World.get_semantic_annotations_by_name`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1617-L1622`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1617-L1622) (6 LOC)

```python
@memoize
def get_semantic_annotations_by_name(self, name: str | PrefixedName) -> list[SemanticAnnotation]
```

**Explanation:** Returns all `SemanticAnnotation` instances whose name matches `name` (`str` bare name or exact `PrefixedName`) via `_get_world_entities_by_name_from_iterable`, allowing zero or multiple results without raising. Currently statically unreferenced.

**Parameters:**
- `name`: `str | PrefixedName`

**Returns:** `list[SemanticAnnotation]`

**Implementation Details:**
- Key calls: `self._get_world_entities_by_name_from_iterable`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World.get_kinematic_structure_entities_by_name`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1625-L1630`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1625-L1630) (6 LOC)

```python
@memoize
def get_kinematic_structure_entities_by_name(self, name: str | PrefixedName) -> list[KinematicStructureEntity]
```

**Explanation:** Returns all `KinematicStructureEntity` nodes matching `name` (`str` bare name or `PrefixedName`) without enforcing uniqueness by delegating to `_get_world_entities_by_name_from_iterable`. Currently only called in tests.

**Parameters:**
- `name`: `str | PrefixedName`

**Returns:** `list[KinematicStructureEntity]`

**Implementation Details:**
- Key calls: `self._get_world_entities_by_name_from_iterable`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/robokudo_test/test_world_descriptor_bootstrap.py:103 (TestWorldDescriptorBootstrapAnnotator.test_update_is_idempotent_for_same_world_instance)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:41 (test_tf_publisher)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:44 (test_tf_publisher)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:117 (test_tf_publisher_ignore_robot)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:120 (test_tf_publisher_ignore_robot)` (+1 more)

#### `World.get_bodies_by_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1633-L1634`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1633-L1634) (2 LOC)

```python
@memoize
def get_bodies_by_name(self, name: str | PrefixedName) -> list[Body]
```

**Explanation:** Returns all `Body` instances matching `name` (`str` bare name or `PrefixedName`) via `_get_world_entities_by_name_from_iterable` without failing on zero or multiple matches. Used cross-package when multiple identically named bodies (under different prefixes) may coexist.

**Parameters:**
- `name`: `str | PrefixedName`

**Returns:** `list[Body]`

**Implementation Details:**
- Key calls: `self._get_world_entities_by_name_from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 11)
- Cross-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:201 (StorageReaderInterface._check_sensor_conflicts)`
- Test references: `test/robokudo_test/test_camera_interface_placement.py:113 (TestCameraPerceptionMounts.test_adds_the_camera_below_a_known_world_frame_and_moves_it)`, `test/robokudo_test/test_camera_interface_placement.py:129 (TestCameraPerceptionMounts.test_camera_interfaces_of_one_world_share_its_camera)`, `test/robokudo_test/test_camera_replay.py:179 (test_sensor_world_projection_excludes_inferred_entities)`, `test/robokudo_test/test_camera_replay.py:180 (test_sensor_world_projection_excludes_inferred_entities)`, `test/robokudo_test/test_camera_replay.py:224 (test_full_snapshot_replays_only_camera_context)` (+6 more)

#### `World.get_degrees_of_freedom_by_name`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1637-L1642`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1637-L1642) (6 LOC)

```python
@memoize
def get_degrees_of_freedom_by_name(self, name: str | PrefixedName) -> list[DegreeOfFreedom]
```

**Explanation:** Returns all `DegreeOfFreedom` instances matching `name` (`str` bare name or `PrefixedName`) via `_get_world_entities_by_name_from_iterable`, permitting empty or multi-element results. Currently statically unreferenced.

**Parameters:**
- `name`: `str | PrefixedName`

**Returns:** `list[DegreeOfFreedom]`

**Implementation Details:**
- Key calls: `self._get_world_entities_by_name_from_iterable`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World.get_connections_by_name`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1645-L1646`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1645-L1646) (2 LOC)

```python
@memoize
def get_connections_by_name(self, name: str | PrefixedName) -> list[Connection]
```

**Explanation:** Returns all `Connection` edges matching `name` (`str` bare name or `PrefixedName`) via `_get_world_entities_by_name_from_iterable` without raising on zero or multiple hits. Currently statically unreferenced.

**Parameters:**
- `name`: `str | PrefixedName`

**Returns:** `list[Connection]`

**Implementation Details:**
- Key calls: `self._get_world_entities_by_name_from_iterable`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World._suggest_world_entity_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1649-L1680`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1649-L1680) (32 LOC)

```python
@staticmethod
def _suggest_world_entity_names(name: str | PrefixedName, world_entity_iterable: Iterable[GenericWorldEntity], max_suggestions: int=3) -> list[PrefixedName]
```

**Explanation:** Generates up to `max_suggestions` (default `3`) 'did you mean' `PrefixedName` candidates when a name lookup fails. Prioritizes exact bare-name matches that differ only in namespace prefix, then appends deduplicated fuzzy spelling matches computed via `difflib.get_close_matches` over candidate bare names.

**Contract (Docstring):** Compute "did you mean" candidates for a failed lookup of `name`.

Entities whose bare name matches exactly (i.e. only the prefix differs) are
suggested first, followed by the closest spelling matches.

**Parameters:**
- `name`: `str | PrefixedName` — The name that was searched for but not found.
- `world_entity_iterable`: `Iterable[GenericWorldEntity]` — The iterable that was searched.
- `max_suggestions`: `int` = `3` — The maximum number of suggestions to return.

**Returns:** `list[PrefixedName]` — The names of existing world entities that closely match `name`.

**Implementation Details:**
- Key calls: `difflib.get_close_matches`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 12)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1607 (World._get_world_entity_by_name_from_iterable)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:2502 (test_suggest_typo_in_string_name)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2508 (test_suggest_typo_in_prefixed_name)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2516 (test_suggest_same_bare_name_with_different_prefix)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2524 (test_suggest_returns_all_prefixes_of_exact_bare_name_match)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2537 (test_suggest_exact_bare_name_matches_rank_before_fuzzy_matches)` (+7 more)

#### `World._get_world_entities_by_name_from_iterable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1683-L1713`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1683-L1713) (31 LOC)

```python
@staticmethod
def _get_world_entities_by_name_from_iterable(name: str | PrefixedName, world_entity_iterable: Iterable[GenericWorldEntity]) -> list[GenericWorldEntity]
```

**Explanation:** Static filtering helper that matches entities in `world_entity_iterable` against `name` using structural pattern matching: a `PrefixedName` requires full equality (`world_entity.name == name`, including prefix), whereas a plain `str` matches against the unprefixed `world_entity.name.name`.

**Contract (Docstring):** Retrieve a world entity by its name from an iterable of world entities.

This iterable would, for example, be self.connections or
self.kinematic_structure_entities. This method accepts either a string or a
`PrefixedName` instance. It searches through the provided iterable and returns
the list of world entities that matches the given name. If only a string was
provided, it matches against the name without prefix. If a `PrefixedName` was
provided, it matches against the full name including prefix.

**Parameters:**
- `name`: `str | PrefixedName` — The name of the world entity to search for.
- `world_entity_iterable`: `Iterable[GenericWorldEntity]` — The iterable to search for the world entity, for example self.connections or self.kinematic_structure_entities.

**Returns:** `list[GenericWorldEntity]` — The list of `WorldEntity` that match the given name.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1600 (World._get_world_entity_by_name_from_iterable)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1620 (World.get_semantic_annotations_by_name)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1628 (World.get_kinematic_structure_entities_by_name)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1634 (World.get_bodies_by_name)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1640 (World.get_degrees_of_freedom_by_name)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1646 (World.get_connections_by_name)`

#### `World.get_degree_of_freedom_by_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1715-L1716`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1715-L1716) (2 LOC)

```python
def get_degree_of_freedom_by_id(self, id: UUID) -> DegreeOfFreedom
```

**Explanation:** Performs an O(1) lookup of a `DegreeOfFreedom` by its `UUID` via `_get_world_entity_by_hash(hash(id))`, raising `WorldEntityWithIDNotFoundError` if absent. Heavily used inside `semantic_digital_twin` for state synchronization, modification replay, and serialization.

**Parameters:**
- `id`: `UUID`

**Returns:** `DegreeOfFreedom`

**Implementation Details:**
- Key calls: `self._get_world_entity_by_hash`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (24 sites) (cross-pkg: 0, intra-pkg: 24, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:123 (PiecewiseConstantCurvatureConnection.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:124 (PiecewiseConstantCurvatureConnection.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:175 (PiecewiseConstantCurvatureConnection.active_dofs)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:174 (PiecewiseConstantCurvatureConnection.active_dofs)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:307 (CosseratRodConnection.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:308 (CosseratRodConnection.add_to_world)` (+18 more)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:644 (test_a_degree_of_freedom_variable_is_read_as_the_variable_of_the_reading_world)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1099 (test_copy_dof)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1141 (test_world_same_body_but_different_in_memory)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1139 (test_world_same_body_but_different_in_memory)`

#### `World.get_world_entity_with_id_by_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1718-L1729`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1718-L1729) (12 LOC)

```python
def get_world_entity_with_id_by_id(self, id: UUID) -> WorldEntityWithID
```

**Explanation:** Get this world's entity with the given id.

**Parameters:**
- `id`: `UUID` — The id of the entity to get.

**Returns:** `WorldEntityWithID` — The entity of this world carrying that id.

**Implementation Details:**
- Key calls: `WorldEntityWithIDNotFoundError`, `self.find_world_entity_with_id`
- Raises: `WorldEntityWithIDNotFoundError` (If this world holds no such entity.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:53 (CollisionCheck.copy_for_world)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:52 (CollisionCheck.copy_for_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:285 (WorldEntityWithID.copy_for_world._resolve_item)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py:77 (WorldEntityRebinding._rebound_entity)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:762 (AttributeUpdateModification.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:818 (AttributeUpdateModification._resolve_item)`
- Test references: `test/coraplex_test/test_perception.py:991 (test_perception_task_survives_a_json_round_trip)`, `test/coraplex_test/test_perception.py:1086 (test_perception_task_survives_a_chart_round_trip)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:77 (test_body_json_serialization)`, `test/semantic_digital_twin_test/test_worlds/test_copies_keep_simulator_properties.py:353 (test_copy_keeps_every_field_of_every_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1370 (test_lookup_by_id_finds_an_annotation_sharing_a_hash_table_key)` (+2 more)

#### `World.find_world_entity_with_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1731-L1755`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1731-L1755) (25 LOC)

```python
def find_world_entity_with_id(self, entity_id: UUID) -> WorldEntityWithID | None
```

**Explanation:** Safely looks up any `WorldEntityWithID` in the world by `entity_id`, returning `None` if absent. First checks `_world_entity_hash_table.get(hash(entity_id))` (O(1) fast path for entities whose hash equals their UUID), and falls back to scanning `_world_entity_hash_table.values()` chained with `self.semantic_annotations` because connections hash by `(parent, child)` and semantic annotations hash by content rather than UUID.

**Contract (Docstring):** Find this world's entity with the given id, if it holds one.

> **Note:** Most entities hash like their id and are found in the hash table
    directly. Connections hash by their parent and child, and semantic
    annotations by their content, so annotations over the same entities share
    one table key; those are searched among all entities instead.

**Parameters:**
- `entity_id`: `UUID` — The id of the entity to find.

**Returns:** `WorldEntityWithID | None` — The entity of this world carrying that id, or None if it holds none.

**Implementation Details:**
- Key calls: `next`, `chain`, `self._world_entity_hash_table.values`, `isinstance`, `self._world_entity_hash_table.get`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 0, tests: 3)
- Cross-package callers: `robokudo/src/robokudo/io/camera_interface.py:410 (CameraInterface._register_camera)`, `robokudo/src/robokudo/io/storage_reader_interface.py:194 (StorageReaderInterface._check_sensor_conflicts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py:74 (WorldEntityWithIDKwargsTracker._has_untracked)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py:85 (WorldEntityWithIDKwargsTracker._get_untracked)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1726 (World.get_world_entity_with_id_by_id)`
- Test references: `test/robokudo_test/test_camera_replay.py:481 (test_explicit_full_world_replay_restores_recorded_objects)`, `test/semantic_digital_twin_test/test_worlds/test_copies_keep_simulator_properties.py:287 (test_entity_is_found_by_its_id)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1935 (test_a_connection_leaves_the_world_with_its_child)`

#### `World.rebind_world_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1757-L1790`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1757-L1790) (34 LOC)

```python
def rebind_world_entities(self, obj: RelocatableType) -> RelocatableType
```

**Explanation:** Constructs an independent copy of `obj` in which every reachable `WorldEntityWithID` is replaced with this world's corresponding instance (looked up by UUID) by delegating to `WorldEntityRebinding(world=self).rebind(obj)`. Used cross-package (for example when transferring plans or statecharts onto deep-copied trial worlds) so subsequent structural mutations operate on entities owned by `self` rather than a foreign `World`.

**Contract (Docstring):** Replace every world entity reachable from `obj` with this world's own instance
of it.

`obj` is typically built against a different `World`, for example the one this
world was `copy.deepcopy`'d from, whose bodies and connections this world
rebuilt as separate objects. Reading through such a foreign reference is
harmless, since execution reads and writes whichever world its context points
at, but modifying the model is not: `move_branch` and its kind require the
entities they are given to belong to the world being modified.

Walks `obj` recursively through dataclass fields, list like classes and dict values.
A `semantic_digital_twin.world_description.world_entity.WorldEntityWithID`
is looked up here by its id. Anything else is deep-copied, so `obj` and the
result never share mutable state. Each object is rebound once, so objects that
refer to each other, or one object reached from several places, keep that shape
in the result. A type that defines how it is deep-copied is copied its own way
rather than walked.

An entity this world does not contain is left as it is: it is not this world's
state to rebind, and leaving it behaves exactly as not rebinding at all.

> **Note:** An `init=False` field a dataclass derives from its other fields in
    `__post_init__` is carried over as originally computed, not recomputed from
    the rebound values.

**Parameters:**
- `obj`: `RelocatableType` — The object to rebind, or a value containing world entities.

**Returns:** `RelocatableType` — An equivalent, independent copy of `obj` referring to this world.

**Implementation Details:**
- Key calls: `WorldEntityRebinding(world=self).rebind`, `WorldEntityRebinding`
- Raises: `WorldEntityWithIDBelongsToAnotherWorld` (If this world's lookup answers with an entity that reports belonging elsewhere, rather than letting it fail later wherever it ends up being used.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 15)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:400 (SubtreeRebuild.rebound)`, `coraplex/src/coraplex/plans/underspecified.py:554 (ActionTrial._trial_executor)`, `coraplex/src/coraplex/robot_plans/actions/base.py:110 (Action.rebound_to)`
- Test references: `test/coraplex_test/test_dataclasses/test_context_extensions.py:79 (test_the_robot_of_a_copied_world_is_its_own_copy)`, `test/coraplex_test/test_dataclasses/test_context_extensions.py:116 (test_a_copied_plan_rewriting_offers_the_nodes_offered_already_again)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1296 (test_rebind_body)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1307 (test_rebind_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1325 (test_rebind_nested_dataclass)` (+10 more)

#### `World.get_kinematic_structure_entity_by_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1792-L1795`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1792-L1795) (4 LOC)

```python
def get_kinematic_structure_entity_by_id(self, id: UUID) -> KinematicStructureEntity
```

**Explanation:** Performs an O(1) lookup of a `KinematicStructureEntity` by its `UUID` via `_get_world_entity_by_hash(hash(id))`, raising `WorldEntityWithIDNotFoundError` if no matching entity exists. Used across packages during world synchronization, modification replay, and branch relocation.

**Parameters:**
- `id`: `UUID`

**Returns:** `KinematicStructureEntity`

**Implementation Details:**
- Key calls: `self._get_world_entity_by_hash`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 10, dynamic: 0, tests: 29)
- Cross-package callers: `robokudo/src/robokudo/io/sensor_world.py:144 (RecordedCameraWorld.install)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:514 (BulletCollisionDetector.check_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:511 (BulletCollisionDetector.check_collisions)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1902 (World.merge_world_at_pose)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1948 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:280 (WorldEntityWithID.copy_for_world._resolve_frame)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1290 (Connection.update_references_for_world)` (+4 more)
- Test references: `test/coraplex_test/test_demonstrations.py:242 (test_real_run_merges_the_scene_into_a_world_that_does_not_have_it)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:678 (test_a_trial_catches_its_copy_up_with_what_the_world_gained)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:293 (test_external_collision_avoidance_battle)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:283 (test_external_collision_avoidance_battle)`, `test/robokudo_test/test_process.py:390 (TestJoiningSharedWorld.test_perceived_object_reaches_the_shared_world_at_its_pose)` (+24 more)

#### `World.get_actuator_by_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1797-L1798`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1797-L1798) (2 LOC)

```python
def get_actuator_by_id(self, id: UUID) -> Actuator
```

**Explanation:** Performs an O(1) lookup of an `Actuator` by its `UUID` via `_get_world_entity_by_hash(hash(id))`, raising `WorldEntityWithIDNotFoundError` if not registered in this world.

**Parameters:**
- `id`: `UUID`

**Returns:** `Actuator`

**Implementation Details:**
- Key calls: `self._get_world_entity_by_hash`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:580 (RemoveActuatorModification.apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:1882 (test_actuators)`

#### `World.get_semantic_annotation_by_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1800-L1804`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1800-L1804) (5 LOC)

```python
def get_semantic_annotation_by_id(self, id: UUID) -> SemanticAnnotation
```

**Explanation:** Scans `self.semantic_annotations` linearly for an annotation whose `.id == id`, returning the first match or raising `WorldEntityWithIDNotFoundError`. Linear scan is required because semantic annotations hash by content rather than UUID in `_world_entity_hash_table`.

**Parameters:**
- `id`: `UUID`

**Returns:** `SemanticAnnotation`

**Implementation Details:**
- Key calls: `WorldEntityWithIDNotFoundError`
- Raises: `WorldEntityWithIDNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 0, tests: 13)
- Cross-package callers: `robokudo/src/robokudo/io/sensor_world.py:141 (RecordedCameraWorld.install)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:164 (RobotSpecification.spawn)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:216 (RobotSpecification._merge_behind_its_odometry)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:389 (AddSemanticAnnotationModification.revert)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:433 (RemoveSemanticAnnotationModification.apply)`
- Test references: `test/coraplex_test/test_dataclasses/test_context_extensions.py:81 (test_the_robot_of_a_copied_world_is_its_own_copy)`, `test/coraplex_test/test_memory_leak.py:45 (test_ref_chain_after_copy_with_execute)`, `test/coraplex_test/test_memory_leak.py:69 (test_ref_chain_after_copy_with_execute_complex_plan)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:294 (test_external_collision_avoidance_battle)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:284 (test_external_collision_avoidance_battle)` (+8 more)

#### `World._get_world_entity_by_hash`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1806-L1816`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1806-L1816) (11 LOC)

```python
def _get_world_entity_by_hash(self, entity_hash: int) -> GenericWorldEntity
```

**Explanation:** Retrieve a WorldEntity by its hash.

**Parameters:**
- `entity_hash`: `int` — The hash of the entity to retrieve.

**Returns:** `GenericWorldEntity` — Returns `entity`.

**Implementation Details:**
- Key calls: `WorldEntityNotFoundError`, `self._world_entity_hash_table.get`
- Raises: `WorldEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1716 (World.get_degree_of_freedom_by_id)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1795 (World.get_kinematic_structure_entity_by_id)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1798 (World.get_actuator_by_id)`

#### `World.is_semantic_annotation_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1819-L1825`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1819-L1825) (7 LOC)

```python
def is_semantic_annotation_in_world(self, semantic_annotation: SemanticAnnotation) -> bool
```

**Explanation:** Checks membership of a `SemanticAnnotation` by verifying both back-reference ownership (`semantic_annotation._world == self`) and presence in `self.semantic_annotations`. Used by `add_semantic_annotation` and `add_semantic_annotation_recursively` to avoid duplicate registration.

**Parameters:**
- `semantic_annotation`: `SemanticAnnotation`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1115 (World.add_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1132 (World.add_semantic_annotation_recursively)`

#### `World.get_semantic_annotation_equal_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1827-L1849`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1827-L1849) (23 LOC)

```python
def get_semantic_annotation_equal_to(self, semantic_annotation: SemanticAnnotation) -> SemanticAnnotation | None
```

**Explanation:** The annotation this world holds that describes the same thing, if it holds one.

An annotation is equal to another when it is of the same type and refers to the
same entities, so an annotation built separately can stand for one the world
already holds. Use this before adding a freshly built annotation, and wire up
the result rather than the argument, or the wiring lands on an annotation the
world does not hold.

**Parameters:**
- `semantic_annotation`: `SemanticAnnotation` — The annotation to look for an equal of.

**Returns:** `SemanticAnnotation | None` — The equal annotation this world holds, or `None` when it holds none.

**Implementation Details:**
- Key calls: `next`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:95 (WorldReasoner._hold_in_world)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:231 (test_the_world_finds_the_annotation_equal_to_a_freshly_built_one)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:242 (test_the_world_finds_no_annotation_equal_to_one_it_does_not_hold)`

#### `World.is_body_in_world`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1851-L1852`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1851-L1852) (2 LOC)

```python
def is_body_in_world(self, body: Body) -> bool
```

**Explanation:** Checks whether a `Body` is registered in `_world_entity_hash_table` via `_is_world_entity_with_hash_in_world_from_iterable(hash(body))`. Currently statically unreferenced; callers typically use `is_kinematic_structure_entity_in_world`.

**Parameters:**
- `body`: `Body`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._is_world_entity_with_hash_in_world_from_iterable`, `hash`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World.is_kinematic_structure_entity_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1854-L1859`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1854-L1859) (6 LOC)

```python
def is_kinematic_structure_entity_in_world(self, kinematic_structure_entity: KinematicStructureEntity) -> bool
```

**Explanation:** Tests in O(1) whether `kinematic_structure_entity` is currently registered in this world's `_world_entity_hash_table` via `_is_world_entity_with_hash_in_world_from_iterable(hash(kinematic_structure_entity))`.

**Parameters:**
- `kinematic_structure_entity`: `KinematicStructureEntity`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._is_world_entity_with_hash_in_world_from_iterable`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 16)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1058 (World.add_kinematic_structure_entity)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1289 (Connection.update_references_for_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1293 (Connection.update_references_for_world)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:391 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:411 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:440 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:471 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:773 (test_world_model_modification_block_revert_restores_removed_branch)` (+11 more)

#### `World.is_connection_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1861-L1862`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1861-L1862) (2 LOC)

```python
def is_connection_in_world(self, connection: Connection) -> bool
```

**Explanation:** Tests in O(1) whether `connection` is present in `_world_entity_hash_table` using its `(parent, child)` hash via `_is_world_entity_with_hash_in_world_from_iterable(hash(connection))`. Used by `add_connection` for idempotency.

**Parameters:**
- `connection`: `Connection`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._is_world_entity_with_hash_in_world_from_iterable`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1015 (World.add_connection)`

#### `World.is_degree_of_freedom_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1864-L1867`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1864-L1867) (4 LOC)

```python
def is_degree_of_freedom_in_world(self, degree_of_freedom: DegreeOfFreedom) -> bool
```

**Explanation:** Tests in O(1) whether `degree_of_freedom` is registered in `_world_entity_hash_table` via `_is_world_entity_with_hash_in_world_from_iterable(hash(degree_of_freedom))`.

**Parameters:**
- `degree_of_freedom`: `DegreeOfFreedom`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._is_world_entity_with_hash_in_world_from_iterable`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1086 (World.add_degree_of_freedom)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:512 (test_revert_add_degree_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:555 (test_revert_remove_degree_of_freedom)`

#### `World.is_actuator_in_world`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1869-L1870`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1869-L1870) (2 LOC)

```python
def is_actuator_in_world(self, actuator: Actuator) -> bool
```

**Explanation:** Tests in O(1) whether `actuator` is registered in `_world_entity_hash_table` via `_is_world_entity_with_hash_in_world_from_iterable(hash(actuator))`. Currently statically unreferenced.

**Parameters:**
- `actuator`: `Actuator`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._is_world_entity_with_hash_in_world_from_iterable`, `hash`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World._is_world_entity_with_hash_in_world_from_iterable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1872-L1882`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1872-L1882) (11 LOC)

```python
def _is_world_entity_with_hash_in_world_from_iterable(self, entity_hash: int) -> bool
```

**Explanation:** Check if a world entity with a given hash exists in the world based on a given
iterable.

**Parameters:**
- `entity_hash`: `int` — The hash of the entity to retrieve.

**Returns:** `bool` — True if the entity exists, False otherwise.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1852 (World.is_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1857 (World.is_kinematic_structure_entity_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1862 (World.is_connection_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1865 (World.is_degree_of_freedom_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1870 (World.is_actuator_in_world)`

#### `World.merge_world_at_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1885-L1907`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1885-L1907) (23 LOC)

```python
def merge_world_at_pose(self, other: World, pose: HomogeneousTransformationMatrix) -> None
```

**Explanation:** Merges `other` into `self` under a newly created `Connection6DoF` between `self.root` and `other.root` inside `modify_world()`, and then sets the merged connection's `origin` to `pose` rebound to `(self.root, root_connection.child)` after the merge commits. Widely used across `coraplex` and `experiments` to spawn parsed object or robot sub-worlds at a target 6-DoF world pose.

**Contract (Docstring):** Merge another world into the existing one, creates a 6DoF connection between the
root of this world and the root of the other world.

**Parameters:**
- `other`: `World` — The world to be added.
- `pose`: `HomogeneousTransformationMatrix` — world_root_T_other_root, the pose of the other world's root with respect to the current world's root

**Returns:** `None`

**Implementation Details:**
- Key calls: `pose.copy_with_new_reference_frames`, `self.get_kinematic_structure_entity_by_id`, `self.modify_world`, `Connection6DoF.create_with_dofs`, `self.merge_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 1, dynamic: 0, tests: 10)
- Cross-package callers: `experiments/src/experiments/querying.py:159 (build_executor)`, `experiments/src/experiments/robocasa_kitchen_demo.py:355 (_spawn_robot_and_prepare_pick_up)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:50 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:45 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:46 (main)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:371 (GazeboParser.merge_at_pose)`
- Test references: `test/conftest.py:690 (_apartment_world_setup)`, `test/conftest.py:696 (_apartment_world_setup)`, `test/conftest.py:919 (_simple_apartment_setup)`, `test/conftest.py:1052 (hsr_apartment_world)`, `test/conftest.py:1068 (stretch_apartment_world)` (+5 more)

#### `World.merge_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1909-L1957`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1909-L1957) (49 LOC)

```python
def merge_world(self, other: World, root_connection: Connection | None=None, *, publish_changes: bool=True) -> None
```

**Explanation:** Consumes and merges `other` into `self` inside dual `modify_world()` contexts: validates `other is not self` (raising `WorldMergedWithItselfError`) and simulator property uniqueness (`check_simulator_property_attachable`), snapshots `other.state`, clears `other`'s entity ownership so entities can be re-attached, replays every `WorldModelModificationBlock` from `other` onto `self`, merges numerical `WorldState`, attaches `root_connection` (or creates a default `Connection6DoF` between roots), and empties `other`. Heavily used cross-package in `coraplex` demonstrations, testing setup, and perception pipelines.

**Contract (Docstring):** Merge a world into the existing one by merging degrees of freedom, states,
connections, bodies and actuators. This removes all of them from `other`.

**Parameters:**
- `other`: `World` — The world to be added.
- `root_connection`: `Connection | None` = `None` — If provided, this connection will be used to connect the two worlds. Otherwise, a new Connection6DoF will be created
- `publish_changes`: `bool` = `True` — Whether the merge is published to synchronized worlds.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.modify_world`, `other.modify_world`, `deepcopy`, `other._clear_world_entities`, `modification.apply`, `self.state.merge_state`, `root_connection.update_references_for_world`, `self.get_kinematic_structure_entity_by_id`, `Connection6DoF.create_with_dofs`, `self.add_connection` (+4 more)
- Raises: `DuplicateSimulatorPropertyError` (If both worlds carry a `UniqueSimulatorProperty` of the same type; neither world is changed.); `WorldMergedWithItselfError` (If `other` is this world.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (13 sites) (cross-pkg: 13, intra-pkg: 11, dynamic: 0, tests: 47)
- Cross-package callers: `coraplex/src/coraplex/demonstrations.py:347 (RobotDemonstration.fetch_real_world)`, `coraplex/src/coraplex/testing.py:91 (attach_tool)`, `coraplex/src/coraplex/testing.py:113 (setup_world)`, `coraplex/src/coraplex/testing.py:114 (setup_world)`, `coraplex/src/coraplex/testing.py:122 (setup_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:77 (build_cram_world)` (+7 more)
- Intra-package callers: `semantic_digital_twin/scripts/new_robot_integration_helper.py:23 (<module>)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:380 (GazeboParser.merge_at_pose)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:598 (ProcthorObject.get_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:716 (ProcTHORParser.import_objects)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py:57 (create_hsrb_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:179 (BodyFactoryReplace._apply)` (+5 more)
- Test references: `test/conftest.py:345 (cylinder_bot_world)`, `test/conftest.py:521 (cylinder_bot_diff_world)`, `test/conftest.py:702 (_apartment_world_setup)`, `test/conftest.py:816 (apartment_world_pr2_copy_with_context)`, `test/conftest.py:955 (multi_story_building)` (+42 more)

#### `World._replace_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1959-L1973`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1959-L1973) (15 LOC)

```python
def _replace_with(self, other: World) -> None
```

**Explanation:** Replace all entities, kinematic structure, and state with those of `other`,
preserving registered callbacks and listeners.

**Parameters:**
- `other`: `World` — The world instance whose content replaces the current world.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.modify_world`, `self.clear`, `self._model_manager.model_change_callbacks.extend`, `self.state.state_change_callbacks.extend`, `self.merge_world`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:192 (ModelReloadSynchronizer.apply_reload)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_rollback_restores_world.py:176 (test_rollback_to_before_replace_with_raises)`, `test/semantic_digital_twin_test/test_worlds/test_rollback_restores_world.py:186 (test_rollback_after_replace_with_reverts_later_blocks)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3216 (test_replace_with_replaces_entities_and_kinematic_structure)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3245 (test_replace_with_transfers_degrees_of_freedom_and_state)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3267 (test_replace_with_preserves_registered_callbacks_and_notifies)` (+1 more)

#### `World.is_kinematic_structure_entity_in_world_by_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1975-L1983`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1975-L1983) (9 LOC)

```python
def is_kinematic_structure_entity_in_world_by_name(self, name: str) -> bool
```

**Explanation:** Returns `True` if any entity in `self.kinematic_structure_entities` has an unprefixed `name.name` equal to `name`. Used cross-package to check existence of named frames before spawning or attaching objects.

**Contract (Docstring):** Checks if there is a kinematic structure entity with the given name in the
world.

**Parameters:**
- `name`: `str` — Name to be checked

**Returns:** `bool` — True if the entity is in the world, False otherwise

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:304 (BulletWorldDemonstration.is_scene_populated)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:407 (FailureHandlingDemonstration.is_scene_populated)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:302 (GarmiCleanUpDemonstration.is_scene_populated)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:169 (MilkTransportDemonstration.is_scene_populated)`, `experiments/src/experiments/real_stretch_apartment_demo/demo.py:128 (StretchApartmentDemonstration.is_scene_populated)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:246 (test_fetched_world_accepts_new_specification_spawns)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2895 (test_is_kinematic_structure_entity_in_world_by_name)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2896 (test_is_kinematic_structure_entity_in_world_by_name)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3219 (test_replace_with_replaces_entities_and_kinematic_structure)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3220 (test_replace_with_replaces_entities_and_kinematic_structure)`

#### `World.move_branch_with_fixed_connection`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L1987-L2020`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L1987-L2020) (34 LOC)

```python
def move_branch_with_fixed_connection(self, branch_root: KinematicStructureEntity, new_parent: KinematicStructureEntity, enable_unsafe_inside_world_block: bool=False)
```

**Explanation:** Reparents `branch_root` under `new_parent` using a brand-new `FixedConnection` while preserving `branch_root`'s world pose. Updates forward kinematics (unless `enable_unsafe_inside_world_block=True`), evaluates `new_parent_T_child`, removes `branch_root.parent_connection`, and adds a `FixedConnection` with that static transform. Currently exercised only in tests (production code favors `move_branch` to preserve connection type and DOFs).

**Contract (Docstring):** Destroys the connection between branch_root and its parent, and moves it to a
new parent using a new connection of the same type. The pose of body with
respect to root stays the same.

> **Warning:**

    Move branch only works if the world structure is not currently fucked.

**Parameters:**
- `branch_root`: `KinematicStructureEntity` — The root of the branch to be moved.
- `new_parent`: `KinematicStructureEntity` — The new parent of the branch.
- `enable_unsafe_inside_world_block`: `bool` = `False` — See `move_branch`.

**Implementation Details:**
- Key calls: `self.add_connection`, `FixedConnection`, `self.remove_connection`, `self.compute_forward_kinematics`, `self.update_forward_kinematics`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/coraplex_test/test_transporting.py:842 (_hold_the_milk)`, `test/semantic_digital_twin_test/test_worlds/test_rollback_restores_world.py:96 (test_rollback_of_attachment_restores_free_pose)`, `test/semantic_digital_twin_test/test_worlds/test_rollback_restores_world.py:110 (test_reset_state_context_restores_by_degree_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2101 (test_reattach_child_to_new_parent)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2126 (test_reattach_child_to_new_parent_offline)`

#### `World.get_connections_of_branch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2022-L2033`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2022-L2033) (12 LOC)

```python
def get_connections_of_branch(self, root: KinematicStructureEntity) -> list[Connection]
```

**Explanation:** Collect all connections that are below root in the tree.

**Parameters:**
- `root`: `KinematicStructureEntity` — The root body of the branch

**Returns:** `list[Connection]` — List of all connections in the subtree rooted at the given body

**Implementation Details:**
- Key calls: `self._travel_branch`, `ConnectionCollector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:318 (HasRootKinematicStructureEntity.connections)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1382 (World.remove_branch_from_world)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_hsr_mujoco.py:134 (test_every_commanded_joint_the_hand_and_the_drive_are_driven_by_one_servo)`, `test/semantic_digital_twin_test/test_robots/test_pr2_mujoco.py:102 (test_every_commanded_joint_the_fingers_and_the_drive_are_driven_by_one_servo)`

#### `World.get_kinematic_structure_entities_of_branch`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2036-L2049`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2036-L2049) (14 LOC)

```python
@memoize
def get_kinematic_structure_entities_of_branch(self, root: KinematicStructureEntity) -> list[KinematicStructureEntity]
```

**Explanation:** Returns `[root]` followed by every descendant `KinematicStructureEntity` in the subtree beneath `root` by querying `rustworkx.descendants(self.kinematic_structure, root.index)`. Used cross-package and internally for subtree removal, branch queries, and semantic annotation scoping.

**Contract (Docstring):** Collect all bodies that are below root in the tree.

**Parameters:**
- `root`: `KinematicStructureEntity` — The root body of the branch

**Returns:** `list[KinematicStructureEntity]` — List of all bodies in the subtree rooted at the given body (including the root)

**Implementation Details:**
- Key calls: `rx.descendants`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 8, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:214 (lowest_collision_point_of)`, `coraplex/src/coraplex/locations/costmaps.py:424 (OccupancyCostmap.create_ray_mask_around_origin)`, `coraplex/src/coraplex/querying/predicates.py:47 (GripperOccupancy.check_manipulator_occupancy)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:174 (BodyFactoryReplace._apply)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:350 (NamedContainerKind.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:48 (MinimalRobot.from_branch_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:967 (EndEffector.held_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:326 (HasRootKinematicStructureEntity._kinematic_structure_entities)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1379 (World.remove_branch_from_world)` (+2 more)
- Test references: `test/semantic_digital_twin_test/test_specifications.py:2433 (test_mounting_a_door_carries_its_handle_and_entry_way_along)`

#### `World.get_direct_child_bodies_with_collision`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2051-L2060`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2051-L2060) (10 LOC)

```python
def get_direct_child_bodies_with_collision(self, start_body: Body) -> set[Body]
```

**Explanation:** Collect all child Bodies until a movable connection is found.

**Parameters:**
- `start_body`: `Body` — The starting body of the branch

**Returns:** `set[Body]` — A set of Bodies that are moved directly by only this connection.

**Implementation Details:**
- Key calls: `self._travel_branch`, `CollisionBodyCollector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:675 (HSRB._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:799 (PR2._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:792 (PR2._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/unitree_g1.py:551 (UnitreeG1._setup_collision_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/unitree_g1.py:544 (UnitreeG1._setup_collision_rules)`

#### `World._travel_branch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2062-L2075`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2062-L2075) (14 LOC)

```python
def _travel_branch(self, root_kinematic_structure_entity: KinematicStructureEntity, visitor: rustworkx.visit.DFSVisitor) -> None
```

**Explanation:** Apply a DFS Visitor to a subtree of the kinematic structure.

**Parameters:**
- `root_kinematic_structure_entity`: `KinematicStructureEntity` — Starting point of the search
- `visitor`: `rustworkx.visit.DFSVisitor` — This visitor to apply.

**Returns:** `None`

**Implementation Details:**
- Key calls: `rx.dfs_search`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2032 (World.get_connections_of_branch)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2059 (World.get_direct_child_bodies_with_collision)`

#### `World.move_branch`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2077-L2153`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2077-L2153) (77 LOC)

```python
def move_branch(self, branch_root: KinematicStructureEntity, new_parent: KinematicStructureEntity, enable_unsafe_inside_world_block: bool=False) -> None
```

**Explanation:** Reparents `branch_root` under `new_parent` while preserving both the branch's world pose and its original connection type and DOF UUIDs (keeping `WorldState` column layouts and external NumPy views valid). Validates shared world ownership (`MismatchingWorld`), short-circuits if already parented to `new_parent`, computes the relative transform via `compute_forward_kinematics` (optionally bypassing compiled FK via `enable_unsafe_inside_world_block` mid-transaction), clones the connection with `copy_with_new_parent`, swaps connections inside `modify_world()`, and—for `Connection6DoF`—assigns the preserved pose to `new_connection.origin` while zeroing passive DOF velocity, acceleration, and jerk.

**Contract (Docstring):** Move `branch_root` under `new_parent`, recreating its parent connection so
the connection type (and, for active joints, the degree of freedom) is preserved
and the branch keeps its world pose. No-op if `branch_root` is already a child
of `new_parent`.

Every connection keeps its degrees of freedom
(see `...world_entity.Connection.copy_with_new_parent`), so the world state
layout is unchanged and memory views bound to it stay valid. A
`Connection6DoF` carries its pose in those degrees of freedom, so instead of
recomputing a parent offset its origin is set to the world-preserving pose and its
derivatives are cleared.

**Parameters:**
- `branch_root`: `KinematicStructureEntity` — The root of the branch to be moved.
- `new_parent`: `KinematicStructureEntity` — The new parent of the branch.
- `enable_unsafe_inside_world_block`: `bool` = `False` — If `True`, compute the preserved pose with `_manually_compute_world_root_T_self` instead of the forward kinematics manager. This skips the FK recompile and lets the move happen within a single still-open `modify_world` block (used when attaching freshly created entities). It is slower than the FK manager.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `self.notify_state_change`, `self.modify_world`, `self.add_connection`, `self.remove_connection`, `self.compute_forward_kinematics`, `old_connection.copy_with_new_parent`, `HomogeneousTransformationMatrix`, `(self.compute_forward_kinematics(new_parent, old_connection.parent, enable_unsafe_inside_world_block) @ old_connection.p`, `self.update_forward_kinematics` (+1 more)
- Raises: `MismatchingWorld`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 5, dynamic: 0, tests: 22)
- Cross-package callers: `cramph/src/cramph/world_modification_nodes.py:44 (MoveBranch.on_start)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:390 (RelationalCircuitExperimentShelfLayer.spawn)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2662 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:310 (HasRootKinematicStructureEntity._mount_strategy)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:708 (IsStorageSpace.add_object)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:871 (HasSupportingSurface.add_supporting_surface)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:446 (Door._mount_strategy)`
- Test references: `test/coraplex_test/test_placing.py:48 (pr2_holding_milk)`, `test/cramph_test/test_statechart/test_moving_a_branch.py:166 (test_a_node_reading_a_moved_body_reads_it_below_its_new_parent)`, `test/cramph_test/test_statechart/test_moving_a_branch.py:179 (test_every_node_is_built_again_once_the_world_structure_changed)`, `test/cramph_test/test_statechart/test_moving_a_branch.py:191 (test_a_node_is_set_up_once_however_often_it_is_built)`, `test/cramph_test/test_statechart/test_moving_a_branch.py:206 (test_a_running_node_keeps_running_and_the_history_goes_on_across_a_rebuild)` (+17 more)

#### `World.move_branch_to_new_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2155-L2209`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2155-L2209) (55 LOC)

```python
def move_branch_to_new_world(self, new_root: KinematicStructureEntity) -> World
```

**Explanation:** Extracts the entire kinematic subtree rooted at `new_root` into a newly instantiated `World(name=self.name)` and removes it from `self` within simultaneous `modify_world()` contexts. Preserves exact joint state by snapshotting each branch DOF's state vector before transferring DOFs, detaching connections (including `new_root.parent_connection`), migrating entities, and re-adding internal connections to the new world.

**Contract (Docstring):** Copies the subgraph of the kinematic structure from the root body to a new world
and removes it from the old world.

The moved degrees of freedom keep their state, so every joint of the branch
stays where it was.

**Parameters:**
- `new_root`: `KinematicStructureEntity` — The root body of the subgraph to be copied.

**Returns:** `World` — A new `World` instance containing the copied subgraph.

**Implementation Details:**
- Key calls: `self.modify_world`, `new_world.modify_world`, `self.remove_degree_of_freedom`, `new_world.add_degree_of_freedom`, `self.remove_connection`, `self.remove_kinematic_structure_entity`, `new_world.add_connection`, `self.state[dof.id].data.copy`, `new_world.add_kinematic_structure_entity`, `self.compute_descendent_child_kinematic_structure_entities` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 7)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:66 (remove_root_and_move_children_into_new_worlds)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:169 (BodyFactoryReplace._apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_branch_moved_to_new_world_state.py:71 (test_branch_moved_to_new_world_keeps_its_joint_positions)`, `test/semantic_digital_twin_test/test_worlds/test_branch_moved_to_new_world_state.py:84 (test_branch_moved_to_new_world_keeps_its_joint_velocities)`, `test/semantic_digital_twin_test/test_worlds/test_branch_moved_to_new_world_state.py:106 (test_branch_moved_to_new_world_keeps_a_floating_body_orientation)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2962 (test_world_a_multi_body_branch_moved_into_replays_from_its_own_history)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2975 (test_world_a_multi_body_branch_moved_out_of_replays_from_its_own_history)` (+2 more)

#### `World.notify_state_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2212-L2234`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2212-L2234) (23 LOC)

```python
def notify_state_change(self, *, publish_changes: bool=True, **kwargs: Any) -> None
```

**Explanation:** Propagates numerical `WorldState` updates to forward kinematics and registered state-change callbacks. When inside `batch_state_changes()`, sets `_state_change_batch_has_collected_change = True` and defers notification; otherwise recomputes `_forward_kinematic_manager` whenever the world is non-empty and compiled kinematics match the current structure, suppressing external state callbacks while a `modify_world()` block is still open (deferring to block exit) and delegating to `self.state._notify_state_change` once outside.

**Contract (Docstring):** Announce a change of the state of this world to its state change callbacks.

Within `batch_state_changes` the batch announces it once when it ends,
with its own `publish_changes`. Within `modify_world` the outermost
block announces it when it ends.

**Parameters:**
- `publish_changes`: `bool` = `True`
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._state_change_batch_has_collected_change`
- Key calls: `self.state._notify_state_change`, `self.is_empty`, `self._forward_kinematic_manager.recompute`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 20, dynamic: 2, tests: 134)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:523 (SimulatedPlanExecutor._run)`, `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:210 (TaskFromEarlierPositions.build_for_trial)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:384 (CollisionMatrixTable.synchronize)`, `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:159 (ControlLoop.stop)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4644 (MujocoSynchronizer.restore_world_state)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4732 (MujocoSynchronizer._sim_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:232 (WorldModelSnapshot._apply_json_state)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:507 (WorldSynchronizer._apply_state)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:460 (AllowDefaultInCollision.set_robot_to_default_state)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:528 (AllowAlwaysInCollision.set_robot_to_rnd_state)` (+14 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:461 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:496 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:506 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:559 (test_grasping)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:590 (test_pick_up_multi)` (+129 more)

#### `World._notify_model_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2236-L2252`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2236-L2252) (17 LOC)

```python
def _notify_model_change(self, *, publish_changes: bool=True, **kwargs: Any) -> None
```

**Explanation:** Announce a change of the model of this world, first to its model change
callbacks and then to its state change callbacks, so a callback of both kinds
hears of the state after the model it belongs to.

**Parameters:**
- `publish_changes`: `bool` = `True`
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.validate`, `list`, `callback.update_previous_world_state`, `self.notify_state_change`, `self._model_manager.update_model_version_and_notify_callbacks`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:367 (WorldModelUpdateContextManager.__exit__)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:607 (TestCollisionGroups.test_collision_groups)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:690 (TestCollisionGroups.test_robot_base_and_external_body_connected_to_same_virtual_parent)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:407 (test_pr2_semantic_annotation)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:478 (test_tracy_semantic_annotation)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:486 (test_hsrb_semantic_annotation)` (+2 more)

#### `World.delete_orphaned_dofs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2254-L2262`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2254-L2262) (9 LOC)

```python
def delete_orphaned_dofs(self) -> None
```

**Explanation:** Remove every degree of freedom that neither a connection uses nor an actuator
drives.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.remove_degree_of_freedom`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:338 (WorldModelUpdateContextManager.__exit__)`

#### `World.compute_descendent_child_kinematic_structure_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2266-L2284`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2266-L2284) (19 LOC)

```python
@memoize
def compute_descendent_child_kinematic_structure_entities(self, kinematic_structure_entity: KinematicStructureEntity) -> list[KinematicStructureEntity]
```

**Explanation:** Computes the entities below a given KinematicStructureEntity in the world.

**Parameters:**
- `kinematic_structure_entity`: `KinematicStructureEntity` — The KinematicStructureEntity for which to compute descendants.

**Returns:** `list[KinematicStructureEntity]` — Every descendant once, each after its parent.

**Implementation Details:**
- Recursive implementation.
- Key calls: `self.compute_child_kinematic_structure_entities`, `descendants.append`, `descendants.extend`, `self.compute_descendent_child_kinematic_structure_entities`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2167 (World.move_branch_to_new_world)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:3314 (test_descendants_are_each_listed_once)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3322 (test_computing_descendants_leaves_the_children_unchanged)`

#### `World.compute_child_kinematic_structure_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2287-L2299`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2287-L2299) (13 LOC)

```python
@memoize
def compute_child_kinematic_structure_entities(self, kinematic_structure_entity: KinematicStructureEntity) -> list[KinematicStructureEntity]
```

**Explanation:** Computes the child entities of a given KinematicStructureEntity in the world.

**Parameters:**
- `kinematic_structure_entity`: `KinematicStructureEntity` — The KinematicStructureEntity for which to compute children.

**Returns:** `list[KinematicStructureEntity]` — A list of child KinematicStructureEntities.

**Implementation Details:**
- Key calls: `list`, `self.kinematic_structure.successors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:133 (dresser_from_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:131 (CenterLocalGeometryAndPreserveWorldPose._apply)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2277 (World.compute_descendent_child_kinematic_structure_entities)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:468 (KinematicStructureEntity.child_kinematic_structure_entities)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:2106 (test_reattach_child_to_new_parent)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2107 (test_reattach_child_to_new_parent)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3324 (test_computing_descendants_leaves_the_children_unchanged)`

#### `World.compute_parent_connection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2301-L2320`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2301-L2320) (20 LOC)

```python
def compute_parent_connection(self, kinematic_structure_entity: KinematicStructureEntity) -> Connection | None
```

**Explanation:** Computes the parent connection of a given KinematicStructureEntity in the world.

**Parameters:**
- `kinematic_structure_entity`: `KinematicStructureEntity` — The entityKinematicStructureEntity for which to compute the parent connection.

**Returns:** `Connection | None` — The parent connection of the given KinematicStructureEntity.

**Implementation Details:**
- Key calls: `self.kinematic_structure.get_edge_data`, `self.compute_parent_kinematic_structure_entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:461 (KinematicStructureEntity.parent_connection)`

#### `World.compute_parent_kinematic_structure_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2322-L2336`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2322-L2336) (15 LOC)

```python
def compute_parent_kinematic_structure_entity(self, kinematic_structure_entity: KinematicStructureEntity) -> KinematicStructureEntity | None
```

**Explanation:** Computes the parent KinematicStructureEntity of a given KinematicStructureEntity
in the world.

**Parameters:**
- `kinematic_structure_entity`: `KinematicStructureEntity` — The KinematicStructureEntity for which to compute the parent KinematicStructureEntity.

**Returns:** `KinematicStructureEntity | None` — The parent KinematicStructureEntity of the given KinematicStructureEntity. If the given KinematicStructureEntity is the root, None is returned.

**Implementation Details:**
- Key calls: `self.kinematic_structure.predecessors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2311 (World.compute_parent_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:475 (KinematicStructureEntity.parent_kinematic_structure_entity)`

#### `World.compute_chain_of_connections`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2339-L2351`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2339-L2351) (13 LOC)

```python
@memoize
def compute_chain_of_connections(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> list[Connection]
```

**Explanation:** Computes the ordered sequence of `Connection` edges traversing from `root` to `tip` anywhere in the kinematic tree. Calls `compute_chain_of_kinematic_structure_entities(root, tip)` to obtain the node path and resolves each consecutive pair `(entity_chain[i], entity_chain[i + 1])` via `self.get_connection()`.

**Contract (Docstring):** Computes the chain of connections between root and tip.

Can handle chains that start and end anywhere in the tree.

**Parameters:**
- `root`: `KinematicStructureEntity`
- `tip`: `KinematicStructureEntity`

**Returns:** `list[Connection]`

**Implementation Details:**
- Key calls: `self.get_connection`, `range`, `len`, `self.compute_chain_of_kinematic_structure_entities`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/src/coraplex/plans/failures.py:145 (MotionViolatedCollisionAvoidance.from_violation_in_world)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:620 (RobotKinematicChain.connections)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:605 (test_every_two_finger_gripper_drives_every_joint_up_to_its_fingertips)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:88 (test_compute_chain_of_connections_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:125 (test_compute_chain_of_connections_error_pr2)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:192 (test_chain_of_connections)`

#### `World.is_body_controlled`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2353-L2354`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2353-L2354) (2 LOC)

```python
def is_body_controlled(self, body: KinematicStructureEntity) -> bool
```

**Explanation:** Returns whether any connection on the kinematic chain from the world `root` down to `body` is controlled. It simply delegates to `is_controlled_connection_in_chain(self.root, body)`; currently unreferenced anywhere in the repo.

**Parameters:**
- `body`: `KinematicStructureEntity`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.is_controlled_connection_in_chain`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World.is_controlled_connection_in_chain`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2356-L2361`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2356-L2361) (6 LOC)

```python
def is_controlled_connection_in_chain(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> bool
```

**Explanation:** Checks whether at least one connection on the (split) chain between `root` and `tip` has `is_controlled == True`. It concatenates the two halves from `compute_split_chain_of_connections` and applies `any(...)` over their `is_controlled` flags, which for `ActiveConnection` means the connection has a hardware interface.

**Parameters:**
- `root`: `KinematicStructureEntity`
- `tip`: `KinematicStructureEntity`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `any`, `self.compute_split_chain_of_connections`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2354 (World.is_body_controlled)`

#### `World.compute_chain_reduced_to_controlled_connections`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2363-L2400`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2363-L2400) (38 LOC)

```python
def compute_chain_reduced_to_controlled_connections(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> tuple[KinematicStructureEntity, KinematicStructureEntity]
```

**Explanation:** Shrinks a root/tip chain to the outermost controlled connections, intended for collision-avoidance chain reduction. It finds the first and last connection with `is_controlled` in the concatenated split chain, raising `NoControlledConnectionInChainError` if none exist, then 'flips' the endpoint body depending on whether the connection lies in the upward or downward half (child vs. parent). Currently unreferenced.

**Contract (Docstring):** Removes root and tip links until they are both connected with a controlled
connection. Useful for implementing collision avoidance.

1. Compute the kinematic chain of bodies between root and tip.
2. Remove all entries from link_a downward until one is connected with a connection from this semantic annotation.
2. Remove all entries from link_b upward until one is connected with a connection from this semantic annotation.

**Parameters:**
- `root`: `KinematicStructureEntity` — start of the chain
- `tip`: `KinematicStructureEntity` — end of the chain

**Returns:** `tuple[KinematicStructureEntity, KinematicStructureEntity]` — start and end link of the reduced chain

**Implementation Details:**
- Key calls: `NoControlledConnectionInChainError`, `next`, `reversed`, `self.compute_split_chain_of_connections`
- Raises: `NoControlledConnectionInChainError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World.compute_split_chain_of_connections`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2403-L2434`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2403-L2434) (32 LOC)

```python
@memoize
def compute_split_chain_of_connections(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> tuple[list[Connection], list[Connection]]
```

**Explanation:** Returns the connections between `root` and `tip` as two lists: from `root` up to the lowest common ancestor and from the common ancestor down to `tip`. It builds entity chains via `compute_split_chain_of_kinematic_structure_entities`, appends/prepends the common ancestor, and maps consecutive entity pairs to connections with `get_connection(parent, child)`; returns `([], [])` when `root == tip`. Used cross-package (e.g. giskardpy) to find the joints relevant for a root→tip motion.

**Contract (Docstring):** Computes split chains of connections between 'root' and 'tip' bodies.

Returns tuple of two Connection lists: (root->common ancestor, tip->common ancestor). Returns empty lists if root==tip.

**Parameters:**
- `root`: `KinematicStructureEntity` — The starting `KinematicStructureEntity` object for the chain of connections.
- `tip`: `KinematicStructureEntity` — The ending `KinematicStructureEntity` object for the chain of connections.

**Returns:** `tuple[list[Connection], list[Connection]]` — A tuple of two lists: the first list contains `Connection` objects from the `root` to the common ancestor, and the second list contains `Connection` objects from the `tip` to the common ancestor.

**Implementation Details:**
- Key calls: `self.get_connection`, `range`, `len`, `self.compute_split_chain_of_kinematic_structure_entities`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:500 (BindsGoalReferenceFrame._bind_goal_reference_frame)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:155 (ForwardKinematicsManager.compose_expression)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2359 (World.is_controlled_connection_in_chain)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2378 (World.compute_chain_reduced_to_controlled_connections)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:158 (test_get_split_chain_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:618 (test_split_chain_of_connections)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:243 (test_split_chain_of_connections)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:259 (test_split_chain_of_connections_adjacent1)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:266 (test_split_chain_of_connections_adjacent2)` (+1 more)

#### `World.compute_split_chain_of_kinematic_structure_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2437-L2480`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2437-L2480) (44 LOC)

```python
@memoize
def compute_split_chain_of_kinematic_structure_entities(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> tuple[list[KinematicStructureEntity], list[KinematicStructureEntity], list[KinematicStructureEntity]]
```

**Explanation:** Computes the entity chain between two arbitrary tree nodes as `(root→LCA exclusive, [LCA], LCA→tip exclusive)`. It computes rustworkx index paths from the world root to each endpoint with `_compute_chain_of_kinematic_structure_entities_indexes`, finds the lowest common ancestor via `_find_lowest_common_ancestor`, and slices/reverses the paths, mapping indices back through `self.kinematic_structure`. Returns `([], [root], [])` when both endpoints are equal.

**Contract (Docstring):** Computes the chain between root and tip.

Can handle chains that start and end anywhere in the tree. :param root: The root KinematicStructureEntity to start the chain from

**Parameters:**
- `root`: `KinematicStructureEntity`
- `tip`: `KinematicStructureEntity` — The tip KinematicStructureEntity to end the chain at

**Returns:** `tuple[list[KinematicStructureEntity], list[KinematicStructureEntity], list[KinematicStructureEntity]]` — tuple containing 1. chain from root to the common ancestor (excluding common ancestor) 2. list containing just the common ancestor 3. chain from common ancestor to tip (excluding common ancestor)

**Implementation Details:**
- Key calls: `list`, `reversed`, `self._find_lowest_common_ancestor`, `self._compute_chain_of_kinematic_structure_entities_indexes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2420 (World.compute_split_chain_of_connections)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:136 (test_compute_split_chain_of_bodies_pr2)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:203 (test_split_chain_of_bodies)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:214 (test_split_chain_of_bodies_adjacent1)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:225 (test_split_chain_of_bodies_adjacent2)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:236 (test_split_chain_of_bodies_identical)`

#### `World._find_lowest_common_ancestor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2482-L2501`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2482-L2501) (20 LOC)

```python
def _find_lowest_common_ancestor(self, root_path: list[int], tip_path: list[int]) -> int
```

**Explanation:** Find the index of the lowest common ancestor, which is the index where the two
paths diverge, minus 1.

**Parameters:**
- `root_path`: `list[int]` — The path from the root to the first entity.
- `tip_path`: `list[int]` — The path from the root to the second entity.

**Returns:** `int` — The index where the paths diverge.

**Implementation Details:**
- Key calls: `len`, `np.where`, `np.array`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2466 (World.compute_split_chain_of_kinematic_structure_entities)`

#### `World.compute_chain_of_kinematic_structure_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2504-L2515`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2504-L2515) (12 LOC)

```python
@memoize
def compute_chain_of_kinematic_structure_entities(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> list[KinematicStructureEntity]
```

**Explanation:** Computes the chain between root and tip.

Can handle chains that start and end anywhere in the tree.

**Parameters:**
- `root`: `KinematicStructureEntity`
- `tip`: `KinematicStructureEntity`

**Returns:** `list[KinematicStructureEntity]` — Returns `[self.kinematic_structure[index] for index in path_indeces]`.

**Implementation Details:**
- Key calls: `self._compute_chain_of_kinematic_structure_entities_indexes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:599 (RobotKinematicChain._kinematic_structure_entities)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2347 (World.compute_chain_of_connections)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:59 (test_compute_chain_of_bodies_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:444 (test_an_arm_covers_the_chain_down_to_its_end_effector)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:178 (test_chain_of_bodies)`

#### `World._compute_chain_of_kinematic_structure_entities_indexes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2518-L2534`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2518-L2534) (17 LOC)

```python
@memoize
def _compute_chain_of_kinematic_structure_entities_indexes(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> list[int]
```

**Explanation:** Computes the chain between root and tip.

Can handle chains that start and end anywhere in the tree.

**Parameters:**
- `root`: `KinematicStructureEntity`
- `tip`: `KinematicStructureEntity`

**Returns:** `list[int]`

**Implementation Details:**
- Key calls: `len`, `rx.all_shortest_paths`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2458 (World.compute_split_chain_of_kinematic_structure_entities)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2461 (World.compute_split_chain_of_kinematic_structure_entities)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2512 (World.compute_chain_of_kinematic_structure_entities)`

#### `World.compute_forward_kinematics`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2537-L2560`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2537-L2560) (24 LOC)

```python
def compute_forward_kinematics(self, root: KinematicStructureEntity, tip: KinematicStructureEntity, enable_unsafe_inside_world_block: bool=False) -> HomogeneousTransformationMatrix
```

**Explanation:** Returns the symbolic-free numeric pose `root_T_tip` as a `HomogeneousTransformationMatrix` with reference/child frames set. Normally it delegates to the compiled `_forward_kinematic_manager.compute(root, tip)`; with `enable_unsafe_inside_world_block=True` it instead walks parent connections via `_manually_compute_entity_a_T_entity_b`, which works for entities added inside a still-open `modify_world()` block before FK is recompiled. Core API used by `transform`, giskardpy, coraplex and many tests.

**Contract (Docstring):** Compute the forward kinematics from the root KinematicStructureEntity to the tip
KinematicStructureEntity.

Calculate the transformation matrix representing the pose of the tip
KinematicStructureEntity relative to the root KinematicStructureEntity.

**Parameters:**
- `root`: `KinematicStructureEntity` — Root KinematicStructureEntity, for which the kinematics are computed.
- `tip`: `KinematicStructureEntity` — Tip KinematicStructureEntity, to which the kinematics are computed.
- `enable_unsafe_inside_world_block`: `bool` = `False` — Whether to use the forward kinematic manager

**Returns:** `HomogeneousTransformationMatrix` — Transformation matrix representing the relative pose of the tip KinematicStructureEntity with respect to the root KinematicStructureEntity.

**Implementation Details:**
- Key calls: `self._manually_compute_entity_a_T_entity_b`, `self._forward_kinematic_manager.compute`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 9, dynamic: 0, tests: 40)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:507 (KitchenPointingScenario.build_motion_statechart)`, `experiments/src/experiments/robocasa_kitchen_demo.py:383 (_spawn_robot_and_prepare_pick_up.perform)`, `experiments/src/experiments/robocasa_kitchen_demo.py:400 (_spawn_robot_and_prepare_pick_up.perform)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:273 (Fingertips._facing_point)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:146 (ConnectionSpecification.reconnect)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2010 (World.move_branch_with_fixed_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2130 (World.move_branch)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2117 (World.move_branch)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2744 (World.transform)` (+3 more)
- Test references: `test/experiments_test/real_stretch_demo_test/test_real_stretch_demo_process_boundary.py:67 (test_demonstration_runs_against_a_controller_in_another_process)`, `test/experiments_test/real_stretch_demo_test/test_real_stretch_demo_process_boundary.py:70 (test_demonstration_runs_against_a_controller_in_another_process)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:512 (TestCartesianPositionTrajectory.compare_trajectories)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:792 (TestCartesianTasks.test_simple_cartesian_pose)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1008 (TestCartesianTasks.test_cart_goal_1eef)` (+35 more)

#### `World.compose_forward_kinematics_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2562-L2572`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2562-L2572) (11 LOC)

```python
def compose_forward_kinematics_expression(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> HomogeneousTransformationMatrix
```

**Explanation:** Returns the symbolic (CasADi-backed) forward-kinematics expression for `root_T_tip` in terms of DOF position variables, delegating to `_forward_kinematic_manager.compose_expression`. This is the most heavily used cross-package entry point (31 external references), especially by giskardpy's QP task/goal construction, which needs differentiable pose expressions rather than numbers.

**Parameters:**
- `root`: `KinematicStructureEntity` — The root KinematicStructureEntity in the kinematic chain. It determines the starting point of the forward kinematics calculation.
- `tip`: `KinematicStructureEntity` — The tip KinematicStructureEntity in the kinematic chain. It determines the endpoint of the forward kinematics calculation.

**Returns:** `HomogeneousTransformationMatrix` — An expression representing the computed forward kinematics of the tip KinematicStructureEntity relative to the root KinematicStructureEntity.

**Implementation Details:**
- Key calls: `self._forward_kinematic_manager.compose_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (31 sites) (cross-pkg: 31, intra-pkg: 2, dynamic: 0, tests: 13)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:118 (LookAtAction._world_P_target)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:77 (PoseReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:114 (PositionReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:140 (OrientationReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:177 (PointingAt.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:218 (VectorsAligned.build_artifacts)` (+25 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:87 (RerunModelCallback._compile_body_fks)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:157 (CollisionDetectorModelUpdater.compile_collision_fks)`
- Test references: `test/cramph_test/test_statechart/test_moving_a_branch.py:91 (NodeObservingABodyPastAPosition.build_artifacts)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:730 (test_pointing_follows_a_goal_point_given_as_an_expression_of_a_moving_frame)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:665 (test_a_forward_kinematics_expression_is_read_over_the_reading_world)`, `test/semantic_digital_twin_test/test_orm/test_orm.py:449 (test_a_pose_given_by_the_world_state_is_stored_as_it_stands)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:221 (test_compute_fk_np_l_elbow_flex_joint_pr2)` (+8 more)

#### `World.compute_forward_kinematics_np`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2574-L2591`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2574-L2591) (18 LOC)

```python
def compute_forward_kinematics_np(self, root: KinematicStructureEntity, tip: KinematicStructureEntity) -> NpMatrix4x4
```

**Explanation:** Fast numeric FK returning `root_T_tip` as a raw 4x4 numpy array. It calls `_forward_kinematic_manager.compute_np(root, tip)` (cached compiled evaluation) and returns a `.copy()` so callers cannot mutate the cached buffer. Used heavily in tests and by performance-sensitive consumers such as collision checking and simulators.

**Contract (Docstring):** Compute the forward kinematics from the root KinematicStructureEntity to the tip
KinematicStructureEntity, root_T_tip and return it as a 4x4 numpy ndarray.

Calculate the transformation matrix representing the pose of the tip
KinematicStructureEntity relative to the root KinematicStructureEntity,
expressed as a numpy ndarray.

**Parameters:**
- `root`: `KinematicStructureEntity` — Root KinematicStructureEntity, for which the kinematics are computed.
- `tip`: `KinematicStructureEntity` — Tip KinematicStructureEntity, to which the kinematics are computed.

**Returns:** `NpMatrix4x4` — Transformation matrix representing the relative pose of the tip KinematicStructureEntity with respect to the root KinematicStructureEntity.

**Implementation Details:**
- Key calls: `self._forward_kinematic_manager.compute_np(root, tip).copy`, `self._forward_kinematic_manager.compute_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 4, dynamic: 3, tests: 107)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:481 (PouringAction._mouth_height_above_tool_frame)`, `giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:88 (ForwardKinematicsBinding.change_root)`, `giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:114 (ForwardKinematicsBinding.bind)`, `giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:137 (SetOdometry.on_start)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:482 (TracyTable.top_z)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:504 (IsGraspable.grasp_surface)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:114 (RayTracer.add_missing_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:133 (RayTracer.update_transforms)`
- Test references: `test/coraplex_test/test_designator/test_physically_simulated_mobile_robot.py:47 (test_the_hsrb_raises_its_torso_and_drives_to_where_it_is_sent)`, `test/coraplex_test/test_hsr_mujoco_demo.py:64 (test_the_milk_ends_where_it_is_set_down_on_the_table)`, `test/coraplex_test/test_tool_based_actions.py:323 (test_pouring_action_pour_point_lands_on_target_container_center)`, `test/giskardpy_test/test_executor/test_mujoco_live_control.py:69 (test_the_simulated_arm_reaches_the_pose_giskard_commands_live)`, `test/giskardpy_test/test_executor/test_pr2_mujoco_live_drive.py:55 (test_the_simulated_base_reaches_the_pose_giskard_commands_live)` (+102 more)

#### `World.update_forward_kinematics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2593-L2610`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2593-L2610) (18 LOC)

```python
def update_forward_kinematics(self) -> None
```

**Explanation:** Bring the forward kinematics of the world up to date.

The expressions are recompiled only when the kinematic structure has changed
since they were last built, which is what makes this affordable to call
defensively. The values are always recomputed, because degree-of-freedom state
can change without any model change and leaves no trace in
`ModelRevision`.

> **Warning:**
    Use this method if you need to live update the forward kinematic inside a with self.modify_world(): block.
    Use with caution, as this only works if the world structure is not currently broken, and thus may lead to
    crashes if its not the case.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._forward_kinematic_manager.recompute`, `self._forward_kinematic_manager.notify_model_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:291 (Aperture.create_with_new_region_in_world_from_body)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:329 (Aperture._remove_aperture_geometry_from_parent)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2009 (World.move_branch_with_fixed_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2112 (World.move_branch)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:2360 (test_entry_way_stays_in_place_when_the_door_swings)`, `test/semantic_digital_twin_test/test_specifications.py:2414 (test_entry_way_stays_in_place_when_a_sliding_door_opens)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:529 (test_update_forward_kinematics_refreshes_values_without_a_model_change)`

#### `World._manually_compute_entity_a_T_entity_b`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2612-L2640`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2612-L2640) (29 LOC)

```python
def _manually_compute_entity_a_T_entity_b(self, entity_a: KinematicStructureEntity, entity_b: KinematicStructureEntity) -> HomogeneousTransformationMatrix
```

**Explanation:** Computes `entity_a_T_entity_b` without the compiled FK manager by building `root_T_a` and `root_T_b` (identity for the world root, otherwise `_manually_compute_world_root_T_self`), then evaluating `root_T_a.inverse() @ root_T_b` and wrapping it in a `HomogeneousTransformationMatrix` with `entity_a`/`entity_b` frames. It is the fallback path of `compute_forward_kinematics(..., enable_unsafe_inside_world_block=True)`.

**Contract (Docstring):** Computes the transform entity_a_T_entity_b without using the forward kinematics
manager.

**Parameters:**
- `entity_a`: `KinematicStructureEntity` — The entity which is going to be the reference frame of the transform
- `entity_b`: `KinematicStructureEntity` — The entity which is going to be the child frame of the transform

**Returns:** `HomogeneousTransformationMatrix`

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `(root_T_reference.inverse() @ root_T_target).evaluate`, `root_T_reference.inverse`, `self._manually_compute_world_root_T_self`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2560 (World.compute_forward_kinematics)`

#### `World._manually_compute_world_root_T_self`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2642-L2666`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2642-L2666) (25 LOC)

```python
def _manually_compute_world_root_T_self(self, entity: KinematicStructureEntity) -> HomogeneousTransformationMatrix
```

**Explanation:** Builds the symbolic `world_root_T_entity` expression by walking up `parent_connection.origin_expression` products until reaching the entity's world root. It avoids FK recompilation, so it can be used for entities added in the currently active `modify_world()` block; returns the un-evaluated product expression.

**Contract (Docstring):** Computes world_root_T_self without using the world's forward kinematics manager.

This is done to avoid having to recompile and compute the forwardkinematics in
this case. This can be used in cases were you need to calculate global poses for
Kinematic Structure Entities which have been added to the world in the currently
active World.modify_world() block.

**Parameters:**
- `entity`: `KinematicStructureEntity` — The entity to compute the root_T_entity for.

**Returns:** `HomogeneousTransformationMatrix` — The root_T_entity of the entity.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2629 (World._manually_compute_entity_a_T_entity_b)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2634 (World._manually_compute_entity_a_T_entity_b)`

#### `World.clear`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2669-L2687`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2669-L2687) (19 LOC)

```python
def clear(self)
```

**Explanation:** Resets the world completely: removes all entities via `_clear_world_entities`, clears the `WorldState`, the entity hash table, the model manager's modification blocks (starting a fresh `WorldModelModificationBlock` and recording `version_at_last_clear`), memoization caches, model- and state-change callbacks, then reruns `__post_init__`. Used by adapters/synchronizers (cross-package) that rebuild a world from scratch; after a clear, `rollback_to_version` refuses to go behind the clear point.

**Contract (Docstring):** Clears all stored data and resets the state of the instance.

The modification history restarts empty, without the removals of the
modification block this is called in.

**Implementation Details:**
- Key calls: `self.__post_init__`, `self.state.state_change_callbacks.clear`, `self._model_manager.model_change_callbacks.clear`, `clear_memoization_cache`, `WorldModelModificationBlock`, `self._model_manager.model_modification_blocks.clear`, `self._world_entity_hash_table.clear`, `self.state.clear`, `self._clear_world_entities`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:115 (SelfCollisionMatrixInterface.load_urdf)`, `robokudo/src/robokudo/io/storage_reader_interface.py:237 (StorageReaderInterface._restore_full_world)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1957 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1970 (World._replace_with)`

#### `World._clear_world_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2689-L2715`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2689-L2715) (27 LOC)

```python
def _clear_world_entities(self)
```

**Explanation:** Destructively removes every world entity in a dependency-safe order: semantic annotations in reverse insertion order, then connections (before bodies, because rustworkx would silently drop edges otherwise), then kinematic structure entities, then actuators (which reference DOFs), then degrees of freedom. Called by `clear`; leaves the world unusable on its own.

**Contract (Docstring):** Clears all world entities from the world.

> **Warning:**
    Super destructive, world will be unusable after this call.

**Implementation Details:**
- Key calls: `copy`, `self.remove_degree_of_freedom`, `self.remove_actuator`, `self.remove_kinematic_structure_entity`, `self.remove_connection`, `reversed`, `self.remove_semantic_annotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1938 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2676 (World.clear)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:2637 (test_clearing_the_world_detaches_connections)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2940 (assert_rebuilds_to_same_structure)`

#### `World.is_empty`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2717-L2721`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2717-L2721) (5 LOC)

```python
def is_empty(self)
```

**Explanation:** Implementation defined in source.

**Returns:** Returns True if the world contains no kinematic_structure_entities, else False.

**Implementation Details:**
- Key calls: `bool`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 6, tests: 8)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:140 (CollisionDetectorModelUpdater.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:191 (CollisionDetectorStateUpdater.on_state_change)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:165 (CollisionManager.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:460 (BulletCollisionDetector.sync_world_model)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:795 (World.validate)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:829 (World.root)` (+1 more)
- Test references: `test/robokudo_test/test_pipeline_world.py:47 (TestWorldOfAPipeline.test_pipeline_without_a_world_perceives_into_an_empty_world_of_its_own)`, `test/robokudo_test/test_process.py:255 (TestPerceptionWorld.test_without_a_shared_world_perceives_into_an_empty_world_of_its_own)`, `test/robokudo_test/test_storage_roundtrip_pipeline.py:148 (TestStorageRoundtripPipeline.test_store_and_replay_sensor_data_roundtrip)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:124 (test_stages_cover_the_ripeness_scale_without_overlap)`, `test/semantic_digital_twin_test/test_specifications.py:296 (test_world_specification_robotless)` (+3 more)

#### `World.transform`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2723-L2748`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2723-L2748) (26 LOC)

```python
def transform(self, spatial_object: GenericSpatialType, target_frame: KinematicStructureEntity) -> GenericSpatialType
```

**Explanation:** Re-expresses a spatial object (point, vector, pose, transform, …) in `target_frame`. It raises `MissingReferenceFrameError` if the object has no `reference_frame`, returns it unchanged if already in the target frame, and otherwise computes `target_frame_T_reference_frame` via `compute_forward_kinematics` and delegates to the spatial type's own `transform` method. One of the most used SDT APIs across giskardpy, coraplex, segmind and robokudo.

**Contract (Docstring):** Transform a given spatial object from its reference frame to a target frame.

How the transformation applies is the spatial type's own business -- see
`krrood_spatial_math.spatial_types.SpatialType.transform`
-- so a type that needs more than a matrix multiplication says so itself.

**Parameters:**
- `spatial_object`: `GenericSpatialType` — The spatial object to be transformed.
- `target_frame`: `KinematicStructureEntity` — The target KinematicStructureEntity frame to which the spatial object should be transformed.

**Returns:** `GenericSpatialType` — The spatial object, of the same type, expressed in the target frame.

**Implementation Details:**
- Key calls: `spatial_object.transform`, `self.compute_forward_kinematics`, `MissingReferenceFrameError`
- Raises: `MissingReferenceFrameError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (39 sites) (cross-pkg: 39, intra-pkg: 23, dynamic: 5, tests: 82)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:493 (ShapeSortingPlan.release_pose_over)`, `coraplex/src/coraplex/locations/locations.py:87 (CostmapLocation._in_world)`, `coraplex/src/coraplex/perception.py:187 (Detection.apply_to)`, `coraplex/src/coraplex/perception.py:196 (Detection.apply_to)`, `coraplex/src/coraplex/robot_plans/actions/core/misc.py:219 (MoveToReach.standing_pose)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:161 (FaceAtAction._target_at_base_height)` (+33 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:390 (GraspClutter6DScene._create_object_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:631 (Sage10kDoor.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:689 (Sage10kDoor._create_handle_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:705 (Sage10kDoor._create_handle_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:694 (PlaceIsOccupied.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:220 (Fingertips.separation)` (+17 more)
- Test references: `test/coraplex_test/conftest.py:101 (grasp_point_of)`, `test/coraplex_test/test_bowl_and_cup.py:102 (KitchenWithFilledDrawer.world_T_bowl_goal)`, `test/coraplex_test/test_bowl_and_cup.py:112 (KitchenWithFilledDrawer.world_T_cup_goal)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:795 (test_facing)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:983 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)` (+77 more)

#### `World.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2750-L2767`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2750-L2767) (18 LOC)

```python
def __deepcopy__(self, memo)
```

**Explanation:** Deep-copies a world by replaying history rather than copying objects: it creates a new `World` with the same name, registers it in `memo`, and inside `new_world.modify_world()` re-applies every recorded `WorldModelModificationBlock` via `update_references_for_world_and_apply`, finally merging the source `WorldState` into the copy. This guarantees the copy has independent entities with identical structure and state.

**Parameters:**
- `memo`

**Implementation Details:**
- Key calls: `new_world.modify_world`, `modification_block.update_references_for_world_and_apply`, `new_world.state.merge_state`, `World`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `World.visualize_world_structure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2769-L2794`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2769-L2794) (26 LOC)

```python
def visualize_world_structure(self) -> Image
```

**Explanation:** Renders the kinematic tree with `rustworkx.visualization.graphviz_draw`, labelling nodes with entity names (filled light gray) and edges with the connection class name. Returns a PIL `Image` for quick debugging inspection of the topology.

**Contract (Docstring):** Visualizes the kinematic structure of the world using Graphviz in a topological
way. This is not meant to be a beautiful visualization, but a functional way at
all to quickly inspect the structure.

Each node in the graph represents a KinematicStructureEntity, and each edge
represents a Connection between entities. The nodes are labeled with the names
of the entities, and the edges are labeled with the types of connections.

Plot by calling `world.plot_world_structure().show()`.

**Returns:** `Image` — An Image object containing the visualization of the world's kinematic structure.

**Implementation Details:**
- Key calls: `graphviz_draw`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/new_robot_integration_helper.py:20 (<module>)`

#### `World.modify_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2798-L2814`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2798-L2814) (17 LOC)

```python
def modify_world(self, publish_changes: bool=True) -> WorldModelUpdateContextManager
```

**Explanation:** Opens a model-modification transaction by returning a `WorldModelUpdateContextManager`. All entity additions/removals inside the (possibly nested) block are recorded into the current `WorldModelModificationBlock`; when the outermost block exits the world recompiles derived structures (FK, memoization), notifies model-change callbacks and, if `publish_changes`, publishes to synchronized worlds. This is the central mutation API of SDT (49 cross-package and ~900 test uses); memoized queries may be stale inside an open block.

**Contract (Docstring):** Open a block of modifications that the world records, announces and publishes as
one when the outermost open block closes.

> **Warning:** Memoized queries, such as `root` and the lookups by name,
    keep the answer they first gave inside an open block until the outermost
    block closes, so they may not reflect modifications made since.

**Parameters:**
- `publish_changes`: `bool` = `True` — Whether the modifications are published to synchronized worlds.

**Returns:** `WorldModelUpdateContextManager`

**Implementation Details:**
- Key calls: `WorldModelUpdateContextManager`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (49 sites) (cross-pkg: 49, intra-pkg: 92, dynamic: 15, tests: 892)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:314 (BulletWorldDemonstration.populate_scene)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:315 (GarmiCleanUpDemonstration.populate_scene)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:341 (MontessoriScene.populate)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:116 (build_world)`, `coraplex/src/coraplex/plans/underspecified.py:619 (ActionTrial._catch_up)`, `coraplex/src/coraplex/testing.py:90 (attach_tool)` (+43 more)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:65 (remove_root_and_move_children_into_new_worlds)`, `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:129 (parse_fbx_file_to_world_mapping_daos)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:140 (ArtVipDatasetLoader.load)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:181 (FBXParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:268 (GazeboParser.parse_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:489 (GazeboParser.parse_model)` (+86 more)
- Test references: `test/conftest.py:276 (mini_world)`, `test/conftest.py:304 (cylinder_bot_world)`, `test/conftest.py:312 (cylinder_bot_world)`, `test/conftest.py:358 (self_collision_bot_world)`, `test/conftest.py:493 (cylinder_bot_diff_world)` (+887 more)

#### `World.batch_state_changes`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2816-L2830`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2816-L2830) (15 LOC)

```python
def batch_state_changes(self, publish_changes: bool=True) -> WorldStateBatchContextManager
```

**Explanation:** Returns a `WorldStateBatchContextManager` that suppresses individual state-change notifications inside the block and emits a single `notify_state_change` (optionally published) on exit. Useful when setting a whole joint configuration at once so callbacks/synchronizers fire only once.

**Contract (Docstring):** Collect the state changes made inside the context into a single notification.

Use this when writing several degrees of freedom that belong to one logical
change, such as a whole configuration.

**Parameters:**
- `publish_changes`: `bool` = `True` — Whether the resulting notification publishes the changes.

**Returns:** `WorldStateBatchContextManager`

**Implementation Details:**
- Key calls: `WorldStateBatchContextManager`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 8)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:126 (TaskWithJointsUnwound.build_for_trial)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:121 (JointState.apply_to)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:302 (test_batching_state_changes_announces_them_once)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:325 (test_batching_without_a_state_change_announces_nothing)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:338 (test_nested_batches_of_state_changes_announce_them_once)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:336 (test_nested_batches_of_state_changes_announce_them_once)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:350 (test_batching_state_changes_forwards_its_publish_changes)` (+3 more)

#### `World.reset_state_context`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2832-L2833`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2832-L2833) (2 LOC)

```python
def reset_state_context(self) -> ResetStateContextManager
```

**Explanation:** Returns a `ResetStateContextManager` which snapshots the world state on entry and restores it on exit. Used cross-package (e.g. for planning/reasoning 'what-if' evaluations) to temporarily move joints without permanently altering the world.

**Returns:** `ResetStateContextManager`

**Implementation Details:**
- Key calls: `ResetStateContextManager`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 3, tests: 13)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:512 (ActionTrial.succeeds)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:430 (AllowDefaultInCollision._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:499 (AllowAlwaysInCollision._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:584 (AllowNeverInCollision._update)`
- Test references: `test/coraplex_test/test_tracy_montessori_demo.py:59 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1838 (test_repeated_collision_pr2_apartment_does_not_increase_execution_time)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:467 (test_opening_the_gripper_moves_the_facing_points_apart)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:490 (test_the_meeting_point_can_be_read_for_another_state_and_the_world_stands_back_up)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:520 (test_the_travel_is_read_between_the_grippers_own_open_and_closed_states)` (+8 more)

#### `World.get_world_model_manager`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2835-L2836`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2835-L2836) (2 LOC)

```python
def get_world_model_manager(self) -> WorldModelManager
```

**Explanation:** Accessor returning the world's private `WorldModelManager` (`self._model_manager`), which owns the modification-block history, version counter and model-change callbacks. Used by synchronizers and callbacks in other packages to inspect versions or register for model changes.

**Returns:** `WorldModelManager`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 18, dynamic: 2, tests: 45)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:510 (ActionTrial.succeeds)`, `coraplex/src/coraplex/plans/underspecified.py:588 (ActionTrial._copy)`, `coraplex/src/coraplex/plans/underspecified.py:604 (ActionTrial._take_copy)`, `coraplex/src/coraplex/plans/underspecified.py:617 (ActionTrial._catch_up)`, `cramph/src/cramph/compiler.py:260 (StatechartCompiler._world_revision)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:197 (StateVelocityReader.velocities)` (+2 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:81 (FetchWorldServer.get_modifications_as_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:90 (FetchWorldServer.get_payload_as_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:78 (Synchronizer.publishing_in_order)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:296 (WorldSynchronizer.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:353 (WorldSynchronizer._publish_or_defer)`, `semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:158 (ModelChangeCallback.__post_init__)` (+12 more)
- Test references: `test/coraplex_test/test_optional_visualization.py:216 (test_rviz_publishes_through_its_node_while_its_executor_runs)`, `test/coraplex_test/world_snapshot.py:43 (WorldSnapshot.capture)`, `test/robokudo_test/test_camera_replay.py:155 (_snapshot)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:1088 (test_moving_the_connection_frame_of_a_connection_already_on_its_axis_changes_nothing)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:103 (test_service_callback_success)` (+40 more)

#### `World.modification_history`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2839-L2843`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2839-L2843) (5 LOC)

```python
@property
def modification_history(self) -> list[WorldModelModificationBlock]
```

**Explanation:** Property exposing the list of applied `WorldModelModificationBlock`s (oldest first) from the model manager. It is the basis for deep-copying, rollback and world replication/persistence.

**Returns:** `list[WorldModelModificationBlock]` — The modification blocks that were applied to this world, oldest first.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 1, tests: 5)
- Cross-package callers: `experiments/src/experiments/querying.py:422 (_q_world_modifications)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:76 (WorldMapping.from_domain_object)`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:170 (test_world_modification_history_lists_the_applied_blocks)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:171 (test_world_modification_history_lists_the_applied_blocks)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:229 (test_a_split_is_reproduced_in_a_synchronized_world)`, `test/semantic_digital_twin_test/test_worlds/test_rollback_restores_world.py:165 (test_rollback_of_merged_world_adds_nothing_back)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2887 (test_modification_block_after_a_partially_applied_one_records_only_its_own_modifications)`

#### `World.rollback_modification_blocks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2845-L2877`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2845-L2877) (33 LOC)

```python
def rollback_modification_blocks(self, count: int=1) -> list[WorldModelModificationBlock]
```

**Explanation:** Reverts the last `count` completed modification blocks, most recent first. It validates against history length (raising `InsufficientModificationHistoryError`), explicitly handles `count == 0` (avoiding the `[-0:]` slicing pitfall), and calls `block.revert(world=self)` inside a fresh `modify_world()` per block so the rollback itself is recorded as new history. Returns the reverted blocks.

**Contract (Docstring):** Revert the most recently completed modification blocks, restoring the world to
the state it was in before they were applied.

Reverting a block is itself recorded as a new modification block (see
`WorldModification.revert`), so the history retains a full account of what
happened, including the rollback.

**Parameters:**
- `count`: `int` = `1` — How many of the most recently completed modification blocks to revert, starting with the most recent.

**Returns:** `list[WorldModelModificationBlock]` — The modification blocks that were rolled back, most recent first.

**Implementation Details:**
- Key calls: `self.modify_world`, `block.revert`, `list`, `reversed`, `len`, `InsufficientModificationHistoryError`
- Raises: `InsufficientModificationHistoryError` (If the history contains fewer than `count` completed modification blocks.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2909 (World.rollback_to_version)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:1271 (TestRolledBackCollisionRules.test_rollback_removes_a_rule_the_matrix_was_computed_with)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:1403 (TestRuleListedAgain.test_rollback_removes_only_the_rule_listed_last)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:210 (test_rolling_back_a_split_restores_the_whole_shape)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:3131 (test_a_split_part_and_its_rollback_reach_a_synchronized_world)`, `test/semantic_digital_twin_test/test_worlds/test_rollback_restores_world.py:165 (test_rollback_of_merged_world_adds_nothing_back)` (+3 more)

#### `World.rollback_to_version`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2879-L2909`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2879-L2909) (31 LOC)

```python
def rollback_to_version(self, version: int) -> list[WorldModelModificationBlock]
```

**Explanation:** Rolls the world back to a target model version by computing how many blocks to revert and delegating to `rollback_modification_blocks`. It raises `InvalidRollbackVersionError` if the version is outside `[0, current]` and `RollbackBeforeClearError` if the target predates the last `clear()`. Used e.g. by planners to undo speculative world edits.

**Contract (Docstring):** Roll back the world's modification history to the given version, undoing every
modification block completed since.

**Parameters:**
- `version`: `int` — The target `WorldModelManager.version` to roll back to, e.g. taken from an earlier `WorldModelManager.revision`.

**Returns:** `list[WorldModelModificationBlock]` — The modification blocks that were rolled back, most recent first.

**Implementation Details:**
- Key calls: `self.rollback_modification_blocks`, `RollbackBeforeClearError`, `InvalidRollbackVersionError`
- Raises: `InvalidRollbackVersionError` (If `version` is not a version the world has already reached.); `RollbackBeforeClearError` (If `version` is from before `clear` last emptied the history.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 12)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:540 (ActionTrial.succeeds)`
- Test references: `test/coraplex_test/world_snapshot.py:52 (WorldSnapshot.restore)`, `test/semantic_digital_twin_test/test_worlds/test_copies_keep_simulator_properties.py:262 (test_rollback_of_world_property_addition_removes_it)`, `test/semantic_digital_twin_test/test_worlds/test_modification_block_lifecycle.py:131 (test_rollback_of_connection_origin_update_restores_it)`, `test/semantic_digital_twin_test/test_worlds/test_rollback_restores_world.py:83 (test_rollback_of_body_removal_reconnects_it)`, `test/semantic_digital_twin_test/test_worlds/test_rollback_restores_world.py:98 (test_rollback_of_attachment_restores_free_pose)` (+7 more)

#### `World.ray_tracer`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2912-L2918`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2912-L2918) (7 LOC)

```python
@cached_property
def ray_tracer(self) -> RayTracer
```

**Explanation:** Cached property that lazily creates a `RayTracer(self)` for ray casting against the world's collision geometry. The instance is cached per world and used for visibility checks, perception and placement reasoning.

**Contract (Docstring):** A ray tracer for the world.

**Returns:** `RayTracer` — A ray tracer for the world.

**Implementation Details:**
- Key calls: `RayTracer`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 35)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/ray_tracing_camera_interface.py:65 (RayTracingCameraInterface.set_data)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:60 (SimulatedLidarSource.get_lidar_reading)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:144 (bodies_in_gripper)`
- Test references: `test/robokudo_test/test_ray_tracing_camera_interface.py:154 (test_interface_publishes_shared_rendered_frame)`, `test/robokudo_test/test_raytracer_optical_observation.py:110 (test_interface_publishes_row_first_pixels)`, `test/robokudo_test/test_raytracer_optical_observation.py:135 (test_interface_publishes_rendered_optical_pose)`, `test/robokudo_test/test_raytracer_optical_observation.py:161 (test_sensor_projection_preserves_optical_root_pose)`, `test/robokudo_test/test_raytracer_optical_observation.py:192 (test_replayed_optical_pose_updates_camera_root)` (+30 more)

#### `World.apply_control_commands`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world.py:L2920-L2941`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world.py#L2920-L2941) (22 LOC)

```python
def apply_control_commands(self, commands: np.ndarray, dt: float, derivative: Derivatives) -> None
```

**Explanation:** Applies a command vector at a given derivative level (e.g. velocity or jerk) for time step `dt`: `WorldState._apply_control_commands` writes the commands and integrates lower derivatives, then every connection implementing `HasUpdateState` (e.g. omnidirectional/diff-drive bases) updates its internal state, followed by `notify_state_change`. Used by giskardpy's control loop to step the simulated robot.

**Contract (Docstring):** Updates the state of a system by applying control commands at a specified
derivative level, followed by backward integration to update lower derivatives.

**Parameters:**
- `commands`: `np.ndarray` — Control commands to be applied at the specified derivative level. The array length must match the number of free variables in the system.
- `dt`: `float` — Time step used for the integration of lower derivatives.
- `derivative`: `Derivatives` — The derivative level to which the control commands are applied.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.notify_state_change`, `connection.update_state`, `self.state._apply_control_commands`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:120 (MotionControl.after_tick)`
- Test references: `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:94 (_record_trajectory)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:137 (_record_a_few_of_many_joints_moving)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:246 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:293 (test_apply_control_commands_diff_drive)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:543 (test_apply_control_commands)` (+1 more)
