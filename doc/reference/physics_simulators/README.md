[Master Index](../README.md)

# `physics_simulators` — Architecture & Active-Usage Guide

## 1. Overview & Role in CRAM

`physics_simulators` is the lightweight, engine-level physics simulation layer of the CRAM monorepo (`physics_simulators/src/physics_simulators/`). It has only one runtime dependency (`mujoco==4.0.1` in `physics_simulators/pyproject.toml`) and intentionally contains zero references to `semantic_digital_twin`, `cramph`, `giskardpy`, or `coraplex`.

Its role is to provide:

- An **engine-agnostic simulation lifecycle and callback abstraction** (`BaseSimulator`, `SimulatorRenderer`, `SimulatorConstraints`, `SimulatorCallback`, `SimulatorCallbackResult`).
- A **concrete MuJoCo backend** (`MujocoSimulator`, `MujocoRenderer`) wrapping MuJoCo's mutable `MjSpec` scene specification, compiled `MjModel`, runtime `MjData`, passive interactive viewer, and offscreen OpenGL renderer.

Higher-level CRAM packages treat `physics_simulators` as an isolated physics driver: `semantic_digital_twin.adapters.multi_sim` builds MJCF files from a `World`, instantiates `MujocoSimulator`, synchronizes poses/actuators/spawns bidirectionally, and exposes both threaded (`MultiSim`) and deterministic lockstep (`MujocoSim`) simulation modes to `cramph` executors, `coraplex` demonstrations, and `MujocoVideoRecorder`.

---

## 2. Architecture & Subsystems

```mermaid
flowchart LR
    subgraph CRAM["Upstream CRAM Consumers"]
        MS["MultiSim / MujocoSim (multi_sim.py)"]
        SYNC["MujocoSynchronizer & Spawners"]
        REC["MujocoVideoRecorder (mujoco_video_recording.py)"]
        PACER["SteppedSimulationPacer (cramph/executor.py)"]
    end

    subgraph PS["physics_simulators Package"]
        BS["BaseSimulator (Lifecycle, Threads, Constraints, Callbacks)"]
        SR["SimulatorRenderer (Context Manager & atexit Hook)"]
        MJ["MujocoSimulator (MjSpec / MjModel / MjData + _model_lock)"]
        CB["@BaseSimulator.simulator_callback API Surface (38 methods)"]
    end

    subgraph MUJOCO["MuJoCo Runtime"]
        SPEC["mujoco.MjSpec (Mutable Model & Recompile)"]
        ENG["mujoco.mj_step / mj_kinematics / mj_ray / mj_contactForce"]
        VIEW["mujoco.viewer.launch_passive (Interactive Viewer)"]
        OFF["mujoco.Renderer (EGL / OSMesa Offscreen RGB/Depth/Seg)"]
    end

    MS -->|"start / stop / pause / reset / step / render"| BS
    REC -->|"start / step / stop (headless)"| BS
    SYNC -->|"binds read_data_from_simulator = _sim_to_world"| BS
    SYNC -->|"add_entity / get_joint / set_actuator_control"| CB
    PACER -->|"get_actuators_lengths"| CB
    BS --> SR
    BS <-->|"lifecycle hooks (start/step/reset/stop)"| MJ
    MJ --> CB
    MJ --> SPEC
    MJ --> ENG
    MJ --> VIEW
    MJ --> OFF
```

### 2.1 `BaseSimulator` Lifecycle, Threading & Constraints (`base_simulator.py`)

`BaseSimulator` is a dataclass managing state transitions over `SimulatorState` (`STOPPED`, `PAUSED`, `RUNNING`) and termination tracking via `SimulatorStopReason` (`STOP`, `MAX_REAL_TIME`, `MAX_SIMULATION_TIME`, `MAX_NUMBER_OF_STEPS`, `VIEWER_IS_CLOSED`, `OTHER`):

