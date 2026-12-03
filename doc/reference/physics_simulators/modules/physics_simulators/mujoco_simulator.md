[Master Index](../../../README.md) / [Package Guide (`physics_simulators`)](../../README.md)

# Module `physics_simulators.mujoco_simulator`

- **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py) (1854 lines)
- **Package / Subpackage:** `physics_simulators`
- **Definitions:** 4 classes, 0 top-level functions, 53 total functions/methods (52 active, 1 test-only, 0 unreferenced)

## Overview

Implements `MujocoSimulator` and `MujocoRenderer`, wrapping MuJoCo's `MjSpec`, `MjModel`, `MjData`, and passive viewer behind the `BaseSimulator` lifecycle and callback protocol. Beyond stepping physics with a reentrant `_model_lock` to serialize background stepping against runtime model mutations, it exposes a rich suite of `@BaseSimulator.simulator_callback` methods for body/joint/actuator inspection and mutation, dynamic reparenting (`attach`/`detach`) and live entity spawning (`add_entity`) via `MjSpec.recompile`, contact queries (`get_contact_bodies`, `get_contact_points`, `enable_contact`), single/batch raycasts (`ray_test`, `ray_test_batch`), keyframe/XML state save-load, and offscreen RGB/depth/segmentation rendering. It is the primary physics backend driven by `semantic_digital_twin.adapters.multi_sim.MujocoSim` and `MujocoSynchronizer`, `MujocoVideoRecorder`, and `cramph.executor.SteppedSimulationPacer`.

> **Module docstring:** A simulator that runs a MuJoCo model and serves its bodies, joints, actuators and cameras.

## Contents

- **Classes:** [`HeadlessGraphicsBackend`](#class-headlessgraphicsbackend) (0 methods), [`MujocoEnvironmentVariable`](#class-mujocoenvironmentvariable) (0 methods), [`MujocoRenderer`](#class-mujocorenderer) (4 methods), [`MujocoSimulator`](#class-mujocosimulator) (47 methods)

## Classes

### Class `HeadlessGraphicsBackend`

**Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L26-L37`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L26-L37) | **Bases:** `StrEnum` | **Class references:** 1 prod, 2 test

The OpenGL backends MuJoCo renders with when no display is available, selected
through the `MUJOCO_GL` environment variable.

Named for the graphics libraries MuJoCo itself names them after
(https://mujoco.readthedocs.io/en/stable/programming/visualization.html#rendering):
Khronos's EGL interface and off-screen Mesa.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoEnvironmentVariable`

**Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L40-L54`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L40-L54) | **Bases:** `StrEnum` | **Class references:** 2 prod, 6 test

Environment variables that steer which OpenGL backend MuJoCo renders with.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoRenderer`

**Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L58-L75`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L58-L75) | **Bases:** `SimulatorRenderer` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

MuJoCo Renderer class.

#### `MujocoRenderer.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L63-L65`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L63-L65) (3 LOC)

```python
def __init__(self, mj_viewer: mujoco.viewer)
```

**Explanation:** Wraps an existing `mujoco.viewer` handle in a `MujocoRenderer` adapter by storing `_mj_viewer` and calling `super().__init__()` to mark the renderer active and register its `atexit` cleanup hook. Note that `MujocoSimulator.start_callback` currently assigns the raw `mujoco.viewer.launch_passive(...)` handle directly to `_renderer` rather than instantiating `MujocoRenderer`.

**Parameters:**
- `mj_viewer`: `mujoco.viewer`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._mj_viewer`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (physics_simulators.base_simulator.SimulatorRenderer.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `physics_simulators.base_simulator.SimulatorRenderer.__init__`

#### `MujocoRenderer.is_running`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L67-L68`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L67-L68) (2 LOC)

```python
def is_running(self) -> bool
```

**Explanation (Inherited from `physics_simulators.base_simulator.SimulatorRenderer.is_running`):** Check if the renderer is running.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `bool` — Returns `self.mj_viewer.is_running()`.

**Implementation Details:**
- Key calls: `self.mj_viewer.is_running`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (physics_simulators.base_simulator.SimulatorRenderer.is_running) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `physics_simulators.base_simulator.SimulatorRenderer.is_running`

#### `MujocoRenderer.close`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L70-L71`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L70-L71) (2 LOC)

```python
def close(self)
```

**Explanation (Inherited from `physics_simulators.base_simulator.SimulatorRenderer.close`):** Close the renderer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.mj_viewer.close`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (physics_simulators.base_simulator.SimulatorRenderer.close) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `physics_simulators.base_simulator.SimulatorRenderer.close`

#### `MujocoRenderer.mj_viewer`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L74-L75`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L74-L75) (2 LOC)

```python
@property
def mj_viewer(self) -> mujoco.viewer
```

**Explanation:** Read-only property exposing the wrapped `_mj_viewer` (`mujoco.viewer`) handle. Used internally by `MujocoRenderer.is_running` and `MujocoRenderer.close` to forward lifecycle checks and shutdown calls to the underlying MuJoCo viewer.

**Returns:** `mujoco.viewer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:68 (MujocoRenderer.is_running)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:71 (MujocoRenderer.close)`

### Class `MujocoSimulator`

**Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L79-L1854`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L79-L1854) | **Bases:** `BaseSimulator` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 13 prod, 17 test

Mujoco Simulator class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_name` | `str` | `field(init=False, repr=False)` | Name of the scene. |
| `_file_path` | `str` | `field(init=False, repr=False)` | Path to the XML file of the scene. |
| `file_path` | `InitVar[str]` | `''` | Path to the XML file of the scene (for initialization) |
| `_model_lock` | `RLock` | `field(init=False, repr=False, compare=False, default_factory=RLock)` | Guards every access to `_mj_model`/`_mj_data` that either steps the physics or rebuilds the model.  The physics runs in a background thread (`step_callback`) while model-mutating callbacks such as `add_entity` run on the caller thread; both reassign/step the same MuJoCo model and data objects, so they must not overlap. `pause()` alone only flips a state flag and does not wait for an in-flight `mj_step` to finish, so this lock provides the actual mutual exclusion. |

#### `MujocoSimulator.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L113-L157`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L113-L157) (45 LOC)

```python
def __post_init__(self, file_path: str='')
```

**Explanation:** Initializes the MuJoCo simulation from the MJCF XML file at `file_path`: invokes `super().__post_init__()`, parses the XML root element's `model` attribute into `_name`, and loads a mutable `mujoco.MjSpec` via `MjSpec.from_file`. Applies solver and physics options from `self.config` (`inertiafromgeom`, `integrator` defaulting to `RK4`, `noslip_iterations`, `noslip_tolerance`, `cone`, `impratio`, `timestep = self.step_size`, and enable/disable bitflags for `multiccd`, `energy`, `contact`, `gravity`, and version-dependent `nativeccd` for MuJoCo >= 3.3.0 vs older). Finally compiles `_mj_spec` into `_mj_model`, allocates `_mj_data`, and resets state to keyframe 0 via `mj_resetDataKeyframe`.

**Parameters:**
- `file_path`: `str` = `''`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._file_path`, `self._mj_data`, `self._mj_model`, `self._mj_spec`, `self._name`
- Key calls: `mujoco.mj_resetDataKeyframe`, `mujoco.MjData`, `self._mj_spec.compile`, `mujoco.mj_version`, `self.config.get`, `float`, `int`, `mujoco.MjSpec.from_file`, `root.attrib.get`, `ET.parse(file_path).getroot` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (physics_simulators.base_simulator.BaseSimulator.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `physics_simulators.base_simulator.BaseSimulator.__post_init__`

#### `MujocoSimulator.start_callback`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L159-L163`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L159-L163) (5 LOC)

