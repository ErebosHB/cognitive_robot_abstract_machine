[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.rerun`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py) (288 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (8 active, 1 test-only, 0 unreferenced)

## Overview

Implements `RerunAdapter`, `RerunModelCallback`, and `RerunMode` to stream live or recorded `World` static meshes and compiled forward-kinematics body poses into the Rerun 3D viewer (`SPAWN`, `CONNECT`, `SAVE`, `NONE`).

## Contents

- **Classes:** [`RerunMode`](#class-rerunmode) (0 methods), [`RerunModelCallback`](#class-rerunmodelcallback) (4 methods), [`RerunAdapter`](#class-rerunadapter) (5 methods)

## Classes

### Class `RerunMode`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L22-L44`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L22-L44) | **Bases:** `StrEnum` | **Class references:** 7 prod, 6 test

Where the Rerun recording stream sends its data.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RerunModelCallback`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L48-L148`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L48-L148) | **Bases:** `ModelChangeCallback` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

Logs the world's static geometry and compiles the body forward kinematics
on every model change.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `recording` | `rerun.RecordingStream` | `field(kw_only=True)` | The recording stream geometry is logged to. |
| `root_entity_path` | `str` | `field(default='world', kw_only=True)` | Entity path under which the kinematic tree is logged. |
| `compiled_body_fks` | `CompiledFunction` | `field(init=False, repr=False)` | Stacked forward kinematics of all bodies, evaluated in one call.  The body at index `i` in `world.bodies` occupies rows `i * 4` to `i * 4 + 4`. |

#### `RerunModelCallback.on_model_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L72-L74`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L72-L74) (3 LOC)

```python
def on_model_change(self, **kwargs) -> None
```

**Explanation:** World model-change callback that re-logs static visual meshes to Rerun via `_log_model()` and recompiles the stacked body forward-kinematics expression via `_compile_body_fks()` whenever the world's structure changes.

**Parameters:**
- `**kwargs`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._compile_body_fks`, `self._log_model`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change`

#### `RerunModelCallback._compile_body_fks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L76-L102`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L76-L102) (27 LOC)

```python
def _compile_body_fks(self) -> None
```

**Explanation:** Stacks forward-kinematics expressions from `self._world.root` to every body into a single vertical `Matrix` and compiles it over `world.state.position_float_variables`. When the stacked expression is non-constant, it binds argument 0 directly to `world.state.positions` for zero-copy evaluation on state updates.

**Contract (Docstring):** Compile the stacked forward kinematics of all bodies into one function.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.compiled_body_fks`
- Key calls: `stacked_body_fks.is_constant`, `self.compiled_body_fks.bind_args_to_memory_view`, `stacked_body_fks.compile`, `VariableParameters.from_lists`, `Matrix.vstack`, `HomogeneousTransformationMatrix`, `self._world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:74 (RerunModelCallback.on_model_change)`

#### `RerunModelCallback.compute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L104-L108`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L104-L108) (5 LOC)

```python
def compute(self) -> np.ndarray
```

**Explanation:** Evaluate the stacked forward kinematics of all bodies.

**Returns:** `np.ndarray` — Returns `self.compiled_body_fks.evaluate()`.

**Implementation Details:**
- Key calls: `self.compiled_body_fks.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:238 (RerunAdapter._log_state)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_rerun.py:55 (test_batched_body_fks_match_per_body)`

#### `RerunModelCallback._log_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L110-L148`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L110-L148) (39 LOC)

```python
def _log_model(self) -> None
```

**Explanation:** Logs the `RIGHT_HAND_Z_UP` view coordinates and every body's static visual shapes (falling back to collision shapes when visual is empty) to `self.recording`. For each shape, it logs its local `rerun.Transform3D` and a `rerun.Mesh3D` containing vertices, triangle indices, normals, and vertex colors converted via `to_color()`.

**Contract (Docstring):** Log every body's static visual geometry to Rerun.

**Returns:** `None`

**Implementation Details:**
- Key calls: `enumerate`, `shape.origin.to_np`, `rerun.log`, `rerun.Transform3D`, `shape.mesh.copy`, `hasattr`, `mesh.visual.to_color`, `rerun.Mesh3D`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:73 (RerunModelCallback.on_model_change)`

### Class `RerunAdapter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L152-L288`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L152-L288) | **Bases:** `StateChangeCallback` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 5 test