- **Four-phase step pipeline (`step()`)**: Every simulation step executes `pre_step_callback()` -> `write_data_to_simulator()` -> `step_callback()` -> `read_data_from_simulator()`.
- **Dual execution modes (`start()`)**:
  - **Threaded mode** (`simulate_in_thread=True`, default): Spawns `simulation_thread` running `BaseSimulator.run(constraints)`, which loops until `should_stop(constraints)` returns a stop reason or `stop()` is called. While `RUNNING`, it calls `reset()` at `t == 0.0` then `step()`; while `PAUSED`, it shifts `_start_real_time` via `pause_callback()` and sleeps `step_size` seconds. Unless a dedicated `render_thread` is spawned (`render_in_thread=True` and `not headless`), `run()` throttles `self.render()` to ~60 Hz on the simulation thread.
  - **Synchronous stepped mode** (`simulate_in_thread=False, render_in_thread=False`): Leaves `simulation_thread` and `render_thread` as `None` and transitions `_state` to `RUNNING`. External controllers drive discrete timesteps deterministically by calling `step()` and `render()` themselves.
- **Renderer & `atexit` safety**: `BaseSimulator.__post_init__` registers `self.stop` with `atexit`, and `SimulatorRenderer.__init__` registers `self.close` with `atexit` as well as supporting context-manager entry/exit (`with self.renderer:`). `start()` polls `self.renderer.is_running()` every `0.1 s` up to `time_out_in_seconds` before beginning stepping.
- **Callback registry**: Methods decorated with `@BaseSimulator.simulator_callback` are registered onto `BaseSimulator.class_level_callbacks` (wrapped in `SimulatorCallback`), while per-instance callbacks go into `instance_level_callbacks`. Notably, `simulator_callback` returns the original unwrapped function, so direct method calls (`sim.set_actuator_control(...)`) avoid wrapper overhead, while dispatching through `sim.callbacks[name](...)` runs `SimulatorCallback.__call__` (which verifies the return type is `SimulatorCallbackResult` and optionally calls `renderer.sync()`).

### 2.2 `MujocoSimulator` Internals & Concurrency (`mujoco_simulator.py`)

`MujocoSimulator` subclasses `BaseSimulator` and loads an MJCF XML file (`file_path: InitVar[str]`) via `mujoco.MjSpec.from_file`:

- **Configurable solver options (`self.config`)**: `__post_init__` applies `inertiafromgeom` (default `mjINERTIAFROMGEOM_AUTO`), `integrator` (default `mjINT_RK4`), `noslip_iterations` (`0`), `noslip_tolerance` (`1e-6`), `cone` (`mjCONE_PYRAMIDAL`), `impratio` (`1.0`), `timestep = self.step_size`, and enable/disable bitflags for `multiccd`, `energy`, `contact`, `gravity`, and MuJoCo version-aware `nativeccd` (`mj_version() >= 330` vs older). It compiles `_mj_spec` into `_mj_model`, constructs `_mj_data`, and resets to keyframe `0`.
- **Thread-safe stepping vs live recompilation (`_model_lock`)**: Because `pause()` only flips `_state` without waiting for an in-flight `mj_step`, `MujocoSimulator` guards all physics stepping (`step_callback`), model recompilations (`add_entity`, `_fix_prefix_and_recompile`, `enable_contact`, `save`, `load`), and offscreen renders (`capture_rgb`, `capture_depth`, `capture_segmentation`) with a reentrant `RLock` (`_model_lock`). When `render_thread` is active, `step_callback` additionally acquires `self.renderer.lock()`.
- **Viewer vs headless stepping & offscreen cameras**:
  - When `headless=False`, `start_callback()` assigns the passive viewer handle returned by `mujoco.viewer.launch_passive(self._mj_model, self._mj_data)` directly to `self._renderer`. After any `MjSpec.recompile`, non-headless instances reload the viewer with `self._renderer._sim().load(self._mj_model, self._mj_data, "")` and call `mj_step1` when `simulation_thread is None`.
  - When `headless=True`, `start_callback()` installs a lightweight `SimulatorRenderer()` stub.
  - Offscreen rendering (`capture_rgb`, `capture_depth`, `capture_segmentation`) instantiates a scoped `mujoco.Renderer(self._mj_model, height, width)` under `_model_lock`. `MujocoSimulator.offscreen_rendering_available()` checks `MUJOCO_GL` against `HeadlessGraphicsBackend` (`egl`, `osmesa`) or falls back to `DISPLAY` in `os.environ`.

