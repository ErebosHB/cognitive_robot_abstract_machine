[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.input_synchronization`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py) (166 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 10 total functions/methods (9 active, 0 test-only, 1 unreferenced)

## Overview

Defines `InputSynchronizer` and `WorldStateInputs` to aggregate hardware/simulation input sources from robots or individual robot parts, write incoming state updates into `WorldState`, and conditionally announce state changes so forward kinematics and world observers refresh without redundant announcements.

## Contents

- **Classes:** [`InputSynchronizer`](#class-inputsynchronizer) (3 methods), [`WorldStateInputs`](#class-worldstateinputs) (7 methods)

## Classes

### Class `InputSynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L19-L54`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L19-L54) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 12 prod, 19 test

Writes an external source of truth, e.g. a robot's joint states, into the world
state.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world whose state is kept in sync with the external source. |

#### `InputSynchronizer.apply`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L31-L36`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L31-L36) (6 LOC)

```python
@abstractmethod
def apply(self) -> bool
```

**Explanation:** Write the most recent input into the world state.

**Returns:** `bool` — Whether anything was written.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overridden by: `semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.apply`, `semantic_digital_twin.adapters.ros.input_synchronization.TfFrameSynchronizer.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:132 (WorldStateInputs.apply_inputs)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:509 (CycleWatchingLateClientDisconnector.apply)`, `test/giskardpy_test/test_ros2_stuff/test_state_updates.py:168 (test_the_client_sees_a_node_run_before_the_goal_ends)`, `test/giskardpy_test/test_ros2_stuff/test_state_updates.py:213 (test_the_client_follows_a_child_it_chose_once_giskard_runs_it)`

#### `InputSynchronizer.rewriting_every_cycle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L38-L46`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L38-L46) (9 LOC)

```python
def rewriting_every_cycle(self) -> InputSynchronizer
```

**Explanation:** Defaults to this input, which already writes whatever it holds whenever it is
applied.

**Returns:** `InputSynchronizer` — An input that writes what it last read in every cycle, for a loop that moves the world state away from it between cycles.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `semantic_digital_twin.adapters.ros.input_synchronization.PendingJointPositionSource.rewriting_every_cycle`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:121 (WorldStateInputs.add_input)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:438 (test_an_input_that_already_rewrites_hands_out_itself)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:499 (test_a_rewriting_reader_shares_the_subscription_of_its_source)`

#### `InputSynchronizer.close`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L48-L54`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L48-L54) (7 LOC)

```python
def close(self) -> None
```

**Explanation:** Release the resources used to receive inputs.

Does nothing by default, as an input that receives nothing holds none.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `WorldStateInputs`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L58-L166`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L58-L166) | **Decorators:** `@dataclass` | **Class references:** 9 prod, 22 test

All inputs that one loop applies before it computes anything.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world whose state is written and whose observers are notified. |
| `synchronizers` | `list[InputSynchronizer]` | `field(default_factory=list)` | The inputs, applied in the order they were added. |
| `reapplies_inputs` | `bool` | `False` | Whether this loop needs its inputs written again in every cycle, as a loop does that moves the world state away from what it last read. |
| `added_inputs` | `list[InputSynchronizer]` | `field(default_factory=list, init=False)` | The inputs added to this loop, as they were handed to it rather than as they are applied. |

#### `WorldStateInputs.add_robot_inputs`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L85-L95`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L85-L95) (11 LOC)

```python
def add_robot_inputs(self, robot: AbstractRobot) -> None
```

**Explanation:** Iterates over `robot.get_input_synchronizers()` and registers each synchronizer via `self.add_input(synchronizer)`, automatically skipping robot parts that read directly from the world.

**Contract (Docstring):** Apply everything the parts of a robot are read from in this loop from now on.

Parts that are read from the world they stand in need nothing applied and are
therefore left out.

**Parameters:**
- `robot`: `AbstractRobot` — The robot whose inputs are added.

**Returns:** `None`

**Implementation Details:**
- Key calls: `robot.get_input_synchronizers`, `self.add_input`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:217 (ClosedLoopRobotInterfaceConfig.sync_robot_parts)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:218 (ClosedLoopRobotInterfaceConfig.sync_robot_parts)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:313 (test_a_loop_applies_every_source_a_robots_parts_are_read_from)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:322 (test_a_loop_reapplying_its_inputs_applies_a_rewriting_source)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:331 (test_a_loop_given_a_simulated_robot_applies_nothing)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:92 (test_a_robot_read_by_both_loops_subscribes_to_its_joint_states_once)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:93 (test_a_robot_read_by_both_loops_subscribes_to_its_joint_states_once)`

#### `WorldStateInputs.add_robot_part_input`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L97-L108`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L97-L108) (12 LOC)