```python
def start_callback(self)
```

**Explanation (Inherited from `physics_simulators.base_simulator.BaseSimulator.start_callback`):** This function is called when the simulator starts.

It initializes the current simulation time and the renderer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Mutates state: `self._renderer`
- Key calls: `mujoco.viewer.launch_passive`, `SimulatorRenderer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (physics_simulators.base_simulator.BaseSimulator.start_callback) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `physics_simulators.base_simulator.BaseSimulator.start_callback`

#### `MujocoSimulator.step_callback`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L165-L178`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L165-L178) (14 LOC)

```python
def step_callback(self)
```

**Explanation (Inherited from `physics_simulators.base_simulator.BaseSimulator.step_callback`):** This function is called after the step function.

It increments the current simulation time and the current number of steps.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.renderer.lock`, `_do_step`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (physics_simulators.base_simulator.BaseSimulator.step_callback) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `physics_simulators.base_simulator.BaseSimulator.step_callback`

##### `MujocoSimulator.step_callback.<locals>._do_step`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L166-L171`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L166-L171) (6 LOC)

```python
def _do_step()
```

**Explanation:** Inner helper executed inside `step_callback` while holding `_model_lock` (and `renderer.lock()` when `render_thread` is active). When `self.state == SimulatorState.RUNNING`, it increments `_current_number_of_steps` and integrates dynamics forward one step via `mujoco.mj_step`; when `self.state == SimulatorState.PAUSED`, it updates forward kinematics without advancing dynamics via `mujoco.mj_kinematics`.

**Implementation Details:**
- Mutates state: `self._current_number_of_steps`
- Key calls: `mujoco.mj_step`, `mujoco.mj_kinematics`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `step_callback` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.reset_callback`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L180-L181`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L180-L181) (2 LOC)

```python
def reset_callback(self)
```

**Explanation (Inherited from `physics_simulators.base_simulator.BaseSimulator.reset_callback`):** This function is called when the simulator is reset.

It sets the current simulation time to 0.0.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `mujoco.mj_resetDataKeyframe`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (physics_simulators.base_simulator.BaseSimulator.reset_callback) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `physics_simulators.base_simulator.BaseSimulator.reset_callback`

#### `MujocoSimulator._fix_prefix_and_recompile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L183-L232`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L183-L232) (50 LOC)

```python
def _fix_prefix_and_recompile(self, body_spec: mujoco.MjsBody, dummy_prefix: str, body_name: str)
```

**Explanation:** Workaround helper called by `attach` and `detach` after recreating a body with a temporary `dummy_prefix` to avoid MuJoCo name-collision bugs during reparenting. Under `_model_lock`, it restores `body_spec.name = body_name`, strips `dummy_prefix` from all child bodies, joints, geoms, and sites (recompiling and retrying if MuJoCo raises a `ValueError` on unresolved specs), recompiles `(_mj_model, _mj_data)`, deletes all non-`home` keyframes (using version-aware `key.delete()` for MuJoCo < 3.3.5 or `_mj_spec.delete(key)` for >= 3.3.5) and recompiles again. If running non-headless, it reloads the recompiled model/data into the passive viewer (`_renderer._sim().load`) and calls `mj_step1` when no background simulation thread is active.

**Contract (Docstring):** This is a workaround to a bug that happens in MuJoCo older versions when detaching a body that has children:
the children bodies are not properly detached and keep the same name,
which causes a conflict when attaching them to another body with the same name.
The workaround is to add a dummy prefix to the body and its children before recompiling,
then remove the dummy prefix after recompiling.

**Parameters:**
- `body_spec`: `mujoco.MjsBody`
- `dummy_prefix`: `str`
- `body_name`: `str`

**Implementation Details:**
- Key calls: `body_child.name.replace`, `self.log_warning`, `self._mj_spec.recompile`, `mujoco.mj_version`, `key.delete`, `self._mj_spec.delete`, `self._renderer._sim().load`, `self._renderer._sim`, `mujoco.mj_step1`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:1007 (MujocoSimulator.attach)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:1092 (MujocoSimulator.detach)`

#### `MujocoSimulator.file_path`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L235-L236`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L235-L236) (2 LOC)

```python
@property
def file_path(self) -> str
```

**Explanation:** Read-only property returning `_file_path`, the filesystem path to the MJCF XML model file loaded during `MujocoSimulator.__post_init__`. Primarily accessed in tests and tooling to inspect which scene XML backs the simulator.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 12)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:624 (ShapeConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4924 (MultiSim.__init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4926 (MultiSim.__init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4928 (MultiSim.__init__)`
- Test references: `test/physics_simulators_test/test_mujoco_simulator.py:557 (TestMujocoSimulatorComplex.make_simulator)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:142 (test_every_simulation_saves_its_world_to_a_file_of_its_own)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:143 (test_every_simulation_saves_its_world_to_a_file_of_its_own)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:144 (test_every_simulation_saves_its_world_to_a_file_of_its_own)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:145 (test_every_simulation_saves_its_world_to_a_file_of_its_own)` (+7 more)

#### `MujocoSimulator.current_simulation_time`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L239-L240`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L239-L240) (2 LOC)

```python
@property
def current_simulation_time(self) -> float
```

**Explanation:** Overrides `BaseSimulator.current_simulation_time` to return `self._mj_data.time` directly from MuJoCo's physics state rather than an independently incremented Python counter. This ensures simulation time remains exact across resets, keyframe loads, and snapshot restores.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Overrides: `physics_simulators.base_simulator.BaseSimulator.current_simulation_time`
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:1516 (MujocoSimulator.save)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:159 (TestBaseSimulator.test_step_simulator)`, `test/physics_simulators_test/test_base_simulator.py:157 (TestBaseSimulator.test_step_simulator)`, `test/physics_simulators_test/test_base_simulator.py:156 (TestBaseSimulator.test_step_simulator)`, `test/physics_simulators_test/test_base_simulator.py:177 (TestBaseSimulator.test_reset_simulator)`, `test/physics_simulators_test/test_base_simulator.py:205 (TestBaseSimulator.test_run_with_multiple_constraints_simulator)`

#### `MujocoSimulator.renderer`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L243-L244`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L243-L244) (2 LOC)

```python
@property
def renderer(self)
```

**Explanation:** Overrides `BaseSimulator.renderer` to return `self._renderer` without narrowing the type to `SimulatorRenderer`, because non-headless `MujocoSimulator` instances assign the passive `mujoco.viewer.Handle` returned by `mujoco.viewer.launch_passive` directly to `_renderer`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `physics_simulators.base_simulator.BaseSimulator.renderer`
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:175 (MujocoSimulator.step_callback)`

#### `MujocoSimulator.get_all_body_names`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L247-L260`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L247-L260) (14 LOC)