### 2.3 Body, Joint, Actuator & Dynamic Topology APIs

All 38 `@BaseSimulator.simulator_callback` methods return a `SimulatorCallbackResult(type=ResultType.*, info=..., result=...)`:

- **Bodies & geoms**: `get_all_body_names`, `get_body`, `get_body_position`/`get_bodies_positions` (`xpos`), `get_body_quaternion`/`get_bodies_quaternions` (`xquat` in WXYZ), `set_body_position`/`set_body_quaternion` (and batch variants, requiring a single `mjJNT_FREE` joint and calling `mj_step1` when single-threaded), `get_body_joints`, `get_children_ids`, `get_body_root_name`, `get_geom_friction`, and `set_geom_friction`.
- **Joints & actuators**: `get_all_joint_names`, `get_joint`, `get_joint_value`/`get_joints_values`, `set_joint_value`/`set_joints_values` (filtered by default to `mjJNT_HINGE` and `mjJNT_SLIDE`), `get_all_actuator_names`, `get_actuator`, `get_actuators_lengths` (reads `actuator.length[0]`), and `set_actuator_control` (writes `actuator.ctrl[0]`).
- **Dynamic model mutation**:
  - `add_entity(entity_name, entity_type, entity_properties, parent_name, parent_type)` appends a `body`, `joint`, `geom`, `actuator`, `frame`, or `site` to `_mj_spec`, pauses/unpauses around `do_spawn()` if `RUNNING`, and recompiles under `_model_lock` (with MuJoCo >= 3.3.0 vs < 3.3.0 spec lookup compatibility).
  - `attach` and `detach` reparent bodies in `_mj_spec` by cloning the body and its geoms under the target parent (or `worldbody`, optionally with `add_freejoint=True`), removing the old spec (version-aware for `< 3.3.5` vs `>= 3.3.5`), and invoking `_fix_prefix_and_recompile` to strip temporary name prefixes and drop non-`home` keyframes.

### 2.4 Contact, Raycast & State Save/Restore APIs

- **Contacts**:
  - `get_contact_bodies(body_name, including_children=True)` scans `_mj_data.contact`, expanding child subtrees via `get_children_ids` while excluding internal self-contacts.
  - `get_contact_points(body_names, including_children=True, contact_style=OutputType.PYBULLET)` filters active contacts (`exclude in (0, 1)`), queries 6D contact wrenches via `mujoco.mj_contactForce`, offsets contact positions by `±normal * dist / 2`, and emits PyBullet-compatible dicts (`bodyUniqueNameA/B`, `linkNameA/B`, `positionOnA/B`, `contactNormalOnB`, `contactDistance`, `normalForce`, lateral friction components/directions).
  - `enable_contact(body_1_name, body_2_name)` explicitly adds MuJoCo `<pair>` definitions between all collidable geoms of both bodies and recompiles.
- **Raycasts**:
  - `ray_test` wraps `mujoco.mj_ray` across all six geom groups (`geomgroup=ones(6)`), normalizing the direction via `mju_normalize3` and returning a PyBullet-format hit dict (`objectUniqueName`, `linkName`, `hit_fraction`, `hit_position`, `hit_normal=None`) when `dist <= vec_len`.
  - `ray_test_batch` wraps `mujoco.mj_multiRay` (raising `NotImplementedError` on MuJoCo >= 3.5.0) with optional `parent_link_name` frame rotation.
