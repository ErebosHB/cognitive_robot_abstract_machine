[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.joint_state`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py) (200 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 13 total functions/methods (11 active, 1 test-only, 1 unreferenced)

## Overview

Implements `JointState`, a mapping between `ActiveConnection1DOF` connections and target float positions (tagged with `JointStateType` and `PrefixedName`) with factories from string dicts and connection mappings, lookup via `target_value`, and serialization support.

## Contents

- **Classes:** [`JointState`](#class-jointstate) (13 methods)

## Classes

### Class `JointState`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L30-L195`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L30-L195) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 50 test

Represents a specific joint state by mapping a set of connections to target values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connections` | `list[ActiveConnection1DOF]` | `field(default_factory=list)` | All connections in this state. |
| `target_values` | `list[float]` | `field(default_factory=list)` | All target values in this state, order has to correspond to the order of connections. |
| `state_type` | `JointStateType \| None` | `field(default=None)` | A type to better describe this state. |
| `name` | `PrefixedName` | `field(default=PrefixedName('JointState'))` | A Name for this JointState. |
| `_robot` | `AbstractRobot` | `field(init=False, default=None)` |  |

#### `JointState.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L58-L59`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L58-L59) (2 LOC)

```python
def __len__(self)
```

**Explanation:** Returns the number of 1-DOF connections (`len(self.connections)`) specified in this `JointState`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `JointState.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L61-L67`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L61-L67) (7 LOC)

```python
def __hash__(self)
```

**Explanation:** Returns the hash of the joint state, which is based on the joint state name.

This allows for proper comparison and storage in sets or dictionaries.

**Returns:** Returns `hash((self.connections, self.target_values))`.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `JointState.assign_to_robot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L69-L82`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L69-L82) (14 LOC)

```python
def assign_to_robot(self, robot: AbstractRobot)
```

**Explanation:** Assigns the joint state to the given robot.

This method ensures that the joint state is only assigned to one robot at a
time, and raises an error if it is already assigned to another robot.

**Parameters:**
- `robot`: `AbstractRobot`

**Implementation Details:**
- Mutates state: `self._robot`
- Key calls: `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:324 (AbstractRobotPart.add_joint_state)`

#### `JointState.items`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L84-L85`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L84-L85) (2 LOC)

```python
def items(self)
```

**Explanation:** Returns a `zip` iterator pairing each `ActiveConnection1DOF` in `self.connections` with its corresponding float target in `self.target_values`.

**Implementation Details:**
- Key calls: `zip`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:57 (JointPositionList.build_artifacts)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:94 (JointState.target_value)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:122 (JointState.apply_to)`, `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:274 (GriplinkFlexConfiguration._build_joint_state)`, `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:278 (GriplinkFlexConfiguration._build_joint_state)`

#### `JointState.target_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L87-L97`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L87-L97) (11 LOC)

```python
def target_value(self, connection: ActiveConnection1DOF) -> float
```

**Explanation:** Searches `self.items()` for `connection` and returns its target position float, raising `ConnectionNotInJointStateError` if `connection` is absent from the state.

**Parameters:**
- `connection`: `ActiveConnection1DOF` — One of `connections`.

**Returns:** `float` — The position this state brings `connection` to, in its own units.

**Implementation Details:**
- Key calls: `ConnectionNotInJointStateError`, `self.items`
- Raises: `ConnectionNotInJointStateError` (If this state sets no target value for `connection`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:116 (RobotiqGripperActionServerTask.create_gripper_goal)`
- Test references: `test/coraplex_test/test_plan/test_robotiq_grippers.py:77 (test_a_real_robot_moves_its_gripper_through_the_parallel_gripper_command_server)`, `test/coraplex_test/test_plan/test_robotiq_grippers.py:155 (test_a_real_robot_opens_and_shuts_its_gripper_on_a_grasp_through_the_parallel_gripper_command_server)`, `test/giskardpy_test/test_ros2_stuff/test_robotiqgripper_actionserver.py:141 (test_a_configuration_is_reached_through_the_parallel_gripper_command_server_of_its_gripper)`, `test/semantic_digital_twin_test/test_datastructures/test_joint_state.py:54 (test_a_joint_state_gives_the_target_value_of_each_of_its_connections)`, `test/semantic_digital_twin_test/test_datastructures/test_joint_state.py:53 (test_a_joint_state_gives_the_target_value_of_each_of_its_connections)` (+1 more)

#### `JointState.is_achieved`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L99-L113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L99-L113) (15 LOC)

```python
def is_achieved(self) -> bool
```

**Explanation:** Checks if the defined joint state is achieved.

**Returns:** `bool` — True if all connections are in the specified target value, False otherwise