```python
@BaseSimulator.simulator_callback
def get_all_body_names(self) -> SimulatorCallbackResult
```

**Explanation:** Get all body names.

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a list of all body names as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self._mj_model.body`, `range`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:276 (test_world_multi_sim_with_change)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:251 (test_world_multi_sim_with_change)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1042 (test_spawn_body_with_connections)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1197 (test_world_sim_state_sync)`

#### `MujocoSimulator.get_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L263-L283`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L263-L283) (21 LOC)

```python
@BaseSimulator.simulator_callback
def get_body(self, body_name: str) -> SimulatorCallbackResult
```

**Explanation:** Get a body by its name.

**Parameters:**
- `body_name`: `str` — The name of the body

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a mujoco.MjsBody as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self._mj_data.body`, `mujoco.mj_name2id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:294 (MujocoSimulator.get_body_position)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:316 (MujocoSimulator.get_body_quaternion)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:385 (MujocoSimulator.get_body_joints)`

#### `MujocoSimulator.get_body_position`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L286-L305`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L286-L305) (20 LOC)

```python
@BaseSimulator.simulator_callback
def get_body_position(self, body_name: str) -> SimulatorCallbackResult
```

**Explanation:** Get a body position by its name.

**Parameters:**
- `body_name`: `str` — The name of the body

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a numpy array of shape (3,) representing the position as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self.get_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 18)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:340 (MujocoSimulator.get_bodies_positions)`
- Test references: `test/cramph_test/test_executor/test_pacer.py:126 (test_stepped_simulation_pacer_advances_the_physics_one_cycle_per_sleep)`, `test/cramph_test/test_executor/test_pacer.py:331 (test_waiting_covers_the_servos_moving_a_robots_base)`, `test/cramph_test/test_executor/test_pacer.py:327 (test_waiting_covers_the_servos_moving_a_robots_base)`, `test/giskardpy_test/test_executor/test_mujoco_live_control.py:92 (test_the_simulated_arm_reaches_the_pose_giskard_commands_live)`, `test/giskardpy_test/test_executor/test_pr2_mujoco_live_drive.py:89 (test_the_simulated_base_reaches_the_pose_giskard_commands_live)` (+13 more)

#### `MujocoSimulator.get_body_quaternion`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L308-L327`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L308-L327) (20 LOC)

```python
@BaseSimulator.simulator_callback
def get_body_quaternion(self, body_name: str) -> SimulatorCallbackResult
```

**Explanation:** Get a body quaternion by its name.

**Parameters:**
- `body_name`: `str` — The name of the body

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a numpy array of shape (4,) representing the quaternion in WXYZ format as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self.get_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:364 (MujocoSimulator.get_bodies_quaternions)`
- Test references: `test/giskardpy_test/test_executor/test_pr2_mujoco_live_drive.py:92 (test_the_simulated_base_reaches_the_pose_giskard_commands_live)`, `test/semantic_digital_twin_test/test_robots/test_hsr_mujoco.py:61 (_simulated_base_pose)`, `test/semantic_digital_twin_test/test_robots/test_pr2_mujoco.py:84 (_simulated_base_pose)`

#### `MujocoSimulator.get_bodies_positions`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L330-L351`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L330-L351) (22 LOC)

```python
@BaseSimulator.simulator_callback
def get_bodies_positions(self, body_names: list[str]) -> SimulatorCallbackResult
```

**Explanation:** Get bodies positions by body names.

**Parameters:**
- `body_names`: `list[str]` — The names of the bodies

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a list of all bodies positions as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self.get_body_position`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.get_bodies_quaternions`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L354-L375`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L354-L375) (22 LOC)

```python
@BaseSimulator.simulator_callback
def get_bodies_quaternions(self, body_names: list[str]) -> SimulatorCallbackResult
```

**Explanation:** Get all bodies quaternions by body names.

**Parameters:**
- `body_names`: `list[str]` — The names of the bodies

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a list of all bodies quaternions as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self.get_body_quaternion`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.get_body_joints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L378-L399`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L378-L399) (22 LOC)

```python
@BaseSimulator.simulator_callback
def get_body_joints(self, body_name)
```

**Explanation:** Get all joints of a body by its name.

**Parameters:**
- `body_name` — The name of the body

**Returns:** A SimulatorCallbackResult with a list of all joints as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self._mj_model.joint`, `self._mj_model.body`, `self.get_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:462 (MujocoSimulator.set_body_position)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:527 (MujocoSimulator.set_body_quaternion)`

#### `MujocoSimulator.get_geom_friction`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L402-L422`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L402-L422) (21 LOC)

```python
@BaseSimulator.simulator_callback
def get_geom_friction(self, geom_name: str) -> SimulatorCallbackResult
```

**Explanation:** Get a geom's contact friction (sliding, torsional, rolling) by its name.

**Parameters:**
- `geom_name`: `str` — The name of the geom

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a numpy array of shape (3,) representing the (sliding, torsional, rolling) friction coefficients as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.mj_name2id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.set_geom_friction`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L425-L448`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L425-L448) (24 LOC)

```python
@BaseSimulator.simulator_callback
def set_geom_friction(self, geom_name: str, friction: numpy.ndarray) -> SimulatorCallbackResult
```

**Explanation:** Set a geom's contact friction (sliding, torsional, rolling) by its name.

**Parameters:**
- `geom_name`: `str` — The name of the geom
- `friction`: `numpy.ndarray` — The (sliding, torsional, rolling) friction coefficients

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.mj_name2id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.set_body_position`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L451-L492`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L451-L492) (42 LOC)

```python
@BaseSimulator.simulator_callback
def set_body_position(self, body_name: str, position: numpy.ndarray) -> SimulatorCallbackResult
```

**Explanation:** Moves a free-floating body to a target 3D Cartesian `position` by looking up its joints via `get_body_joints(body_name)` and verifying it has exactly one `mjJNT_FREE` joint. If the first three `qpos` entries at `joint.qposadr[0]` are already within `numpy.isclose` of `position`, it returns `SUCCESS_WITHOUT_EXECUTION`; otherwise it overwrites `qpos[adr : adr + 3]`, calls `mj_step1` when `simulation_thread is None` to refresh derived kinematics, and returns `SUCCESS_AFTER_EXECUTION_ON_DATA`. Fails with `FAILURE_WITHOUT_EXECUTION` if the body is missing, has != 1 joint, or does not have a free joint.

**Contract (Docstring):** Set the position of a body by its name.

**Parameters:**
- `body_name`: `str` — The name of the body
- `position`: `numpy.ndarray` — The position of the body

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.mj_step1`, `numpy.isclose(self._mj_data.qpos[qpos_adr:qpos_adr + 3], position).all`, `numpy.isclose`, `len`, `self.get_body_joints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:506 (MujocoSimulator.set_bodies_positions)`

#### `MujocoSimulator.set_bodies_positions`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L495-L515`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L495-L515) (21 LOC)

```python
@BaseSimulator.simulator_callback
def set_bodies_positions(self, bodies_positions: dict[str, numpy.ndarray]) -> SimulatorCallbackResult
```