- **State save/restore (two tiers)**:
  - **Keyframe / XML persistence on `MujocoSimulator`**: `save(file_path, key_name)` records `(qpos, qvel, act, ctrl, time)` via `mj_setKeyframe` (creating and recompiling a named key if needed) and optionally dumps `_mj_spec.to_xml()` to `file_path`; `load(file_path, key_id)` restores state via `mj_resetDataKeyframe` (recompiling `_mj_spec` first if `file_path` is provided).
  - **Full integration snapshots in `semantic_digital_twin` (`MujocoSim`)**: `MujocoSim.take_snapshot()` and `restore_snapshot()` hold both `world._world_lock` and `simulator._model_lock` to serialize/restore MuJoCo's full `mjSTATE_INTEGRATION` vector directly via `mujoco.mj_getState` / `mujoco.mj_setState` + `mujoco.mj_forward`, paired with `World` state derivatives and `MujocoServoCommands`.

### 2.5 How `semantic_digital_twin`'s `multi_sim` Adapter Drives `physics_simulators`

`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py` wraps `BaseSimulator` and `MujocoSimulator` in a three-component adapter stack:

1. **Scene export (`MujocoBuilder`)**: `MultiSim.__init__` builds an MJCF XML file (in a per-instance `tempfile.TemporaryDirectory` when no `file_path` is supplied) and instantiates `MujocoSimulator(file_path=..., _headless=headless, _step_size=step_size, config=kwargs)`.
2. **Bidirectional synchronization (`MujocoSynchronizer` & `MujocoEntitySpawner`)**:
   - **Sim -> World**: `MujocoSynchronizer.__post_init__` dynamically binds `self.simulator.read_data_from_simulator = self._sim_to_world` (and removes this instance override on `stop()`), so every `BaseSimulator.step()` pushes MuJoCo `qpos` back into `World.state`.
   - **World -> Sim**: Model changes trigger `MujocoBodySpawner`, `MujocoRegionSpawner`, `MujocoConnectionSpawner`, `MujocoFreejointSpawner`, and `MujocoActuatorSpawner`, which call `simulator.add_entity(...)` (and `simulator.get_joint(...)` for actuators) to mutate `_mj_spec` live. State changes invoke `_command_actuators()`, which calls `simulator.set_actuator_control(actuator_name=..., value=...)` for changed servo setpoints instead of teleporting `qpos`.
3. **Execution orchestration (`MultiSim` / `MujocoSim`)**:
   - `MultiSim.start_simulation` / `pause_simulation` / `unpause_simulation` / `reset_simulation` / `stop_simulation` delegate directly to `BaseSimulator` in threaded mode.
   - `MujocoSim.start_stepped_simulation` disables synchronizer rate throttling (`UNTHROTTLED_SYNC_RATE_HZ`), calls `simulator.start(simulate_in_thread=False, render_in_thread=False)`, and initializes actuator controls from current world state. Controllers then advance physics in lockstep via `MujocoSim.step_simulation(duration)` (`for _ in range(round(duration / step_size)): simulator.step(); simulator.render()`).
   - `cramph.executor.SteppedSimulationPacer` drives `MujocoSim.step_simulation` each tick and polls `simulator.get_actuators_lengths(servo_names)` in `wait_for_standstill()` until servo motion drops below `standstill_velocity`.

---

## 3. What Is Currently Used (Active Execution Analysis)

Across its 2 substantive modules (`base_simulator.py`, `mujoco_simulator.py`; 4 modules total including `__init__.py` and `_version.py`), `physics_simulators` defines **99 callables**:

