[Master Index](../../../README.md) / [Package Guide (`physics_simulators`)](../../README.md)

# Module `physics_simulators.base_simulator`

- **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py) (615 lines)
- **Package / Subpackage:** `physics_simulators`
- **Definitions:** 9 classes, 0 top-level functions, 46 total functions/methods (45 active, 1 test-only, 0 unreferenced)

## Overview

Defines the engine-agnostic simulation framework at the foundation of `physics_simulators`, including `BaseSimulator`, `SimulatorRenderer`, `SimulatorConstraints`, `SimulatorState`, `SimulatorStopReason`, `SimulatorCallback`, and `SimulatorCallbackResult`. `BaseSimulator` manages the simulation lifecycle (`start`, `run`, `step`, `pause`, `unpause`, `reset`, `stop`), optional background simulation and 60 Hz rendering threads, termination constraint checks, `atexit` cleanup hooks, and a dual class-level/instance-level callback registry decorated via `@BaseSimulator.simulator_callback`. Concrete engines such as `MujocoSimulator` subclass `BaseSimulator` and override its lifecycle hooks (`start_callback`, `step_callback`, `reset_callback`, `stop_callback`), while higher-level CRAM adapters like `semantic_digital_twin.adapters.multi_sim.MultiSim` and `MujocoVideoRecorder` drive it in either threaded or synchronous stepped modes.

## Contents

- **Classes:** [`SimulatorState`](#class-simulatorstate) (0 methods), [`SimulatorStopReason`](#class-simulatorstopreason) (0 methods), [`SimulatorConstraints`](#class-simulatorconstraints) (0 methods), [`SimulatorRenderer`](#class-simulatorrenderer) (6 methods), [`SimulatorCallbackResult`](#class-simulatorcallbackresult) (1 methods), [`SimulatorCallbackResult.OutputType`](#class-simulatorcallbackresultoutputtype) (0 methods), [`SimulatorCallbackResult.ResultType`](#class-simulatorcallbackresultresulttype) (0 methods), [`SimulatorCallback`](#class-simulatorcallback) (2 methods), [`BaseSimulator`](#class-basesimulator) (37 methods)

## Classes

### Class `SimulatorState`

**Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L13-L20`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L13-L20) | **Bases:** `Enum` | **Class references:** 25 prod, 25 test

Simulator State Enum.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimulatorStopReason`

**Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L23-L33`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L23-L33) | **Bases:** `Enum` | **Class references:** 9 prod, 6 test

Simulator Stop Reason.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimulatorConstraints`

**Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L37-L40`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L37-L40) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 13 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `max_real_time` | `float` | `None` |  |
| `max_simulation_time` | `float` | `None` |  |
| `max_number_of_steps` | `int` | `None` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimulatorRenderer`

**Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L44-L78`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L44-L78) | **Decorators:** `@dataclass` | **Class references:** 7 prod, 0 test

Base class for Renderer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_is_running` | `bool` | `False` |  |

#### `SimulatorRenderer.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L51-L53`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L51-L53) (3 LOC)

```python
def __init__(self)
```

**Explanation:** Initializes a `SimulatorRenderer` instance by setting its internal `_is_running` flag to `True` and registering `self.close` with Python's `atexit` handler. This guarantees renderer resources are cleaned up if the process exits unexpectedly before an explicit stop. Concrete subclasses like `MujocoRenderer` call `super().__init__()` after storing their backend viewer handle.

**Implementation Details:**
- Mutates state: `self._is_running`
- Key calls: `atexit.register`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `physics_simulators.mujoco_simulator.MujocoRenderer.__init__`
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:65 (MujocoRenderer.__init__)`

#### `SimulatorRenderer.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L55-L56`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L55-L56) (2 LOC)

```python
def __enter__(self)
```

**Explanation:** Implements the context-manager entry hook by returning `self` unchanged. `BaseSimulator.run` and the dedicated render thread in `BaseSimulator.start` enter `with self.renderer:` so that exiting the loop always triggers renderer shutdown via `__exit__`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SimulatorRenderer.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L58-L59`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L58-L59) (2 LOC)

```python
def __exit__(self, exc_type, exc_value, traceback)
```

**Explanation:** Implements the context-manager exit hook by unconditionally invoking `self.close()` regardless of whether an exception occurred inside the `with` block. This ensures GUI windows or renderer handles are released cleanly whenever `BaseSimulator.run` or the background render loop terminates.

**Parameters:**
- `exc_type`
- `exc_value`
- `traceback`

**Implementation Details:**
- Key calls: `self.close`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SimulatorRenderer.is_running`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L61-L65`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L61-L65) (5 LOC)

```python
def is_running(self) -> bool
```

**Explanation:** Check if the renderer is running.

**Returns:** `bool` — Returns `self._is_running`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 1)
- Overridden by: `physics_simulators.mujoco_simulator.MujocoRenderer.is_running`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:302 (BaseSimulator.start)`, `physics_simulators/src/physics_simulators/base_simulator.py:321 (BaseSimulator.start.render)`, `physics_simulators/src/physics_simulators/base_simulator.py:391 (BaseSimulator.stop)`, `physics_simulators/src/physics_simulators/base_simulator.py:500 (BaseSimulator.stop_callback)`, `physics_simulators/src/physics_simulators/base_simulator.py:535 (BaseSimulator.should_stop_callback)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:55 (TestBaseSimulator._start_and_stop_simulator)`

#### `SimulatorRenderer.sync`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L67-L71`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L67-L71) (5 LOC)

```python
def sync(self)
```