Logs a world to Rerun and keeps the recording in sync with its state.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root_entity_path` | `str` | `'world'` | Entity path under which the kinematic tree is logged. |
| `application_id` | `str` | `'test'` | Rerun application id for the recording. |
| `mode` | `RerunMode` | `field(default=RerunMode.SPAWN, kw_only=True)` | Where the recording sends its data. |
| `target` | `str \| None` | `field(default=None, kw_only=True)` | GRPC URL for `CONNECT` or file path for `SAVE`. |
| `timeline` | `str` | `field(default='state_version', kw_only=True)` | Name of the Rerun timeline driven by the world state version. |
| `state_history` | `bool` | `field(default=False, kw_only=True)` | Keep a scrubbable state history (bounded by `memory_limit`); if `False`, keep only the current state. |
| `memory_limit` | `str` | `field(default='10%', kw_only=True)` | Spawned-viewer memory budget (e.g. `"2GB"`); oldest data is dropped past it.  Only used by the `SPAWN` mode. |
| `recording` | `rerun.RecordingStream` | `field(init=False)` | The Rerun recording stream all data is logged to. |
| `model_cb` | `RerunModelCallback` | `field(init=False)` | The owned callback that logs and re-logs geometry on model changes. |

#### `RerunAdapter.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L205-L227`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L205-L227) (23 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes a `rerun.RecordingStream` according to `self.mode` (`SPAWN`, `CONNECT` with gRPC target, `SAVE` to file path, or `NONE`), creates and triggers `RerunModelCallback` to log static geometry and compile FK, registers the state callback via `super().__post_init__()`, and logs the initial state.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.model_cb`, `self.recording`
- Key calls: `self.on_state_change`, `super().__post_init__`, `super`, `self.model_cb.notify_model_change`, `RerunModelCallback`, `self.recording.spawn`, `ValueError`, `self.recording.connect_grpc`, `self.recording.save`, `rerun.RecordingStream`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.StateChangeCallback.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `RerunAdapter._log_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L229-L249`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L229-L249) (21 LOC)

```python
def _log_state(self, static: bool=False) -> None
```

**Explanation:** Log the current world-relative transform of every body to Rerun.

**Parameters:**
- `static`: `bool` = `False` — Whether to overwrite in place without timeline history.

**Returns:** `None`

**Implementation Details:**
- Key calls: `enumerate`, `rerun.log`, `rerun.Transform3D`, `self.model_cb.compute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:260 (RerunAdapter.on_state_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:258 (RerunAdapter.on_state_change)`

#### `RerunAdapter.on_state_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L251-L260`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L251-L260) (10 LOC)

```python
def on_state_change(self, **kwargs) -> None
```

**Explanation:** World state-change callback that logs updated body transforms to Rerun. When `self.state_history` is enabled, it advances the Rerun sequence timeline to `self._world.state.version` before calling `_log_state()`; otherwise it overwrites poses with `_log_state(static=True)`.

**Parameters:**
- `**kwargs`

**Returns:** `None`

**Implementation Details:**
- Key calls: `rerun.set_time`, `self._log_state`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:227 (RerunAdapter.__post_init__)`

#### `RerunAdapter.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L262-L268`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L262-L268) (7 LOC)

```python
def stop(self) -> None
```

**Explanation:** Detaches both the state callback (`super().stop()`) and `self.model_cb` from the world, then calls `self.recording.flush()` so all buffered Rerun messages reach the viewer or output file.

**Contract (Docstring):** Detach the callbacks from the world and flush pending data to the sink.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.recording.flush`, `self.model_cb.stop`, `super().stop`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.stop`, `semantic_digital_twin.callbacks.callback.Callback.stop`
- Cross-package callers: `cramph/src/cramph/visualization.py:244 (RerunVisualization._stop_adapter)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_rerun.py:22 (test_records_every_body)`, `test/semantic_digital_twin_test/test_adapters/test_rerun.py:44 (test_adapter_registers_handles_state_and_stops)`, `test/semantic_digital_twin_test/test_adapters/test_rerun.py:63 (test_batched_body_fks_match_per_body)`

#### `RerunAdapter.read_recording_entities`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L271-L288`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py#L271-L288) (18 LOC)

```python
@staticmethod
def read_recording_entities(path: str, dataset_name: str='semdt') -> set[str]
```

**Explanation:** Return the entity paths recorded in an `.rrd` file.

Reads back through Rerun's in-process server / DataFusion
reader. Only the schema (the logged entity paths) is recovered
-- cell values (geometry, transforms) are not read back.
Intended for verifying what was recorded.

**Parameters:**
- `path`: `str` — Path to the `.rrd` file to inspect.
- `dataset_name`: `str` = `'semdt'` — Handle the recording is registered under while reading.

**Returns:** `set[str]` — The set of entity paths present in the recording.

**Implementation Details:**
- Key calls: `name.split`, `rerun.server.Server`, `server.client().get_dataset(dataset_name).reader`, `server.client().get_dataset`, `server.client`, `reader.schema`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_rerun.py:24 (test_records_every_body)`