**Explanation:** Set the positions of all bodies by its name and positions.

**Parameters:**
- `bodies_positions`: `dict[str, numpy.ndarray]` — A dictionary of names and positions

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `bodies_positions.items`, `self.set_body_position`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.set_body_quaternion`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L518-L559`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L518-L559) (42 LOC)

```python
@BaseSimulator.simulator_callback
def set_body_quaternion(self, body_name: str, quaternion: numpy.ndarray) -> SimulatorCallbackResult
```

**Explanation:** Sets the world orientation of a free-floating body using a 4-element WXYZ `quaternion` by validating via `get_body_joints(body_name)` that the body owns a single `mjJNT_FREE` joint. If `qpos[adr + 3 : adr + 7]` already matches `quaternion` within `numpy.isclose`, it returns `SUCCESS_WITHOUT_EXECUTION`; otherwise it writes the new quaternion into `_mj_data.qpos`, triggers `mj_step1` when running without a background simulation thread, and returns `SUCCESS_AFTER_EXECUTION_ON_DATA`.

**Contract (Docstring):** Set the quaternion of a body by its name and quaternion.

**Parameters:**
- `body_name`: `str` — The name of the body
- `quaternion`: `numpy.ndarray` — The quaternion

**Returns:** `SimulatorCallbackResult`

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.mj_step1`, `numpy.isclose(self._mj_data.qpos[qpos_adr + 3:qpos_adr + 7], quaternion).all`, `numpy.isclose`, `len`, `self.get_body_joints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:573 (MujocoSimulator.set_bodies_quaternions)`

#### `MujocoSimulator.set_bodies_quaternions`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L562-L582`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L562-L582) (21 LOC)

```python
@BaseSimulator.simulator_callback
def set_bodies_quaternions(self, bodies_quaternions: dict[str, numpy.ndarray]) -> SimulatorCallbackResult
```

**Explanation:** Set the quaternions of all bodies by its name and quaternions.

**Parameters:**
- `bodies_quaternions`: `dict[str, numpy.ndarray]` — A dictionary of names and quaternions

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `bodies_quaternions.items`, `self.set_body_quaternion`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.get_all_joint_names`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L585-L609`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L585-L609) (25 LOC)

```python
@BaseSimulator.simulator_callback
def get_all_joint_names(self, joint_types: list[mujoco.mjtJoint] | None=None) -> SimulatorCallbackResult
```

**Explanation:** Returns a `SimulatorCallbackResult` containing the names of all joints in `_mj_model` whose `jnt_type` matches any member of `joint_types`. When `joint_types` is `None`, it defaults to 1-DoF articulated joints (`mjJNT_HINGE` and `mjJNT_SLIDE`), excluding free and ball joints unless explicitly requested.

**Contract (Docstring):** Get the names of all joints, filtered by types.

**Parameters:**
- `joint_types`: `list[mujoco.mjtJoint] | None` = `None` — The types of joints to filter by, if None, all joints are returned

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a list of all joint names as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self._mj_model.joint`, `range`, `any`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.get_joint`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L612-L648`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L612-L648) (37 LOC)

```python
@BaseSimulator.simulator_callback
def get_joint(self, joint_name: str, joint_types: mujoco.mjtJoint | None=None) -> SimulatorCallbackResult
```

**Explanation:** Resolves a MuJoCo joint by `joint_name` via `mj_name2id` and checks that its `jnt_type` is included in `joint_types` (defaulting to `[mjJNT_HINGE, mjJNT_SLIDE]`). Returns `FAILURE_WITHOUT_EXECUTION` if the joint does not exist or has a disallowed type, and otherwise returns `SUCCESS_WITHOUT_EXECUTION` wrapping `self._mj_data.joint(joint_id)`. Used internally by `get_joint_value`/`set_joint_value` and cross-package by `semantic_digital_twin.adapters.multi_sim.MujocoActuatorSpawner._spawn_actuator` to verify the target joint exists before attaching a runtime actuator.

**Contract (Docstring):** Get a joint by its name and type.

**Parameters:**
- `joint_name`: `str` — The name of the joint
- `joint_types`: `mujoco.mjtJoint | None` = `None` — The types of joints to get, if None, all joints are returned

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a mujoco.MjsJoint as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self._mj_data.joint`, `any`, `mujoco.mj_name2id`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4082 (MujocoActuatorSpawner._spawn_actuator)`
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:658 (MujocoSimulator.get_joint_value)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:705 (MujocoSimulator.set_joint_value)`

#### `MujocoSimulator.get_joint_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L651-L669`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L651-L669) (19 LOC)

```python
@BaseSimulator.simulator_callback
def get_joint_value(self, joint_name: str) -> SimulatorCallbackResult
```

**Explanation:** Get the joint value by its name.

**Parameters:**
- `joint_name`: `str` — The name of the joint

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with the joint value as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self.get_joint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 13)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:682 (MujocoSimulator.get_joints_values)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:422 (test_each_equally_named_servo_is_commanded_with_its_own_set_point)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_servos.py:265 (test_starting_the_simulation_holds_a_servoed_joint_where_the_world_has_it)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_servos.py:358 (test_a_blocked_servoed_joint_shows_where_the_physics_stopped_it)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_snapshots.py:42 (test_a_restored_snapshot_puts_the_joint_back_where_it_was)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_snapshots.py:35 (test_a_restored_snapshot_puts_the_joint_back_where_it_was)` (+8 more)

#### `MujocoSimulator.get_joints_values`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L672-L693`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L672-L693) (22 LOC)

```python
@BaseSimulator.simulator_callback
def get_joints_values(self, joint_names: list[str]) -> SimulatorCallbackResult
```

**Explanation:** Get values of joints by their names.

**Parameters:**
- `joint_names`: `list[str]` — The names of the joints

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self.get_joint_value`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.set_joint_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L696-L723`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L696-L723) (28 LOC)

```python
@BaseSimulator.simulator_callback
def set_joint_value(self, joint_name: str, value: float) -> SimulatorCallbackResult
```

**Explanation:** Sets the scalar generalized position (`qpos[0]`) of a 1-DoF hinge or slide joint identified by `joint_name`. It first fetches the joint via `get_joint(joint_name)`, short-circuits with `SUCCESS_WITHOUT_EXECUTION` if `qpos[0]` is already within `numpy.isclose` of `value`, and otherwise writes `joint.qpos[0] = value`, invokes `mj_step1` when `simulation_thread is None`, and returns `SUCCESS_AFTER_EXECUTION_ON_DATA`.

**Contract (Docstring):** Set the value of a joint by its name.

**Parameters:**
- `joint_name`: `str` — The name of the joint
- `value`: `float` — The new value to set

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.mj_step1`, `numpy.isclose`, `self.get_joint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:737 (MujocoSimulator.set_joints_values)`

#### `MujocoSimulator.set_joints_values`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L726-L746`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L726-L746) (21 LOC)

```python
@BaseSimulator.simulator_callback
def set_joints_values(self, joints_values: dict[str, float]) -> SimulatorCallbackResult
```

**Explanation:** Set the values of joints by their names.