**Explanation:** Update the renderer.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:322 (BaseSimulator.start.render)`, `physics_simulators/src/physics_simulators/base_simulator.py:479 (BaseSimulator.render)`

#### `SimulatorRenderer.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L73-L78`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L73-L78) (6 LOC)

```python
def close(self)
```

**Explanation:** Close the renderer.

**Implementation Details:**
- Mutates state: `self._is_running`
- Key calls: `atexit.unregister`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Overridden by: `physics_simulators.mujoco_simulator.MujocoRenderer.close`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:53 (SimulatorRenderer.__init__)`, `physics_simulators/src/physics_simulators/base_simulator.py:59 (SimulatorRenderer.__exit__)`, `physics_simulators/src/physics_simulators/base_simulator.py:392 (BaseSimulator.stop)`, `physics_simulators/src/physics_simulators/base_simulator.py:501 (BaseSimulator.stop_callback)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:85 (TestBaseSimulator._run_with_constraints)`

### Class `SimulatorCallbackResult`

**Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L82-L127`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L82-L127) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 50 test

Container for callback result, including its type, info, and result.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `ResultType` | *(required)* | Result type. |
| `info` | `str` | `None` | Information about the result. |
| `result` | `Any` | `None` | Result of the callback. |

#### `SimulatorCallbackResult.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L125-L127`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L125-L127) (3 LOC)

```python
def __call__(self)
```

**Explanation:** Evaluates a deferred callable stored in `self.result` by invoking `self.result()`, replaces `self.result` with the returned value, and returns `self`. This allows callbacks that wrap lazy computations inside a `SimulatorCallbackResult` to be realized on demand while preserving the result metadata (`type` and `info`).

**Implementation Details:**
- Mutates state: `self.result`
- Key calls: `self.result`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `SimulatorCallbackResult.OutputType`

**Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L87-L94`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L87-L94) | **Bases:** `str`, `Enum` | **Class references:** 0 prod, 0 test

Output type for SimulatorCallbackResult.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimulatorCallbackResult.ResultType`

**Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L96-L108`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L96-L108) | **Bases:** `Enum` | **Class references:** 1 prod, 0 test

Result type for SimulatorCallbackResult.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimulatorCallback`

**Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L131-L164`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L131-L164) | **Decorators:** `@dataclass` | **Class references:** 9 prod, 3 test

Base class for Simulator Callback.

#### `SimulatorCallback.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L136-L143`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L136-L143) (8 LOC)

```python
def __init__(self, callback: Callable)
```

**Explanation:** Initialize the function with the callback.

**Parameters:**
- `callback`: `Callable` — callback function

**Implementation Details:**
- Mutates state: `self.__name__`, `self._call`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SimulatorCallback.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L145-L164`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L145-L164) (20 LOC)

```python
def __call__(self, *args, render: bool=True, **kwargs) -> SimulatorCallbackResult
```

**Explanation:** Call the callback function and return the result, it also checks if the result
is of type SimulatorCallbackResult and if the first argument is of type
BaseSimulator.

**Parameters:**
- `*args`
- `render`: `bool` = `True` — Whether to trigger rendering, used for modification on the simulator.
- `**kwargs` — Additional keyword arguments for the callback function.

**Returns:** `SimulatorCallbackResult` — The result of the callback function.

**Implementation Details:**
- Key calls: `simulator.renderer.sync`, `isinstance`, `TypeError`, `self._call`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `BaseSimulator`

**Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L168-L615`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L168-L615) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 7 test

Base class for Base Simulator.

This class is intended as an abstract foundation for all specific simulators in your
project. You do not use BaseSimulator directly to run a concrete physics engine;
instead, you subclass it and implement engine-specific logic.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_headless` | `bool` | `field(repr=False)` |  |
| `_step_size` | `float` | `field(default=0.001, repr=False)` |  |
| `_callbacks` | `list[SimulatorCallback]` | `field(default_factory=list, repr=False)` |  |
| `config` | `dict` | `field(default_factory=dict)` | Configuration for the simulator, it can be used to store any information that is needed for the simulator. |
| `name` | `ClassVar[str]` | `'Base Simulation'` | Name of the simulator. |
| `ext` | `ClassVar[str]` | `''` | Extension of the simulator description file. |
| `logger` | `ClassVar[logging.Logger]` | `logging.getLogger(__name__)` | Logger for the simulator. |
| `simulation_thread` | `Thread \| None` | `field(init=False, default=None)` | Simulation thread, run step() method in this thread. |
| `render_thread` | `Thread \| None` | `field(init=False, default=None)` | Render thread, run render() method in this thread. |
| `class_level_callbacks` | `ClassVar[list[SimulatorCallback]]` | `[]` | Class level callback functions. |
| `instance_level_callbacks` | `list[SimulatorCallback]` | `field(init=False, default_factory=list)` | Instance level callback functions. |
| `_current_number_of_steps` | `int` | `field(init=False, default=0, repr=False)` | Current number of steps in the simulation. |
| `_start_real_time` | `float` | `field(init=False, repr=False)` | Real time when the simulation starts, used for calculating the elapsed real time during the simulation. |
| `_current_render_time` | `float` | `field(init=False, repr=False)` | Real time when the renderer is last updated, used for calculating the elapsed real time during rendering. |
| `_state` | `SimulatorState` | `field(init=False, repr=False)` | Current state of the simulator. |
| `_stop_reason` | `SimulatorStopReason \| None` | `field(init=False, default=None, repr=False)` | Reason for stopping the simulator. |
| `_renderer` | `SimulatorRenderer` | `field(init=False, repr=False)` | Renderer for the simulator, it can be used to render the simulation in real time, and it can also be used to check if the renderer is still running or not. |

#### `BaseSimulator.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L261-L270`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L261-L270) (10 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes all runtime dataclass fields of `BaseSimulator` after construction: captures `_start_real_time` and `_current_render_time` from `current_real_time`, sets `_state` to `SimulatorState.STOPPED`, clears `_stop_reason`, creates a default no-op `SimulatorRenderer`, initializes `instance_level_callbacks`, and registers any callbacks supplied via `_callbacks` through `add_instance_callback`. It also registers `self.stop` with `atexit` so background threads and viewers are shut down on interpreter exit.

**Implementation Details:**
- Mutates state: `self._current_render_time`, `self._renderer`, `self._start_real_time`, `self._state`, `self._stop_reason`, `self.instance_level_callbacks`
- Key calls: `atexit.register`, `self.add_instance_callback`, `SimulatorRenderer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `physics_simulators.mujoco_simulator.MujocoSimulator.__post_init__`
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:114 (MujocoSimulator.__post_init__)`

#### `BaseSimulator.callbacks`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L273-L280`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L273-L280) (8 LOC)