| Usage Status | Count | Notes |
| --- | ---: | --- |
| `ACTIVE_CROSS_PACKAGE` | 15 | Core lifecycle, stepping, actuator control, and runtime entity spawning APIs |
| `ACTIVE_INTRA_PACKAGE` | 47 | Internal lifecycle callbacks, body/joint helpers, logging, properties |
| `ACTIVE_FRAMEWORK_HOOK` | 28 | `@BaseSimulator.simulator_callback` methods & context-manager dunders |
| `ACTIVE_POLYMORPHIC_OVERRIDE` | 7 | `MujocoRenderer` / `MujocoSimulator` overrides of `BaseSimulator` / `SimulatorRenderer` |
| `TEST_ONLY` | 2 | `BaseSimulator.callbacks` (52 test refs), `MujocoSimulator.offscreen_rendering_available` (4 test refs) |
| `UNREFERENCED` | 0 | Zero dead callables across the package |

### Active Cross-Package APIs

| Callable | Cross-Pkg Refs | Production Call Sites |
| --- | ---: | --- |
| `BaseSimulator.state` | 6 | `MultiSim` (`start_simulation`, `pause_simulation`, `unpause_simulation`, `is_running`), `MujocoSim` (`start_stepped_simulation`, `step_simulation`) |
| `BaseSimulator.start` | 3 | `MultiSim.start_simulation`, `MujocoSim.start_stepped_simulation`, `MujocoVideoRecorder.start` |
| `BaseSimulator.step` | 2 | `MujocoSim.step_simulation`, `MujocoVideoRecorder.advance_simulation` |
| `BaseSimulator.step_size` | 2 | `MujocoSim.step_simulation`, `MujocoVideoRecorder.advance_simulation` |
| `BaseSimulator.read_data_from_simulator` | 2 | `MujocoSynchronizer.__post_init__` (binds `_sim_to_world`), `MujocoSynchronizer.stop` (unbinds) |
| `BaseSimulator.stop` | 2 | `MultiSim.stop_simulation`, `MujocoVideoRecorder.stop` |
| `MujocoSimulator.get_actuators_lengths` | 2 | `cramph/src/cramph/executor.py` (`SteppedSimulationPacer.wait_for_standstill`) |
| `MujocoSimulator.add_entity` | 2 | `MujocoEntitySpawner._add_to_simulator`, `MujocoKinematicStructureEntitySpawner._spawn_shape` |
| `BaseSimulator.pause` / `unpause` / `reset` | 1 each | `MultiSim.pause_simulation`, `MultiSim.unpause_simulation`, `MultiSim.reset_simulation` |
| `BaseSimulator.render` | 1 | `MujocoSim.step_simulation` |
| `MujocoSimulator.get_joint` | 1 | `MujocoActuatorSpawner._spawn_actuator` |
| `MujocoSimulator.set_actuator_control` | 1 | `MujocoSynchronizer._command_actuators` |
| `MujocoSimulator.file_path` | 0 exact (4 inferred, 12 test) | Inspected in simulation setup and tests |

### Live Production Workflows

1. **Deterministic Stepped Execution (`coraplex` / `cramph` + `MujocoSim`)**: `MujocoSim.start_stepped_simulation()` launches `MujocoSimulator` without background threads, `SteppedSimulationPacer` advances physics per statechart tick via `step_simulation()` -> `BaseSimulator.step()` -> `MujocoSynchronizer._sim_to_world`, and `wait_for_standstill()` monitors `get_actuators_lengths()`.
2. **Real-Time Threaded Simulation (`MultiSim.start_simulation`)**: Spawns `BaseSimulator.simulation_thread` with optional `SimulatorConstraints` and 60 Hz viewer syncing while `MujocoSynchronizer` handles live spawns (`add_entity`) and actuator commands (`set_actuator_control`).
3. **Headless Video Recording (`MujocoVideoRecorder`)**: Forces `MUJOCO_GL=egl` if unset, wraps a headless `MujocoSim` with unthrottled synchronization and `simulate_in_thread=False`, and steps physics synchronously in `advance_simulation()` while rendering frames offscreen.

### Test-Only & Notable Implementation Nuances