**Parameters:**
- `joints_values`: `dict[str, float]` — The names of the joints

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `joints_values.items`, `self.set_joint_value`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.get_all_actuator_names`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L749-L763`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L749-L763) (15 LOC)

```python
@BaseSimulator.simulator_callback
def get_all_actuator_names(self) -> SimulatorCallbackResult
```

**Explanation:** Get all actuator names.

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a list of actuator names as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self._mj_model.actuator`, `range`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:302 (test_world_multi_sim_with_change)`

#### `MujocoSimulator.get_actuator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L766-L786`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L766-L786) (21 LOC)

```python
@BaseSimulator.simulator_callback
def get_actuator(self, actuator_name: str) -> SimulatorCallbackResult
```

**Explanation:** Get an actuator by its name.

**Parameters:**
- `actuator_name`: `str` — The name of the actuator

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with a mujoco.MjsActuator as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self._mj_data.actuator`, `mujoco.mj_name2id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:802 (MujocoSimulator.get_actuators_lengths)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:831 (MujocoSimulator.set_actuator_control)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_servos.py:389 (test_a_blocked_servoed_joint_keeps_being_pushed_towards_its_set_point)`

#### `MujocoSimulator.get_actuators_lengths`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L789-L813`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L789-L813) (25 LOC)

```python
@BaseSimulator.simulator_callback
def get_actuators_lengths(self, actuator_names: list[str]) -> SimulatorCallbackResult
```

**Explanation:** Reads the current scalar `length[0]` from `_mj_data.actuator(...)` for each name in `actuator_names` (for joint-transmitted actuators, this equals the driven joint position scaled by actuator gear) and returns a `dict[str, float]` inside a `SimulatorCallbackResult`. Aborts early and propagates the failure result if any actuator name is not found via `get_actuator`. Used cross-package by `cramph.executor.SteppedSimulationPacer.wait_for_standstill` to detect when all servo-driven robot joints have finished settling.

**Contract (Docstring):** Get the lengths of actuators by their names: for an actuator driving a joint,
the joint's position scaled by the actuator's gear.

**Parameters:**
- `actuator_names`: `list[str]` — The names of the actuators

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult with the length per actuator name as the result

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self.get_actuator`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `cramph/src/cramph/executor.py:194 (SteppedSimulationPacer.wait_for_standstill)`, `cramph/src/cramph/executor.py:199 (SteppedSimulationPacer.wait_for_standstill)`

#### `MujocoSimulator.set_actuator_control`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L816-L847`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L816-L847) (32 LOC)

```python
@BaseSimulator.simulator_callback
def set_actuator_control(self, actuator_name: str, value: float) -> SimulatorCallbackResult
```

**Explanation:** Updates the scalar control setpoint `actuator.ctrl[0]` for the actuator named `actuator_name`, leaving MuJoCo's actuator dynamics to drive the underlying joint rather than teleporting `qpos`. Looks up the actuator via `get_actuator`, short-circuits with `SUCCESS_WITHOUT_EXECUTION` if `ctrl[0]` is already within `numpy.isclose` of `value`, and otherwise writes `ctrl[0] = value` and returns `SUCCESS_AFTER_EXECUTION_ON_DATA`. Called cross-package by `semantic_digital_twin.adapters.multi_sim.MujocoSynchronizer._command_actuators` whenever servo commands change.

**Contract (Docstring):** Set the control input of an actuator by its name.

Unlike `set_joint_value`, which moves a joint to a value outright, this
hands the value to the actuator as a set point and leaves the actuator's own
dynamics to reach it.

**Parameters:**
- `actuator_name`: `str` — The name of the actuator
- `value`: `float` — The new control input

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `numpy.isclose`, `self.get_actuator`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4597 (MujocoSynchronizer._command_actuators)`

#### `MujocoSimulator.attach`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L850-L1015`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L850-L1015) (166 LOC)

```python
@BaseSimulator.simulator_callback
def attach(self, body_1_name: str, body_2_name: str | None=None, relative_position: numpy.ndarray | None=None, relative_quaternion: numpy.ndarray | None=None) -> SimulatorCallbackResult
```

**Explanation:** Dynamically reparents `body_1_name` as a rigid child of `body_2_name` (or the `world` body id 0 if `body_2_name is None`) in the live MuJoCo model. If `relative_position` or `relative_quaternion` is omitted, it either preserves the existing local pose when already parented under `body_2` or computes the current relative transform from `_mj_data` using MuJoCo quaternion utilities (`mju_negQuat`, `mju_sub3`, `mju_rotVecQuat`, `mju_mulQuat`), returning `SUCCESS_WITHOUT_EXECUTION` if already attached at the exact pose. Otherwise it creates a new body under `body_2_spec` with a temporary prefix, copies all geom attributes from `body_1_spec`, deletes/detaches the old `body_1_spec` (version-aware for MuJoCo < 3.3.5 vs >= 3.3.5), calls `_fix_prefix_and_recompile`, runs `mj_step1` if single-threaded, and returns `SUCCESS_AFTER_EXECUTION_ON_MODEL`.

**Contract (Docstring):** Attach body 1 to body 2 with the given relative position and quaternion.

If body 2 is None, body 1 will be attached to the world. If relative position or
quaternion is None, they will be computed from the current state of the
simulation.

**Parameters:**
- `body_1_name`: `str` — The name of the body 1
- `body_2_name`: `str | None` = `None` — The name of the body 2
- `relative_position`: `numpy.ndarray | None` = `None` — The relative position of the body 1
- `relative_quaternion`: `numpy.ndarray | None` = `None` — The relative quaternion of the body 1

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.mj_step1`, `self._fix_prefix_and_recompile`, `mujoco.mj_version`, `self._mj_spec.detach_body`, `self._mj_spec.delete`, `body_1_spec_new.add_geom`, `body_2_spec.add_body`, `self.log_warning`, `next` (+15 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.detach`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1018-L1099`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1018-L1099) (82 LOC)

```python
@BaseSimulator.simulator_callback
def detach(self, body_name: str, add_freejoint: bool=True) -> SimulatorCallbackResult
```

**Explanation:** Detaches `body_name` from its current parent body and re-attaches it directly to `_mj_spec.worldbody` at its current world-space pose (`xpos`, `xquat`), returning `SUCCESS_WITHOUT_EXECUTION` if its parent is already world (`parentid == 0`). Reconstructs the body and all its geoms under `worldbody` with a temporary name prefix, optionally adds a 6-DoF free joint when `add_freejoint=True` so the body can move under physics, removes the old body spec, invokes `_fix_prefix_and_recompile`, and refreshes kinematics via `mj_step1` when not running a simulation thread.

**Contract (Docstring):** Detach a body from its parent body and attach it to the world with the same
absolute position and quaternion. If add_freejoint is True, a free joint will be
added between the body and the world, allowing the body to move freely after
detaching. If add_freejoint is False, the body will be fixed to the world after
detaching. Note that due to a bug in MuJoCo, if the detached body has children,
the children will not be properly detached and will keep the same name, which
may cause conflicts when attaching them to another body with the same name. The
workaround is to add a dummy prefix to the body and its children before
recompiling, then remove the dummy prefix after recompiling.

**Parameters:**
- `body_name`: `str` — The name of the body to detach
- `add_freejoint`: `bool` = `True` — Whether to add a free joint between the body and the world after detaching

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.mj_step1`, `self._fix_prefix_and_recompile`, `mujoco.mj_version`, `self._mj_spec.detach_body`, `self._mj_spec.delete`, `body_spec_new.add_freejoint`, `body_spec_new.add_geom`, `self._mj_spec.worldbody.add_body`, `self._mj_spec.body` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.get_children_ids`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1102-L1120`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1102-L1120) (19 LOC)