```python
@property
def callbacks(self)
```

**Explanation:** Constructs and returns a dictionary mapping every registered callback name to a `functools.partial(callback, self)` bound to this simulator instance, combining `class_level_callbacks` followed by `instance_level_callbacks`. If an instance callback shares a name with a class callback, the instance entry shadows the class entry in the returned mapping. Currently exercised exclusively in test suites (`TEST_ONLY`) to invoke simulator callbacks dynamically by string name.

**Implementation Details:**
- Key calls: `partial`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (52 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 52)
- Test references: `test/physics_simulators_test/test_base_simulator.py:268 (TestBaseSimulator.test_making_functions)`, `test/physics_simulators_test/test_base_simulator.py:269 (TestBaseSimulator.test_making_functions)`, `test/physics_simulators_test/test_mujoco_simulator.py:452 (TestMujocoSimulator.test_functions)`, `test/physics_simulators_test/test_mujoco_simulator.py:443 (TestMujocoSimulator.test_functions)`, `test/physics_simulators_test/test_mujoco_simulator.py:434 (TestMujocoSimulator.test_functions)` (+47 more)

#### `BaseSimulator.start`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L282-L326`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L282-L326) (45 LOC)

```python
def start(self, simulate_in_thread: bool=True, render_in_thread: bool=False, constraints: SimulatorConstraints=None, time_out_in_seconds: float=10.0)
```

**Explanation:** Starts the simulator by invoking `start_callback()` and `reset()`, then polls `self.renderer.is_running()` at 0.1-second intervals up to `time_out_in_seconds` (logging an error and returning early if the renderer never starts). Once ready, it zeroes `_current_number_of_steps`, records `_start_real_time`, transitions `_state` to `SimulatorState.RUNNING`, clears `_stop_reason`, and optionally spawns `simulation_thread` (running `self.run(constraints)`) when `simulate_in_thread=True` and/or a 60 Hz `render_thread` when `not self.headless and render_in_thread`. Cross-package callers include `MultiSim.start_simulation` (threaded mode) and `MujocoSim.start_stepped_simulation` / `MujocoVideoRecorder.start` (which pass `simulate_in_thread=False, render_in_thread=False` for deterministic lockstep stepping).

**Contract (Docstring):** Start the simulator, if run_in_thread is True, run the simulator in a thread
until the constraints are met.

**Parameters:**
- `simulate_in_thread`: `bool` = `True` — True to simulate the simulator in a thread
- `render_in_thread`: `bool` = `False` — True to render the simulator in a thread
- `constraints`: `SimulatorConstraints` = `None` — constraints for stopping the simulator
- `time_out_in_seconds`: `float` = `10.0` — timeout for starting the renderer

**Implementation Details:**
- Mutates state: `self._current_number_of_steps`, `self._start_real_time`, `self._state`, `self._stop_reason`, `self.render_thread`, `self.simulation_thread`
- Key calls: `Thread`, `self.render_thread.start`, `self.simulation_thread.start`, `range`, `int`, `self.renderer.is_running`, `time.sleep`, `self.log_info`, `self.log_error`, `self.reset` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:234 (MujocoVideoRecorder.start)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4948 (MultiSim.start_simulation)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5029 (MujocoSim.start_stepped_simulation)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:49 (TestBaseSimulator._start_and_stop_simulator)`, `test/physics_simulators_test/test_base_simulator.py:60 (TestBaseSimulator._pause_and_unpause_simulator)`, `test/physics_simulators_test/test_base_simulator.py:81 (TestBaseSimulator._run_with_constraints)`

#### `BaseSimulator.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L328-L358`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L328-L358) (31 LOC)

```python
def run(self, constraints: SimulatorConstraints=None)
```

**Explanation:** Executes the main simulation loop inside `with self.renderer:` while `self.state != SimulatorState.STOPPED`. On each iteration it evaluates `should_stop(constraints)` (setting `_state` to `STOPPED` and breaking if a stop reason is returned), dispatches on `self.state`—calling `reset()` if `current_simulation_time == 0.0` followed by `step()` when `RUNNING`, or invoking `pause_callback()` and sleeping `step_size` seconds when `PAUSED`—and triggers `self.render()` at ~60 Hz whenever no separate `render_thread` is running. After exiting the loop and closing the renderer context, it calls `stop_callback()`.

**Contract (Docstring):** Run the simulator while the state is RUNNING or until the constraints are met.

**Parameters:**
- `constraints`: `SimulatorConstraints` = `None` — constraints for stopping the simulator

**Implementation Details:**
- Mutates state: `self._current_render_time`, `self._state`, `self._stop_reason`
- Key calls: `self.stop_callback`, `self.should_stop`, `self.reset`, `self.step`, `self.pause_callback`, `time.sleep`, `self.render`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:315 (BaseSimulator.start)`

#### `BaseSimulator.step`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L360-L371`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L360-L371) (12 LOC)

```python
def step(self)
```