```python
def add_robot_part_input(self, robot_part: HasInputSource) -> None
```

**Explanation:** Registers a single `robot_part.source` via `self.add_input` if it is an `InputSynchronizer`, returning early without action when the part reads directly from the world.

**Contract (Docstring):** Apply what one part of a robot is read from in this loop from now on.

A part that is read from the world it stands in needs nothing applied and is
therefore left out.

**Parameters:**
- `robot_part`: `HasInputSource` — The part whose input is added.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_input`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:226 (ClosedLoopRobotInterfaceConfig.sync_robot_part)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:227 (ClosedLoopRobotInterfaceConfig.sync_robot_part)`

#### `WorldStateInputs.add_input`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L110-L122`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L110-L122) (13 LOC)

```python
def add_input(self, synchronizer: InputSynchronizer) -> None
```

**Explanation:** Apply the given input in this loop from now on, in the way this loop needs it.

**Parameters:**
- `synchronizer`: `InputSynchronizer` — The input to add.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.synchronizers.append`, `synchronizer.rewriting_every_cycle`, `self.added_inputs.append`, `any`, `InputAlreadyAddedError`
- Raises: `InputAlreadyAddedError` (If the input was already added to this loop.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:95 (WorldStateInputs.add_robot_inputs)`, `semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:108 (WorldStateInputs.add_robot_part_input)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_giskard_shutdown.py:41 (InterruptedWhileIdleInterface.connect)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:342 (test_a_loop_takes_an_input_only_once)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:345 (test_a_loop_takes_an_input_only_once)`

#### `WorldStateInputs.apply_inputs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L124-L133`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L124-L133) (10 LOC)

```python
def apply_inputs(self) -> bool
```

**Explanation:** Write all inputs into the world state, in the order they were added.

**Returns:** `bool` — Whether any of them wrote something.

**Implementation Details:**
- Key calls: `synchronizer.apply`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:142 (WorldStateInputs.synchronize)`, `semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:154 (WorldStateInputs.synchronize_and_announce)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:557 (test_closed_loop_does_not_rewrite_a_joint_state_it_already_wrote)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:559 (test_closed_loop_does_not_rewrite_a_joint_state_it_already_wrote)`

#### `WorldStateInputs.synchronize`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L135-L144`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L135-L144) (10 LOC)

```python
def synchronize(self) -> None
```

**Explanation:** Calls `self.apply_inputs()` to write buffered sensor/joint inputs into `WorldState` and invokes `self.announce_state()` only if at least one input actually wrote new data, avoiding unnecessary FK recomputation and observer notifications.

**Contract (Docstring):** Write all inputs into the world state and announce the change.

Nothing is announced when no input wrote, because announcing recomputes the
forward kinematics and reaches every observer of the world.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.announce_state`, `self.apply_inputs`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 4, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:102 (ControlLoop.run_cycle)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1337 (TestStateChangeAnnouncement.test_nothing_is_announced_when_no_input_wrote)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1348 (TestStateChangeAnnouncement.test_the_change_is_announced_when_an_input_wrote)`

#### `WorldStateInputs.synchronize_and_announce`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L146-L155`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L146-L155) (10 LOC)

```python
def synchronize_and_announce(self) -> None
```

**Explanation:** Applies all registered inputs via `self.apply_inputs()` and unconditionally calls `self.announce_state()` so downstream world observers stay fresh even when no input produced a change.

**Contract (Docstring):** Write all inputs into the world state and announce the state even if no input
wrote.

Use this where nothing else announces, so that the observers of the world do not
go stale.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.announce_state`, `self.apply_inputs`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:225 (MotionServer.run_idle_cycle)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1363 (TestStateChangeAnnouncement.test_the_state_is_announced_on_request_even_when_no_input_wrote)`

#### `WorldStateInputs.announce_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L157-L166`](../../../../../semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py#L157-L166) (10 LOC)

```python
def announce_state(self) -> None
```

**Explanation:** Hand the current world state to the observers of the world.

Nothing is announced while the world model is being modified, because the
observers would see an inconsistent model.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.world.notify_state_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:144 (WorldStateInputs.synchronize)`, `semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:155 (WorldStateInputs.synchronize_and_announce)`