```python
@BaseSimulator.simulator_callback
def get_children_ids(self, body_id: int) -> SimulatorCallbackResult
```

**Explanation:** Get all children body ids of a body by its id.

**Parameters:**
- `body_id`: `int` — id of the body to get the children ids :return Set[int]: all children ids

**Returns:** `SimulatorCallbackResult` — Returns `SimulatorCallbackResult(type=SimulatorCallbackResult.ResultType.SUCCESS_WITHOUT_EXECUTION, result=children_ids, info=f'Found {len(children_ids)} children of body id {body_id}')`.

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `len`, `range`, `self._mj_model.body`, `children_ids.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:1144 (MujocoSimulator.get_contact_bodies)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:1253 (MujocoSimulator.get_contact_points)`

#### `MujocoSimulator.get_contact_bodies`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1123-L1170`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1123-L1170) (48 LOC)

```python
@BaseSimulator.simulator_callback
def get_contact_bodies(self, body_name: str, including_children: bool=True) -> SimulatorCallbackResult
```

**Explanation:** Returns the set of names of all bodies currently in contact with `body_name` by scanning `self._mj_data.contact`. When `including_children=True`, it expands the query set with all descendant body IDs from `get_children_ids(body_id)` so contacts on child links are aggregated while internal self-contacts within the subtree are excluded. Maps each contacting geom's `geom_bodyid` back to body names and returns `FAILURE_WITHOUT_EXECUTION` if `body_name` does not exist.

**Contract (Docstring):** Get the names of all bodies that are in contact with a body by its name.

**Parameters:**
- `body_name`: `str` — name of the body to get the contact bodies
- `including_children`: `bool` = `True` — include all children bodies :return A SimulatorCallbackResult with a set of contact body names as the result

**Returns:** `SimulatorCallbackResult`

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `len`, `self._mj_model.body`, `contact_body_ids.add`, `set`, `body_ids.update`, `self.get_children_ids`, `mujoco.mj_name2id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.get_body_root_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1173-L1196`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1173-L1196) (24 LOC)

```python
@BaseSimulator.simulator_callback
def get_body_root_name(self, body_name: str) -> SimulatorCallbackResult
```

**Explanation:** Get the name of a body root by its name.

**Parameters:**
- `body_name`: `str` — name of the body to get the body root name :return A SimulatorCallbackResult with a string of the body root name as the result

**Returns:** `SimulatorCallbackResult`

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self._mj_model.body`, `mujoco.mj_name2id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:1261 (MujocoSimulator.get_contact_points)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:1235 (MujocoSimulator.get_contact_points)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:1368 (MujocoSimulator.ray_test)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:1468 (MujocoSimulator.ray_test_batch)`

#### `MujocoSimulator.get_contact_points`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1199-L1314`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1199-L1314) (116 LOC)

```python
@BaseSimulator.simulator_callback
def get_contact_points(self, body_names: list[str], including_children: bool=True, contact_style: SimulatorCallbackResult.OutputType | str=SimulatorCallbackResult.OutputType.PYBULLET) -> SimulatorCallbackResult
```

**Explanation:** Extracts detailed contact records among the specified `body_names` (plus all their descendants when `including_children=True`, or every body if `"world"` is expanded) in a PyBullet-compatible dictionary schema (`SimulatorCallbackResult.OutputType.PYBULLET` only). For every active contact (`exclude in (0, 1)`) where both contacting bodies belong to the resolved body set, it computes world contact positions on bodies A and B offset by `±normal * dist / 2`, queries the 6D contact wrench via `mujoco.mj_contactForce`, and packs `bodyUniqueNameA/B` (root names via `get_body_root_name`), `linkNameA/B`, `positionOnA/B`, `contactNormalOnB`, `contactDistance`, `normalForce`, and lateral friction forces and directions.

**Contract (Docstring):** Get the contact points between bodies by their names.

**Parameters:**
- `body_names`: `list[str]` — list of names of bodies
- `including_children`: `bool` = `True` — whether to include children or not
- `contact_style`: `SimulatorCallbackResult.OutputType | str` = `SimulatorCallbackResult.OutputType.PYBULLET` — contact style. Only `SimulatorCallbackResult.OutputType.PYBULLET` is currently supported, which returns contact points in a PyBullet\-compatible format.

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult indicating the success or failure of the operation. On success, the result contains a list of contact points in the specified format.

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `len`, `range`, `self._mj_model.geom`, `self._mj_model.body`, `contact_bodies.add`, `numpy.zeros`, `mujoco.mj_contactForce`, `contact_points.append`, `set` (+8 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.ray_test`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1317-L1388`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1317-L1388) (72 LOC)

```python
@BaseSimulator.simulator_callback
def ray_test(self, ray_from_position: list[float], ray_to_position: list[float], ray_style: SimulatorCallbackResult.OutputType | str=SimulatorCallbackResult.OutputType.PYBULLET) -> SimulatorCallbackResult
```

**Explanation:** Casts a single ray segment from 3D point `ray_from_position` to `ray_to_position` against all static and dynamic geoms across all six geom groups using `mujoco.mj_ray`, returning a PyBullet-compatible hit dictionary (or `None` on miss) inside `SimulatorCallbackResult`. Validates `ray_style == OutputType.PYBULLET` and 3-element endpoints, normalizes the direction vector with `mju_normalize3`, and considers a hit valid only when `geom_id >= 0` and `dist <= vec_len`. On hit, resolves the struck link and its root body via `get_body_root_name` and returns `objectUniqueName`, `linkName`, `hit_fraction` (`dist / vec_len`), `hit_position`, and `hit_normal` (currently `None`).

**Contract (Docstring):** Cast a ray in the scene and return intersections in a PyBullet\-style format.

**Parameters:**
- `ray_from_position`: `list[float]` — Start position of the ray as a list \[x, y, z\].
- `ray_to_position`: `list[float]` — End position of the ray as a list \[x, y, z\].
- `ray_style`: `SimulatorCallbackResult.OutputType | str` = `SimulatorCallbackResult.OutputType.PYBULLET` — Output style. Only `SimulatorCallbackResult.OutputType.PYBULLET` is currently supported.

**Returns:** `SimulatorCallbackResult` — A `SimulatorCallbackResult` indicating success or failure. On success, the result contains a list of hit records in PyBullet\-compatible format.

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `geom_id.item`, `self._mj_model.geom`, `self._mj_model.body`, `self.get_body_root_name`, `mujoco.mj_ray`, `numpy.zeros`, `mujoco.mju_normalize3`, `numpy.ones`, `numpy.array` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.ray_test_batch`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1391-L1489`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1391-L1489) (99 LOC)