**Explanation:** Advances the simulation by a single discrete timestep in a fixed four-phase pipeline: `pre_step_callback()`, `write_data_to_simulator()`, `step_callback()`, and `read_data_from_simulator()`. In threaded mode this is invoked continuously by `run()`, while in stepped mode cross-package callers `MujocoSim.step_simulation` and `MujocoVideoRecorder.advance_simulation` call `step()` directly in deterministic loops. Because `MujocoSynchronizer` monkey-patches `read_data_from_simulator` onto the simulator instance, every `step()` automatically pushes updated MuJoCo joint/body states back to the `semantic_digital_twin` `World`.

**Contract (Docstring):** Step the simulator.

It reads the data from the viewer and writes the data to the simulator, then it
reads the data from the simulator and writes the data to the viewer. It also
increments the current simulation time and the current number of steps.

**Implementation Details:**
- Key calls: `self.read_data_from_simulator`, `self.step_callback`, `self.write_data_to_simulator`, `self.pre_step_callback`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:301 (MujocoVideoRecorder.advance_simulation)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5043 (MujocoSim.step_simulation)`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:344 (BaseSimulator.run)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:163 (TestBaseSimulator.test_step_simulator)`

#### `BaseSimulator.write_data_to_simulator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L373-L377`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L373-L377) (5 LOC)

```python
def write_data_to_simulator(self)
```

**Explanation:** Write data to the simulator.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:369 (BaseSimulator.step)`

#### `BaseSimulator.read_data_from_simulator`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L379-L383`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L379-L383) (5 LOC)

```python
def read_data_from_simulator(self)
```

**Explanation:** Provides a no-op hook executed at the end of every `BaseSimulator.step()` call to read updated physical state out of the underlying engine. In production CRAM pipelines, `semantic_digital_twin.adapters.multi_sim.MujocoSynchronizer.__post_init__` dynamically binds this attribute on the simulator instance to `self._sim_to_world`, and `MujocoSynchronizer.stop` deletes the instance override to restore the class no-op.

**Contract (Docstring):** Read data from the simulator.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4290 (MujocoSynchronizer.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4847 (MujocoSynchronizer.stop)`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:371 (BaseSimulator.step)`

#### `BaseSimulator.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L385-L398`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L385-L398) (14 LOC)

```python
def stop(self)
```

**Explanation:** Shuts down the simulator cleanly: unregisters `self.stop` from `atexit`, closes the renderer if `self.renderer.is_running()`, joins `render_thread` if alive, sets `_state` to `SimulatorState.STOPPED`, joins `simulation_thread` if alive, and records `_stop_reason = SimulatorStopReason.STOP`. Called cross-package by `MultiSim.stop_simulation` and `MujocoVideoRecorder.stop` to tear down simulation threads and passive viewer windows without leaking resources.

**Contract (Docstring):** Stop the simulator, close the renderer and join the simulation thread if it
exists and is alive.

**Implementation Details:**
- Mutates state: `self._state`, `self._stop_reason`
- Key calls: `self.simulation_thread.is_alive`, `self.simulation_thread.join`, `self.render_thread.is_alive`, `self.render_thread.join`, `self.renderer.is_running`, `self.renderer.close`, `atexit.unregister`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:258 (MujocoVideoRecorder.stop)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4955 (MultiSim.stop_simulation)`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:270 (BaseSimulator.__post_init__)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:52 (TestBaseSimulator._start_and_stop_simulator)`, `test/physics_simulators_test/test_base_simulator.py:73 (TestBaseSimulator._pause_and_unpause_simulator)`, `test/physics_simulators_test/test_mujoco_simulator.py:45 (TestMujocoSimulator.simulator)`

#### `BaseSimulator.pause`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L400-L409`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L400-L409) (10 LOC)

```python
def pause(self)
```

**Explanation:** Transitions the simulator from `SimulatorState.RUNNING` to `SimulatorState.PAUSED` without pausing or closing the renderer. If the simulator is not currently `RUNNING`, it logs a warning and leaves `_state` unchanged. Used cross-package by `MultiSim.pause_simulation` and internally by `MujocoSimulator.add_entity` before recompiling a live model.

**Contract (Docstring):** Pause the simulator.

It doesn't pause the renderer.

**Implementation Details:**
- Mutates state: `self._state`
- Key calls: `self.log_warning`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4962 (MultiSim.pause_simulation)`
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:1846 (MujocoSimulator.add_entity)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:64 (TestBaseSimulator._pause_and_unpause_simulator)`

#### `BaseSimulator.unpause`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L411-L419`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L411-L419) (9 LOC)

```python
def unpause(self)
```

**Explanation:** Resumes a paused simulation by calling `unpause_callback()` and transitioning `_state` from `SimulatorState.PAUSED` back to `SimulatorState.RUNNING`. If the simulator is not currently `PAUSED`, it logs a warning and makes no state change. Used cross-package by `MultiSim.unpause_simulation` and internally by `MujocoSimulator.add_entity` after model recompilation completes.

**Contract (Docstring):** Unpause the simulator and run the simulator.

**Implementation Details:**
- Mutates state: `self._state`
- Key calls: `self.unpause_callback`, `self.log_warning`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4969 (MultiSim.unpause_simulation)`
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:1848 (MujocoSimulator.add_entity)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:67 (TestBaseSimulator._pause_and_unpause_simulator)`, `test/physics_simulators_test/test_base_simulator.py:70 (TestBaseSimulator._pause_and_unpause_simulator)`

#### `BaseSimulator.reset`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L421-L429`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L421-L429) (9 LOC)

```python
def reset(self)
```

**Explanation:** Resets the simulation state by delegating to engine-specific `reset_callback()`, then resetting `_current_number_of_steps` to `0` and `_start_real_time` to `self.current_real_time`. Invoked at startup in `start()`, on the first step at `t == 0.0` in `run()`, and cross-package via `MultiSim.reset_simulation`.

**Contract (Docstring):** Reset the simulator, set the start_real_time to current_real_time,
current_simulate_time to 0.0, current_number_of_steps to 0, and run the
simulator.

**Implementation Details:**
- Mutates state: `self._current_number_of_steps`, `self._start_real_time`
- Key calls: `self.reset_callback`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 1)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4975 (MultiSim.reset_simulation)`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:300 (BaseSimulator.start)`, `physics_simulators/src/physics_simulators/base_simulator.py:343 (BaseSimulator.run)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:174 (TestBaseSimulator.test_reset_simulator)`