**Implementation Details:**
- Key calls: `all`, `np.allclose`, `zip`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/coraplex_test/test_plan/test_plan_statechart.py:96 (RecordingLocationInFrontOfTheRobot.candidates)`, `test/coraplex_test/test_plan/test_plan_statechart.py:145 (test_an_underspecified_action_is_grounded_against_the_world_the_steps_before_left)`, `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:386 (test_daisy_arm_reaches_its_park_state)`

#### `JointState.apply_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L115-L123`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L115-L123) (9 LOC)

```python
def apply_to(self, world: World) -> None
```

**Explanation:** Write the target values of this joint state into the world.

The whole state is announced as a single change.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.batch_state_changes`, `self.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 63)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:449 (HasTwoFingers.separation_at)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:332 (setup_multi_robot_apartment)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:444 (physically_simulated_block_context)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:666 (tracy_turning_its_tool)`, `test/coraplex_test/test_tracy_montessori_demo.py:60 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/cramph_test/test_statechart/test_reported_node_states.py:154 (test_the_reported_states_reach_the_nodes_of_the_copy)` (+58 more)

#### `JointState.from_str_dict`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L126-L128`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L126-L128) (3 LOC)

```python
@classmethod
def from_str_dict(cls, mapping: dict[str, float], world: World)
```

**Explanation:** Classmethod factory that resolves each joint name in `mapping` to a connection via `world.get_connection_by_name` and constructs a `JointState` with the corresponding target float values.

**Parameters:**
- `mapping`: `dict[str, float]`
- `world`: `World`

**Implementation Details:**
- Key calls: `cls`, `list`, `mapping.values`, `world.get_connection_by_name`, `mapping.keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 47)
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/scenarios.py:552 (KitchenPointingScenario.build_motion_statechart)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py:39 (main)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:666 (tracy_turning_its_tool)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:704 (TestCartesianPositionTrajectory.test_cartesian_position_trajectory_spiral_pr2)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:942 (TestCartesianTasks.test_long_goal)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1056 (TestCartesianTasks.test_cart_goal_orientation_singularity)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1110 (TestCartesianTasks.test_cart_goal_left_right_chain)` (+42 more)

#### `JointState.from_mapping`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L131-L142`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L131-L142) (12 LOC)

```python
@classmethod
def from_mapping(cls, mapping: dict[ActiveConnection1DOF, float], state_type: JointStateType=None, name: PrefixedName=PrefixedName('JointState'))
```

**Explanation:** Classmethod factory that builds a `JointState` from a `dict[ActiveConnection1DOF, float]` mapping along with optional `state_type` and `name` (defaulting to `PrefixedName("JointState")`). Heavily used across robot definitions to declare named joint presets.

**Parameters:**
- `mapping`: `dict[ActiveConnection1DOF, float]`
- `state_type`: `JointStateType` = `None`
- `name`: `PrefixedName` = `PrefixedName('JointState')`

**Implementation Details:**
- Key calls: `cls`, `list`, `mapping.keys`, `mapping.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (87 sites) (cross-pkg: 0, intra-pkg: 87, dynamic: 3, tests: 53)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:329 (Armar7LeftGripper.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:335 (Armar7LeftGripper.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:382 (Armar7RightGripper.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:388 (Armar7RightGripper.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:425 (Armar7LeftArm.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:453 (Armar7RightArm.setup_joint_states)` (+81 more)
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:337 (test_a_task_stalled_by_another_driving_its_joint_is_blamed_on_it)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:340 (test_a_task_stalled_by_another_driving_its_joint_is_blamed_on_it)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:373 (test_tasks_on_different_joints_at_once_are_not_in_conflict)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:372 (test_tasks_on_different_joints_at_once_are_not_in_conflict)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:408 (test_a_task_failed_by_a_condition_is_blamed_on_what_its_condition_read)` (+48 more)

#### `JointState.from_lists`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L145-L146`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L145-L146) (2 LOC)

```python
@classmethod
def from_lists(cls, connections: list[ActiveConnection1DOF], targets: list[float])
```

**Explanation:** Thin classmethod wrapper that forwards parallel `connections` and `targets` lists directly to `cls(connections, targets)`. Currently unreferenced in production and test code.

**Parameters:**
- `connections`: `list[ActiveConnection1DOF]`
- `targets`: `list[float]`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `JointState.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L148-L162`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L148-L162) (15 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:346 (test_connection_json_serialization_with_world)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:389 (test_screw_connection_json_serialization_with_world)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:467 (test_joint_state_resolves_the_connection_it_was_built_from)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:495 (test_a_spatial_type_survives_a_json_round_trip)`

#### `JointState._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L165-L181`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L165-L181) (17 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`, `tracker.get`, `zip`, `data.get`, `len`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `JointState.copy_for_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L183-L195`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py#L183-L195) (13 LOC)

```python
def copy_for_world(self, world: World)
```

**Explanation:** Creates a copy of this JointState for the given world.

This is necessary when copying a robot to another world, as the connections in
the new world will be different objects.

**Parameters:**
- `world`: `World`

**Returns:** Returns `JointState(connections=[c.copy_for_world(world) for c in self.connections], target_values=self.target_values.copy(), state_type=self.state_type, name=self.name)`.

**Implementation Details:**
- Key calls: `JointState`, `c.copy_for_world`, `self.target_values.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:287 (WorldEntityWithID.copy_for_world._resolve_item)`