- **`TEST_ONLY` (2 callables)**: `BaseSimulator.callbacks` is exercised heavily in `test/physics_simulators_test/` (52 references) to invoke decorated callbacks by string key through `SimulatorCallback.__call__`, whereas production code calls methods directly on `MujocoSimulator`. `MujocoSimulator.offscreen_rendering_available` (4 test references) gates offscreen rendering tests in headless CI.
- **Uninstantiated wrapper note**: `MujocoRenderer` subclasses `SimulatorRenderer`, but `MujocoSimulator.start_callback` currently assigns MuJoCo's passive viewer handle (`mujoco.viewer.launch_passive(...)`) directly to `_renderer` rather than wrapping it in `MujocoRenderer`.
- **Direct callback surface**: Contact, raycast, reparenting (`attach`/`detach`), keyframe `save`/`load`, and `capture_rgb`/`capture_depth`/`capture_segmentation` callbacks are registered via `@BaseSimulator.simulator_callback` (`ACTIVE_FRAMEWORK_HOOK`) and thoroughly tested in `test/physics_simulators_test/test_mujoco_simulator.py`, while `multi_sim` uses `mj_getState`/`mj_setState` directly for full simulation snapshots.

---

## 4. Key Classes & Abstractions

| Class / Enum | Module | Role |
| --- | --- | --- |
| `BaseSimulator` | `physics_simulators.base_simulator` | Engine-agnostic simulation lifecycle, threading, constraint checking, and callback registry |
| `SimulatorState` / `SimulatorStopReason` | `physics_simulators.base_simulator` | Lifecycle state machine (`STOPPED`/`PAUSED`/`RUNNING`) and termination cause enums |
| `SimulatorConstraints` | `physics_simulators.base_simulator` | Optional stop limits (`max_real_time`, `max_simulation_time`, `max_number_of_steps`) |
| `SimulatorRenderer` | `physics_simulators.base_simulator` | Base context-managed renderer with `is_running`, `sync`, `close`, and `atexit` cleanup |
| `SimulatorCallback` / `SimulatorCallbackResult` | `physics_simulators.base_simulator` | Uniform callback wrapper and structured result payload (`ResultType`, `OutputType`, `info`, `result`) |
| `MujocoSimulator` | `physics_simulators.mujoco_simulator` | MuJoCo physics backend over `MjSpec`/`MjModel`/`MjData` with `_model_lock` and 38 simulator callbacks |
| `MujocoRenderer` | `physics_simulators.mujoco_simulator` | `SimulatorRenderer` adapter wrapping a `mujoco.viewer` handle |
| `HeadlessGraphicsBackend` / `MujocoEnvironmentVariable` | `physics_simulators.mujoco_simulator` | Structured enums (`egl`/`osmesa`, `MUJOCO_GL`/`DISPLAY`) for headless OpenGL availability detection |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **4 Python files** and **99 functions/methods** (97 active, 2 test-only, 0 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `physics_simulators` *(exports/metadata only)* | [`__init__.py`](../../../physics_simulators/src/physics_simulators/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `physics_simulators._version` *(exports/metadata only)* | [`_version.py`](../../../physics_simulators/src/physics_simulators/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`physics_simulators.base_simulator`](modules/physics_simulators/base_simulator.md) | [`base_simulator.py`](../../../physics_simulators/src/physics_simulators/base_simulator.py) | 9 | 46 | 45 | 1 | 0 | Defines the engine-agnostic simulation framework at the foundation of `physics_simulators`, including `BaseSimulator`, `Simulat... |
| [`physics_simulators.mujoco_simulator`](modules/physics_simulators/mujoco_simulator.md) | [`mujoco_simulator.py`](../../../physics_simulators/src/physics_simulators/mujoco_simulator.py) | 4 | 53 | 52 | 1 | 0 | Implements `MujocoSimulator` and `MujocoRenderer`, wrapping MuJoCo's `MjSpec`, `MjModel`, `MjData`, and passive viewer behind t... |
<!-- END_MODULE_INDEX -->