#### `BaseSimulator.should_stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L431-L467`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L431-L467) (37 LOC)

```python
def should_stop(self, constraints: SimulatorConstraints=None) -> SimulatorStopReason | None
```

**Explanation:** Evaluates whether the simulation loop in `run()` should terminate, returning a `SimulatorStopReason` or `None`. When `constraints` is provided, it checks `max_real_time` (comparing `current_real_time - start_real_time`), `max_simulation_time` (comparing `current_simulation_time`), and `max_number_of_steps` (comparing `current_number_of_steps`) in that order, logging an info message and returning the corresponding `SimulatorStopReason` enum member if any limit is reached. If `constraints` is `None` or no limit has been exceeded, it delegates to `should_stop_callback()` (which checks whether the renderer is still open).

**Contract (Docstring):** Check if the simulator should stop based on the constraints.

**Parameters:**
- `constraints`: `SimulatorConstraints` = `None` — constraints for stopping the simulator

**Returns:** `SimulatorStopReason | None` — bool, True if the simulator should stop, False otherwise

**Implementation Details:**
- Key calls: `self.should_stop_callback`, `self.log_info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:336 (BaseSimulator.run)`

#### `BaseSimulator.start_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L469-L476`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L469-L476) (8 LOC)

```python
def start_callback(self)
```

**Explanation:** This function is called when the simulator starts.

It initializes the current simulation time and the renderer.

**Implementation Details:**
- Mutates state: `self._current_simulation_time`, `self._renderer`
- Key calls: `SimulatorRenderer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `physics_simulators.mujoco_simulator.MujocoSimulator.start_callback`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:299 (BaseSimulator.start)`

#### `BaseSimulator.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L478-L479`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L478-L479) (2 LOC)

```python
def render(self)
```

**Explanation:** Synchronizes the active renderer with the latest simulator state by calling `self.renderer.sync()`. Invoked periodically at 60 Hz inside `run()` when rendering on the simulation thread, and called explicitly cross-package by `MujocoSim.step_simulation` after stepping physics forward by a requested duration.

**Implementation Details:**
- Key calls: `self.renderer.sync`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 3, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5044 (MujocoSim.step_simulation)`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:357 (BaseSimulator.run)`

#### `BaseSimulator.pre_step_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L481-L482`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L481-L482) (2 LOC)

```python
def pre_step_callback(self)
```

**Explanation:** Provides an overridable no-op hook invoked at the start of every `BaseSimulator.step()` call, before `write_data_to_simulator()` and `step_callback()`. Subclasses or wrappers can override it to perform per-step preparation or instrumentation prior to physics integration.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:368 (BaseSimulator.step)`

#### `BaseSimulator.step_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L484-L492`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L484-L492) (9 LOC)

```python
def step_callback(self)
```

**Explanation:** This function is called after the step function.

It increments the current simulation time and the current number of steps.

**Implementation Details:**
- Mutates state: `self._current_number_of_steps`, `self._current_simulation_time`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `physics_simulators.mujoco_simulator.MujocoSimulator.step_callback`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:370 (BaseSimulator.step)`

#### `BaseSimulator.stop_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L494-L501`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L494-L501) (8 LOC)

```python
def stop_callback(self)
```

**Explanation:** This function is called when the simulator stops.

It closes the renderer.

**Implementation Details:**
- Key calls: `self.renderer.is_running`, `self.renderer.close`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:358 (BaseSimulator.run)`

#### `BaseSimulator.pause_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L503-L511`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L503-L511) (9 LOC)

```python
def pause_callback(self)
```

**Explanation:** This function is called when the simulator is paused.

It updates the start_real_time to current_real_time - current_simulation_time.

**Implementation Details:**
- Mutates state: `self._start_real_time`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:347 (BaseSimulator.run)`

#### `BaseSimulator.unpause_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L513-L517`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L513-L517) (5 LOC)

```python
def unpause_callback(self)
```

**Explanation:** This function is called when the simulator is unpaused.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:416 (BaseSimulator.unpause)`

#### `BaseSimulator.reset_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L519-L525`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L519-L525) (7 LOC)

```python
def reset_callback(self)
```

**Explanation:** This function is called when the simulator is reset.

It sets the current simulation time to 0.0.

**Implementation Details:**
- Mutates state: `self._current_simulation_time`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `physics_simulators.mujoco_simulator.MujocoSimulator.reset_callback`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:427 (BaseSimulator.reset)`

#### `BaseSimulator.should_stop_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L527-L536`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L527-L536) (10 LOC)

```python
def should_stop_callback(self) -> SimulatorStopReason | None
```

**Explanation:** This function is called when the simulator should stop.

It returns None if the renderer is running, otherwise it returns
SimulatorStopReason.VIEWER_IS_CLOSED.

**Returns:** `SimulatorStopReason | None` — Returns `None if self.renderer.is_running() else SimulatorStopReason.VIEWER_IS_CLOSED`.

**Implementation Details:**
- Key calls: `self.renderer.is_running`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:441 (BaseSimulator.should_stop)`, `physics_simulators/src/physics_simulators/base_simulator.py:467 (BaseSimulator.should_stop)`

#### `BaseSimulator.log_info`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L539-L540`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L539-L540) (2 LOC)

```python
@classmethod
def log_info(cls, message: str)
```

**Explanation:** Class-level logging convenience wrapper that emits an `INFO`-level record to `cls.logger` prefixed with `[<cls.name>] `. Used across `BaseSimulator` and `MujocoSimulator` for lifecycle notices, constraint-triggered stops, and callback registration messages.