```python
@BaseSimulator.simulator_callback
def ray_test_batch(self, ray_from_position: list[float], ray_to_positions: list[list[float]], parent_link_name: str | None=None, ray_style: SimulatorCallbackResult.OutputType | str=SimulatorCallbackResult.OutputType.PYBULLET) -> SimulatorCallbackResult
```

**Explanation:** Casts `N` rays from a single `ray_from_position` to each point in `ray_to_positions` in one MuJoCo call using `mujoco.mj_multiRay` (raising `NotImplementedError` on MuJoCo >= 3.5.0). When `parent_link_name` is supplied, it rotates `pnt` and every direction vector by that body's rotation matrix (`mju_mulMatVec3`) before casting; note that line 1436 accesses `self._mj_model.body(body_id).xmat` (whereas world transforms live on `_mj_data`). Converts each ray's `(geom_id[i], dist[i])` into either `None` (miss) or a PyBullet-style hit dict containing `objectUniqueName`, `linkName`, `hit_fraction`, `hit_position`, and `hit_normal` (`None`).

**Contract (Docstring):** Cast a batch of rays from a single origin to multiple end positions.

**Parameters:**
- `ray_from_position`: `list[float]` — A list \[x, y, z\] representing the ray origin in world coordinates.
- `ray_to_positions`: `list[list[float]]` — A list of \[x, y, z\] lists representing ray end points in world coordinates.
- `parent_link_name`: `str | None` = `None` — Optional name of a link the rays are conceptually attached to (for compatibility).
- `ray_style`: `SimulatorCallbackResult.OutputType | str` = `SimulatorCallbackResult.OutputType.PYBULLET` — Output style, must be `SimulatorCallbackResult.OutputType.PYBULLET`.

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult whose `result` is a list of hit results in PyBullet\-style dicts.

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `range`, `results.append`, `self._mj_model.geom`, `self._mj_model.body`, `self.get_body_root_name`, `mujoco.mj_version`, `mujoco.mj_multiRay`, `vec.flatten`, `NotImplementedError` (+8 more)
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.save`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1492-L1545`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1492-L1545) (54 LOC)

```python
@BaseSimulator.simulator_callback
def save(self, file_path: str | None=None, key_name: str | None=None) -> SimulatorCallbackResult
```

**Explanation:** Snapshots the current simulation state (`qpos`, `qvel`, `act`, `ctrl`, `time`) into a MuJoCo keyframe and optionally exports the full `MjSpec` XML to `file_path`. If `key_name` is `None`, it overwrites keyframe 0; if `key_name` does not yet exist in `_mj_model`, it appends a new keyframe to `_mj_spec`, recompiles `(_mj_model, _mj_data)` under `_model_lock` (reloading the viewer if non-headless), and then calls `mujoco.mj_setKeyframe` to record the live state before writing `_mj_spec.to_xml()` when `file_path` is provided. Returns the integer `key_id` in `SimulatorCallbackResult.result`.

**Contract (Docstring):** Save the current simulation state to a file or to a keyframe.

**Parameters:**
- `file_path`: `str | None` = `None` — The path to the file to save the simulation state to. If None, the simulation state will be saved to a keyframe with the given key_name.
- `key_name`: `str | None` = `None` — The name of the keyframe to save the simulation state to. If None, the simulation state will be saved to the default keyframe with id 0.

**Returns:** `SimulatorCallbackResult`

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `os.path.exists`, `os.remove`, `self._mj_spec.to_xml`, `open`, `f.write`, `mujoco.mj_setKeyframe`, `mujoco.mj_name2id`, `self._mj_spec.add_key`, `self._mj_spec.recompile` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:364 (_write_textured_tetrahedron)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:500 (test_builder_assigns_material_to_a_textured_primitive_shape)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1892 (_textured_tetrahedron_as_glb)`

#### `MujocoSimulator.load`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1548-L1596`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1548-L1596) (49 LOC)

```python
@BaseSimulator.simulator_callback
def load(self, file_path: str | None=None, key_id: int=0) -> SimulatorCallbackResult
```

**Explanation:** Restores the simulation state to keyframe `key_id`, optionally recompiling from `_mj_spec` first when `file_path` is given (returning `FAILURE_WITHOUT_EXECUTION` if `file_path` does not exist on disk or if `key_id >= _mj_model.nkey`). When `file_path` is provided, it recompiles `(_mj_model, _mj_data)` under `_model_lock` and reloads the passive viewer if non-headless (note it recompiles the existing `_mj_spec` rather than parsing `file_path`). Finally invokes `mujoco.mj_resetDataKeyframe` to copy the keyframe back into `_mj_data` and returns `SUCCESS_AFTER_EXECUTION_ON_DATA` with `key_id`.

**Contract (Docstring):** Load a simulation state from a file or from a keyframe.

**Parameters:**
- `file_path`: `str | None` = `None` — The path to the file to load the simulation state from. If None, the simulation state will be loaded from the keyframe with the given key_id.
- `key_id`: `int` = `0` — The ID of the keyframe to load the simulation state from.

**Returns:** `SimulatorCallbackResult` — SimulatorCallbackResult with the key_id of the loaded simulation state if successful as a result.

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.mj_resetDataKeyframe`, `os.path.exists`, `self._mj_spec.recompile`, `self._renderer._sim().load`, `self._renderer._sim`, `mujoco.mj_step1`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.offscreen_rendering_available`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1599-L1608`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1599-L1608) (10 LOC)

```python
@classmethod
def offscreen_rendering_available(cls) -> bool
```

**Explanation:** Whether this process can create the OpenGL context that `capture_rgb` and
`capture_depth` need: a headless backend is selected, or a display is
available to the windowed one.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `os.environ.get`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/physics_simulators_test/test_mujoco_simulator.py:680 (TestOffscreenRenderingAvailability.test_unavailable_without_backend_or_display)`, `test/physics_simulators_test/test_mujoco_simulator.py:686 (TestOffscreenRenderingAvailability.test_available_with_headless_backend)`, `test/physics_simulators_test/test_mujoco_simulator.py:691 (TestOffscreenRenderingAvailability.test_unavailable_with_windowed_backend_and_no_display)`, `test/physics_simulators_test/test_mujoco_simulator.py:696 (TestOffscreenRenderingAvailability.test_available_with_display)`

#### `MujocoSimulator.capture_rgb`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1611-L1634`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1611-L1634) (24 LOC)

```python
@BaseSimulator.simulator_callback
def capture_rgb(self, camera_name: str=None, height=240, width=320) -> SimulatorCallbackResult
```

**Explanation:** This method returns a NumPy uint8 array of RGB values.