**Parameters:**
- `message`: `str`

**Implementation Details:**
- Key calls: `cls.logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:306 (BaseSimulator.start)`, `physics_simulators/src/physics_simulators/base_simulator.py:447 (BaseSimulator.should_stop)`, `physics_simulators/src/physics_simulators/base_simulator.py:455 (BaseSimulator.should_stop)`, `physics_simulators/src/physics_simulators/base_simulator.py:463 (BaseSimulator.should_stop)`, `physics_simulators/src/physics_simulators/base_simulator.py:603 (BaseSimulator.add_callback)`

#### `BaseSimulator.log_warning`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L543-L544`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L543-L544) (2 LOC)

```python
@classmethod
def log_warning(cls, message: str)
```

**Explanation:** Class-level logging convenience wrapper that emits a `WARNING`-level record to `cls.logger` prefixed with `[<cls.name>] `. Used for non-fatal issues such as invalid `pause`/`unpause` state transitions and MuJoCo `MjSpec` lookup/recompilation workarounds.

**Parameters:**
- `message`: `str`

**Implementation Details:**
- Key calls: `cls.logger.warning`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:407 (BaseSimulator.pause)`, `physics_simulators/src/physics_simulators/base_simulator.py:419 (BaseSimulator.unpause)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:204 (MujocoSimulator._fix_prefix_and_recompile)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:956 (MujocoSimulator.attach)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:967 (MujocoSimulator.attach)`

#### `BaseSimulator.log_error`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L547-L548`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L547-L548) (2 LOC)

```python
@classmethod
def log_error(cls, message: str)
```

**Explanation:** Class-level logging convenience wrapper that emits an `ERROR`-level record to `cls.logger` prefixed with `[<cls.name>] `. Used in `start()` when the renderer fails to enter a running state within `time_out_in_seconds`.

**Parameters:**
- `message`: `str`

**Implementation Details:**
- Key calls: `cls.logger.error`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:308 (BaseSimulator.start)`

#### `BaseSimulator.headless`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L551-L552`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L551-L552) (2 LOC)

```python
@property
def headless(self) -> bool
```

**Explanation:** Read-only property returning `_headless`, indicating whether the simulator runs without an interactive viewer window. Checked by `BaseSimulator.start` before spawning a render thread and by `MujocoSimulator` (`start_callback`, `_fix_prefix_and_recompile`, `save`, `load`, `enable_contact`, `add_entity`) to decide whether to launch or reload the passive MuJoCo viewer.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 13)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:317 (BaseSimulator.start)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:160 (MujocoSimulator.start_callback)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:229 (MujocoSimulator._fix_prefix_and_recompile)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:1522 (MujocoSimulator.save)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:1571 (MujocoSimulator.load)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:1746 (MujocoSimulator.enable_contact)` (+1 more)
- Test references: `test/physics_simulators_test/test_base_simulator.py:34 (TestBaseSimulator.simulator_factory._make_simulator)`, `test/physics_simulators_test/test_base_simulator.py:44 (TestBaseSimulator._assert_initialized)`, `test/physics_simulators_test/test_mujoco_simulator.py:39 (TestMujocoSimulator.simulator)`, `test/physics_simulators_test/test_mujoco_simulator.py:553 (TestMujocoSimulatorComplex.make_simulator)`, `test/physics_simulators_test/test_mujoco_simulator.py:640 (TestMujocoSimulatorComplex.test_running_2_simulators)` (+8 more)

#### `BaseSimulator.step_size`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L555-L556`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L555-L556) (2 LOC)

```python
@property
def step_size(self) -> float
```

**Explanation:** Read-only property returning the configured physics integration timestep `_step_size` in seconds (default `1e-3`). Used by `MujocoSimulator.__post_init__` to set `option.timestep`, by `BaseSimulator.run` to sleep while paused, and cross-package by `MujocoSim.step_simulation` and `MujocoVideoRecorder.advance_simulation` to compute how many discrete `step()` calls correspond to a requested simulated duration.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 4, dynamic: 0, tests: 17)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:295 (MujocoVideoRecorder.advance_simulation)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5042 (MujocoSim.step_simulation)`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:351 (BaseSimulator.run)`, `physics_simulators/src/physics_simulators/base_simulator.py:348 (BaseSimulator.run)`, `physics_simulators/src/physics_simulators/base_simulator.py:491 (BaseSimulator.step_callback)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:136 (MujocoSimulator.__post_init__)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:35 (TestBaseSimulator.simulator_factory._make_simulator)`, `test/physics_simulators_test/test_base_simulator.py:97 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:119 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:160 (TestBaseSimulator.test_step_simulator)`, `test/physics_simulators_test/test_base_simulator.py:157 (TestBaseSimulator.test_step_simulator)` (+12 more)

#### `BaseSimulator.state`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L559-L560`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L559-L560) (2 LOC)

```python
@property
def state(self) -> SimulatorState
```

**Explanation:** Read-only property returning the current `SimulatorState` (`STOPPED`, `PAUSED`, or `RUNNING`). Heavily referenced both internally (in `run`, `pause`, `unpause`, `step_callback`, `add_entity`) and cross-package in `MultiSim` (`start_simulation`, `pause_simulation`, `unpause_simulation`, `is_running`) and `MujocoSim` (`start_stepped_simulation`, `step_simulation`) to guard lifecycle transitions.

**Returns:** `SimulatorState`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 8, dynamic: 15, tests: 23)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4945 (MultiSim.start_simulation)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4961 (MultiSim.pause_simulation)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4968 (MultiSim.unpause_simulation)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4978 (MultiSim.is_running)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5026 (MujocoSim.start_stepped_simulation)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5040 (MujocoSim.step_simulation)`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:340 (BaseSimulator.run)`, `physics_simulators/src/physics_simulators/base_simulator.py:335 (BaseSimulator.run)`, `physics_simulators/src/physics_simulators/base_simulator.py:406 (BaseSimulator.pause)`, `physics_simulators/src/physics_simulators/base_simulator.py:415 (BaseSimulator.unpause)`, `physics_simulators/src/physics_simulators/base_simulator.py:490 (BaseSimulator.step_callback)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:170 (MujocoSimulator.step_callback._do_step)` (+2 more)
- Test references: `test/physics_simulators_test/test_base_simulator.py:43 (TestBaseSimulator._assert_initialized)`, `test/physics_simulators_test/test_base_simulator.py:50 (TestBaseSimulator._start_and_stop_simulator)`, `test/physics_simulators_test/test_base_simulator.py:53 (TestBaseSimulator._start_and_stop_simulator)`, `test/physics_simulators_test/test_base_simulator.py:61 (TestBaseSimulator._pause_and_unpause_simulator)`, `test/physics_simulators_test/test_base_simulator.py:68 (TestBaseSimulator._pause_and_unpause_simulator)` (+18 more)

#### `BaseSimulator.stop_reason`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L563-L564`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L563-L564) (2 LOC)

```python
@property
def stop_reason(self) -> SimulatorStopReason
```

**Explanation:** Read-only property returning `_stop_reason`, a `SimulatorStopReason` enum member explaining why the last simulation run terminated (or `None` while running or before the first stop). Inspected in `run()` to exit the simulation loop once `should_stop()` returns a non-`None` reason.

**Returns:** `SimulatorStopReason`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 10)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:337 (BaseSimulator.run)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:45 (TestBaseSimulator._assert_initialized)`, `test/physics_simulators_test/test_base_simulator.py:54 (TestBaseSimulator._start_and_stop_simulator)`, `test/physics_simulators_test/test_base_simulator.py:128 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:109 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:151 (TestBaseSimulator.test_step_simulator)` (+5 more)

#### `BaseSimulator.start_real_time`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L567-L568`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L567-L568) (2 LOC)

```python
@property
def start_real_time(self) -> float
```

**Explanation:** Read-only property returning `_start_real_time`, the wall-clock Unix timestamp recorded when the simulator initialized, started, or reset (and shifted forward by `pause_callback` while paused). Used by `should_stop()` to compute elapsed wall-clock time against `SimulatorConstraints.max_real_time`.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:444 (BaseSimulator.should_stop)`, `physics_simulators/src/physics_simulators/base_simulator.py:510 (BaseSimulator.pause_callback)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:103 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:124 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:212 (TestBaseSimulator.test_run_with_multiple_constraints_simulator)`

#### `BaseSimulator.current_real_time`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L571-L572`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L571-L572) (2 LOC)

```python
@property
def current_real_time(self) -> float
```

**Explanation:** Read-only property returning the current wall-clock Unix timestamp in seconds via `time.time()`. Used throughout `BaseSimulator` for initializing/resetting `_start_real_time`, throttling 60 Hz rendering in `run()`, adjusting pause time in `pause_callback()`, and enforcing `max_real_time` constraints.

**Returns:** `float`

**Implementation Details:**
- Key calls: `time.time`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 3)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:262 (BaseSimulator.__post_init__)`, `physics_simulators/src/physics_simulators/base_simulator.py:266 (BaseSimulator.__post_init__)`, `physics_simulators/src/physics_simulators/base_simulator.py:311 (BaseSimulator.start)`, `physics_simulators/src/physics_simulators/base_simulator.py:356 (BaseSimulator.run)`, `physics_simulators/src/physics_simulators/base_simulator.py:354 (BaseSimulator.run)`, `physics_simulators/src/physics_simulators/base_simulator.py:429 (BaseSimulator.reset)` (+2 more)
- Test references: `test/physics_simulators_test/test_base_simulator.py:103 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:124 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:212 (TestBaseSimulator.test_run_with_multiple_constraints_simulator)`

#### `BaseSimulator.current_simulation_time`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L575-L576`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L575-L576) (2 LOC)

```python
@property
def current_simulation_time(self) -> float
```

**Explanation:** Read-only property returning the tracked `_current_simulation_time` in seconds on `BaseSimulator`. Concrete backends override this property—for example `MujocoSimulator.current_simulation_time` reads `self._mj_data.time` directly—so `run()`, `should_stop()`, and `pause_callback()` stay synchronized with engine time.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 7)
- Overridden by: `physics_simulators.mujoco_simulator.MujocoSimulator.current_simulation_time`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:342 (BaseSimulator.run)`, `physics_simulators/src/physics_simulators/base_simulator.py:453 (BaseSimulator.should_stop)`, `physics_simulators/src/physics_simulators/base_simulator.py:510 (BaseSimulator.pause_callback)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:96 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:118 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:159 (TestBaseSimulator.test_step_simulator)`, `test/physics_simulators_test/test_base_simulator.py:157 (TestBaseSimulator.test_step_simulator)`, `test/physics_simulators_test/test_base_simulator.py:156 (TestBaseSimulator.test_step_simulator)` (+2 more)

#### `BaseSimulator.current_number_of_steps`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L579-L580`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L579-L580) (2 LOC)

```python
@property
def current_number_of_steps(self) -> int
```

**Explanation:** Read-only property returning `_current_number_of_steps`, the integer count of physics integration steps executed since the last `start()` or `reset()`. Checked in `should_stop()` against `SimulatorConstraints.max_number_of_steps`.

**Returns:** `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:461 (BaseSimulator.should_stop)`
- Test references: `test/physics_simulators_test/test_base_simulator.py:89 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:113 (TestBaseSimulator._run_with_constraints)`, `test/physics_simulators_test/test_base_simulator.py:154 (TestBaseSimulator.test_step_simulator)`, `test/physics_simulators_test/test_base_simulator.py:176 (TestBaseSimulator.test_reset_simulator)`, `test/physics_simulators_test/test_base_simulator.py:198 (TestBaseSimulator.test_run_with_multiple_constraints_simulator)` (+2 more)