**Parameters:**
- `camera_name`: `str` = `None` — The name of the camera to capture the RGB data from. If None, the default camera is used.
- `height` = `240` — The height of the image to capture.
- `width` = `320` — The width of the image to capture.

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult object with the captured RGB data.

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.Renderer`, `renderer.update_scene`, `renderer.render`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.capture_depth`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1637-L1661`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1637-L1661) (25 LOC)

```python
@BaseSimulator.simulator_callback
def capture_depth(self, camera_name: str=None, height=240, width=320) -> SimulatorCallbackResult
```

**Explanation:** Renders an offscreen depth buffer of size `(height, width)` (default `240x320`) from `camera_name` (or the default free camera if `None`) and returns the float depth map in meters inside `SimulatorCallbackResult`. Acquires `_model_lock`, creates a temporary `mujoco.Renderer`, enables depth rendering via `renderer.enable_depth_rendering()`, updates the scene from `_mj_data`, and calls `renderer.render()`. Requires an active OpenGL backend (`MUJOCO_GL=egl`/`osmesa` or an X `DISPLAY`, checkable via `offscreen_rendering_available`).

**Contract (Docstring):** This method returns a NumPy float array of depth values (in meters).

**Parameters:**
- `camera_name`: `str` = `None` — The name of the camera to capture the depth from. If None, the default camera is used.
- `height` = `240` — The height of the image to capture.
- `width` = `320` — The width of the image to capture.

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult object with the captured depth data.

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.Renderer`, `renderer.enable_depth_rendering`, `renderer.update_scene`, `renderer.render`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.capture_segmentation`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1664-L1691`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1664-L1691) (28 LOC)

```python
@BaseSimulator.simulator_callback
def capture_segmentation(self, camera_name: str=None, height=240, width=320) -> SimulatorCallbackResult
```

**Explanation:** Renders an offscreen 2-channel `int32` semantic/object segmentation image of size `(height, width)` from `camera_name` (or default camera) under `_model_lock`. Uses a temporary `mujoco.Renderer` with `enable_segmentation_rendering()` so each pixel stores `(mjModel_id, mjtObj_type)` for visible objects and `(-1, -1)` for background pixels.

**Contract (Docstring):** This method returns a 2-channel NumPy int32 array of label values where the
pixels of each object are labeled with the pair (mjModel ID, mjtObj enum object
type). Background pixels are labeled (-1, -1).

**Parameters:**
- `camera_name`: `str` = `None` — The name of the camera to capture the segmentation data from. If None, the default camera is used.
- `height` = `240` — The height of the rendered image.
- `width` = `320` — The width of the rendered image.

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult object with the segmentation data as the result.

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `mujoco.Renderer`, `renderer.enable_segmentation_rendering`, `renderer.update_scene`, `renderer.render`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoSimulator.enable_contact`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1694-L1753`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1694-L1753) (60 LOC)

```python
@BaseSimulator.simulator_callback
def enable_contact(self, body_1_name: str, body_2_name: str) -> SimulatorCallbackResult
```

**Explanation:** Explicitly adds MuJoCo `<pair>` contact specifications between every collidable geom of `body_1_name` and every collidable geom of `body_2_name`, skipping geoms where both `contype` and `conaffinity` are 0. After appending all `<geom_1>-<geom_2>` pairs to `_mj_spec`, it recompiles `(_mj_model, _mj_data)` under `_model_lock`, reloads the passive viewer when not headless (stepping kinematics via `mj_step1` if single-threaded), and returns `SUCCESS_AFTER_EXECUTION_ON_MODEL`.

**Contract (Docstring):** This method enables contact between two bodies.

**Parameters:**
- `body_1_name`: `str` — The name of the first body.
- `body_2_name`: `str` — The name of the second body.

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult object indicating the result of the operation.

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self._mj_spec.recompile`, `self._renderer._sim().load`, `self._renderer._sim`, `mujoco.mj_step1`, `range`, `self._mj_model.geom`, `self._mj_spec.add_pair`, `self._mj_model.body`, `mujoco.mj_name2id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/physics_simulators_test/test_mujoco_simulator.py:137 (TestMujocoSimulator.test_functions)`

#### `MujocoSimulator.add_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1756-L1854`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1756-L1854) (99 LOC)

```python
@BaseSimulator.simulator_callback
def add_entity(self, entity_name: str, entity_type: str, entity_properties: dict[str, Any], parent_name: str | None=None, parent_type: str='body') -> SimulatorCallbackResult
```

**Explanation:** Dynamically adds a new `body`, `joint`, `geom`, `actuator`, `frame`, or `site` named `entity_name` with `entity_properties` into `_mj_spec` and recompiles the live MuJoCo model. Resolves `parent_spec` (defaulting to `world` body, or `_mj_spec` itself for actuators) using version-aware `MjSpec` lookups (MuJoCo >= 3.3.0 vs older), rejects unsupported entity/parent types or duplicate entity names with `FAILURE_WITHOUT_EXECUTION`, and invokes `parent_spec.add_<entity_type>(name=entity_name, **entity_properties)` (catching spec creation errors as `FAILURE_BEFORE_EXECUTION_ON_MODEL`). If the simulator is currently `RUNNING`, it brackets `do_spawn()` with `pause()` and `unpause()`; this method is the active cross-package runtime-spawning entry point called by `MujocoEntitySpawner._add_to_simulator` and `MujocoKinematicStructureEntitySpawner._spawn_shape` in `semantic_digital_twin.adapters.multi_sim`.

**Contract (Docstring):** This method adds a new entity to the simulation.

The entity can be a body, joint, geom, frame, or site.

**Parameters:**
- `entity_name`: `str` — The name of the new entity.
- `entity_type`: `str` — The type of the new entity. Can be "body", "joint", "geom", "actuator", "frame", or "site".
- `entity_properties`: `dict[str, Any]` — A dictionary of properties for the new entity.
- `parent_name`: `str | None` = `None` — The name of the parent body or frame to attach the new entity to. If None, the worldbody is used.
- `parent_type`: `str` = `'body'` — The type of the parent entity. Must be "body" for now.

**Returns:** `SimulatorCallbackResult` — A SimulatorCallbackResult object indicating the result of the operation.

**Implementation Details:**
- Key calls: `SimulatorCallbackResult`, `self.pause`, `do_spawn`, `self.unpause`, `parent_spec.__getattribute__(f'add_{entity_type}')`, `parent_spec.__getattribute__`, `mujoco.mj_version`, `self._mj_spec.__getattribute__(entity_type)`, `self._mj_spec.__getattribute__`, `self._mj_spec.__getattribute__(f'find_{entity_type}')` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3912 (MujocoEntitySpawner._add_to_simulator)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3959 (MujocoKinematicStructureEntitySpawner._spawn_shape)`

##### `MujocoSimulator.add_entity.<locals>.do_spawn`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/mujoco_simulator.py:L1835-L1843`](../../../../../physics_simulators/src/physics_simulators/mujoco_simulator.py#L1835-L1843) (9 LOC)

```python
def do_spawn()
```

**Explanation:** Inner helper inside `add_entity` that acquires `_model_lock`, recompiles `(_mj_model, _mj_data)` from the mutated `_mj_spec`, and—when running with a viewer (`not self.headless`)—reloads the new model and data into the passive MuJoCo viewer (`_renderer._sim().load`) followed by `mujoco.mj_step1` if no background simulation thread is active.

**Implementation Details:**
- Key calls: `self._mj_spec.recompile`, `self._renderer._sim().load`, `self._renderer._sim`, `mujoco.mj_step1`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `add_entity` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