#### `BaseSimulator.renderer`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L583-L584`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L583-L584) (2 LOC)

```python
@property
def renderer(self) -> SimulatorRenderer
```

**Explanation:** Read-only property returning `_renderer`, the `SimulatorRenderer` (or MuJoCo passive viewer handle in `MujocoSimulator`) managing visual output. Accessed by `start()`, `run()`, `stop()`, `render()`, `should_stop_callback()`, and `SimulatorCallback.__call__()` to check liveness, synchronize frames, and close the window.

**Returns:** `SimulatorRenderer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 1, tests: 2)
- Overridden by: `physics_simulators.mujoco_simulator.MujocoSimulator.renderer`
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:308 (BaseSimulator.start)`, `physics_simulators/src/physics_simulators/base_simulator.py:306 (BaseSimulator.start)`, `physics_simulators/src/physics_simulators/base_simulator.py:302 (BaseSimulator.start)`, `physics_simulators/src/physics_simulators/base_simulator.py:322 (BaseSimulator.start.render)`, `physics_simulators/src/physics_simulators/base_simulator.py:321 (BaseSimulator.start.render)`, `physics_simulators/src/physics_simulators/base_simulator.py:320 (BaseSimulator.start.render)` (+7 more)
- Test references: `test/physics_simulators_test/test_base_simulator.py:55 (TestBaseSimulator._start_and_stop_simulator)`, `test/physics_simulators_test/test_base_simulator.py:85 (TestBaseSimulator._run_with_constraints)`

#### `BaseSimulator.add_callback`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L587-L603`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L587-L603) (17 LOC)

```python
@classmethod
def add_callback(cls, callback: Callable | SimulatorCallback, callbacks: list[SimulatorCallback])
```

**Explanation:** Validates and appends a callback to the supplied `callbacks` list (`class_level_callbacks` or `instance_level_callbacks`). Plain callables are wrapped in `SimulatorCallback`; non-callables raise `TypeError`, and duplicate callback names already present in `callbacks` raise `AttributeError`. Logs an info message upon successful registration and serves as the shared backend for `add_instance_callback`, `add_class_callback`, and `@simulator_callback`.

**Parameters:**
- `callback`: `Callable | SimulatorCallback`
- `callbacks`: `list[SimulatorCallback]`

**Implementation Details:**
- Key calls: `cls.log_info`, `callbacks.append`, `AttributeError`, `isinstance`, `SimulatorCallback`, `TypeError`, `type`
- Raises: `AttributeError`; `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:606 (BaseSimulator.add_instance_callback)`, `physics_simulators/src/physics_simulators/base_simulator.py:610 (BaseSimulator.add_class_callback)`

#### `BaseSimulator.add_instance_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L605-L606`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L605-L606) (2 LOC)

```python
def add_instance_callback(self, callback: Callable | SimulatorCallback)
```

**Explanation:** Registers a `Callable` or `SimulatorCallback` on this specific simulator instance by forwarding to `self.add_callback(callback, self.instance_level_callbacks)`. Invoked in `BaseSimulator.__post_init__` for every callback passed into `_callbacks` at construction time.

**Parameters:**
- `callback`: `Callable | SimulatorCallback`

**Implementation Details:**
- Key calls: `self.add_callback`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:269 (BaseSimulator.__post_init__)`

#### `BaseSimulator.add_class_callback`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L609-L610`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L609-L610) (2 LOC)

```python
@classmethod
def add_class_callback(cls, callback: Callable | SimulatorCallback)
```

**Explanation:** Registers a `Callable` or `SimulatorCallback` onto `cls.class_level_callbacks` by delegating to `cls.add_callback(callback, cls.class_level_callbacks)`. Note that `class_level_callbacks` is a shared `ClassVar` list on `BaseSimulator`, so callbacks registered via `@BaseSimulator.simulator_callback` accumulate there.

**Parameters:**
- `callback`: `Callable | SimulatorCallback`

**Implementation Details:**
- Key calls: `cls.add_callback`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/base_simulator.py:614 (BaseSimulator.simulator_callback)`

#### `BaseSimulator.simulator_callback`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`physics_simulators/src/physics_simulators/base_simulator.py:L613-L615`](../../../../../physics_simulators/src/physics_simulators/base_simulator.py#L613-L615) (3 LOC)

```python
@classmethod
def simulator_callback(cls, callback)
```

**Explanation:** Classmethod decorator used throughout `MujocoSimulator` (38 methods) to register a simulator method onto `cls.class_level_callbacks` via `cls.add_class_callback(callback)` while returning the original unwrapped function object. Because the original function is returned untouched, direct method calls (e.g., `sim.add_entity(...)`) bypass `SimulatorCallback.__call__`, whereas dispatching through `sim.callbacks[name](...)` invokes the `SimulatorCallback` wrapper (which validates return type and optionally calls `renderer.sync()`).

**Parameters:**
- `callback`

**Implementation Details:**
- Key calls: `cls.add_class_callback`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within physics_simulators (38 sites) (cross-pkg: 0, intra-pkg: 38, dynamic: 0, tests: 0)
- Intra-package callers: `physics_simulators/src/physics_simulators/mujoco_simulator.py:246 (MujocoSimulator.get_all_body_names)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:262 (MujocoSimulator.get_body)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:285 (MujocoSimulator.get_body_position)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:307 (MujocoSimulator.get_body_quaternion)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:329 (MujocoSimulator.get_bodies_positions)`, `physics_simulators/src/physics_simulators/mujoco_simulator.py:353 (MujocoSimulator.get_bodies_quaternions)` (+32 more)
