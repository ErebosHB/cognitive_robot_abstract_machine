[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.input_synchronization`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py) (278 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 10 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Implements ROS 2 input synchronizers (`TopicInputSynchronizer`, `JointStateInputSynchronizer`, `LatestJointStateSynchronizer`, `PendingJointStateSynchronizer`, `TfFrameSynchronizer`) and joint-position sources that stream live joint states and TF frames into `World`.

## Contents

- **Classes:** [`TopicInputSynchronizer`](#class-topicinputsynchronizer) (3 methods), [`JointStateInputSynchronizer`](#class-jointstateinputsynchronizer) (3 methods), [`PendingJointStateSynchronizer`](#class-pendingjointstatesynchronizer) (1 methods), [`LatestJointStateSynchronizer`](#class-latestjointstatesynchronizer) (1 methods), [`SubscribedJointPositionSource`](#class-subscribedjointpositionsource) (1 methods), [`PendingJointPositionSource`](#class-pendingjointpositionsource) (1 methods), [`LatestJointPositionSource`](#class-latestjointpositionsource) (0 methods), [`OdometrySynchronizer`](#class-odometrysynchronizer) (1 methods), [`SubscribedBasePoseSource`](#class-subscribedbaseposesource) (0 methods), [`TfFrameSynchronizer`](#class-tfframesynchronizer) (3 methods)

## Classes

### Class `TopicInputSynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L37-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L37-L61) | **Bases:** `LatestMessageSubscriber[MessageType]`, `InputSynchronizer`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Applies the latest message of a topic on demand.

#### `TopicInputSynchronizer.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L44-L49`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L44-L49) (6 LOC)

```python
def apply(self) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.input_synchronization.InputSynchronizer.apply`):** Write the most recent input into the world state.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `bool` — Whether anything was written.

**Implementation Details:**
- Key calls: `self.apply_message`, `self.take_message`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.input_synchronization.InputSynchronizer.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 13)
- Overrides: `semantic_digital_twin.input_synchronization.InputSynchronizer.apply`
- Test references: `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:305 (test_pending_joint_state_synchronizer_writes_a_message_once)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:307 (test_pending_joint_state_synchronizer_writes_a_message_once)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:319 (test_latest_joint_state_synchronizer_rewrites_its_message_every_cycle)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:321 (test_latest_joint_state_synchronizer_rewrites_its_message_every_cycle)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:337 (test_a_mimic_joint_reported_with_its_driving_joint_leaves_it_where_reported)` (+8 more)

#### `TopicInputSynchronizer.take_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L51-L55`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L51-L55) (5 LOC)

```python
def take_message(self) -> MessageType | None
```

**Explanation:** The message to write in this cycle, or `None` when there is nothing to write.

**Returns:** `MessageType | None` — Returns `self.latest_message`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.input_synchronization.JointStateInputSynchronizer.take_message`, `semantic_digital_twin.adapters.ros.input_synchronization.PendingJointStateSynchronizer.take_message`, `semantic_digital_twin.adapters.ros.input_synchronization.LatestJointStateSynchronizer.take_message`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:45 (TopicInputSynchronizer.apply)`

#### `TopicInputSynchronizer.apply_message`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L58-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L58-L61) (4 LOC)

```python
@abstractmethod
def apply_message(self, message: MessageType) -> None
```

**Explanation:** Write the message into the world state.

**Parameters:**
- `message`: `MessageType`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.adapters.ros.input_synchronization.JointStateInputSynchronizer.apply_message`, `semantic_digital_twin.adapters.ros.input_synchronization.OdometrySynchronizer.apply_message`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:48 (TopicInputSynchronizer.apply)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2458 (DelayedApplyWorldSynchronizer.apply_message)`

### Class `JointStateInputSynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L68-L104`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L68-L104) | **Bases:** `TopicInputSynchronizer[JointState]`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Writes the positions of a joint state message into the world state.

A message reports the position of each joint, with the joint's multiplier and offset
applied, so a mimic joint reported next to the joint it mimics leaves both where the
message put them.

#### `JointStateInputSynchronizer.apply_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L77-L86`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L77-L86) (10 LOC)

```python
def apply_message(self, message: JointState) -> None
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.apply_message`):** Write the message into the world state.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `message`: `JointState`

**Returns:** `None`

**Implementation Details:**
- Key calls: `zip`, `self.world.get_connection_by_name`, `self.writes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.apply_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.apply_message`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2458 (DelayedApplyWorldSynchronizer.apply_message)`

#### `JointStateInputSynchronizer.writes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L88-L95`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L88-L95) (8 LOC)

```python
def writes(self, connection: ActiveConnection1DOF) -> bool
```

**Explanation:** Whether the position this synchronizer received for a connection is its to
write.

**Parameters:**
- `connection`: `ActiveConnection1DOF` — The connection the message reports a position for.

**Returns:** `bool` — Returns `True`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.input_synchronization.SubscribedJointPositionSource.writes`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:82 (JointStateInputSynchronizer.apply_message)`

#### `JointStateInputSynchronizer.take_message`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L98-L104`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L98-L104) (7 LOC)

```python
@abstractmethod
def take_message(self) -> JointState | None
```

**Explanation:** The message to write in this cycle, or `None` when there is nothing to write.

Each joint state synchronizer decides here whether writing a message consumes
it.

**Returns:** `JointState | None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.take_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.take_message`
- Overridden by: `semantic_digital_twin.adapters.ros.input_synchronization.PendingJointStateSynchronizer.take_message`, `semantic_digital_twin.adapters.ros.input_synchronization.LatestJointStateSynchronizer.take_message`

### Class `PendingJointStateSynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L108-L119`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L108-L119) | **Bases:** `JointStateInputSynchronizer` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 13 test

Writes every joint state message exactly once, leaving nothing pending.

Reports that it wrote nothing in cycles without a new message, so that the world
state is not announced for positions the observers already know.

#### `PendingJointStateSynchronizer.take_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L116-L119`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L116-L119) (4 LOC)

```python
def take_message(self) -> JointState | None
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.input_synchronization.JointStateInputSynchronizer.take_message`):** The message to write in this cycle, or `None` when there is nothing to write.

Each joint state synchronizer decides here whether writing a message consumes
it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `JointState | None` — Returns `message`.

**Implementation Details:**
- Mutates state: `self.latest_message`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.take_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.input_synchronization.JointStateInputSynchronizer.take_message`, `semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.take_message`

### Class `LatestJointStateSynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L123-L133`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L123-L133) | **Bases:** `JointStateInputSynchronizer` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 4 test

Writes the most recent joint state message in every cycle, however old it is.

Keeps the world state on the last measurement of the robot even when the cycle
itself moved the state away from it, as a control cycle does when it integrates the
commanded velocities.

#### `LatestJointStateSynchronizer.take_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L132-L133`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L132-L133) (2 LOC)

```python
def take_message(self) -> JointState | None
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.input_synchronization.JointStateInputSynchronizer.take_message`):** The message to write in this cycle, or `None` when there is nothing to write.

Each joint state synchronizer decides here whether writing a message consumes
it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `JointState | None` — Returns `self.latest_message`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.take_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.input_synchronization.JointStateInputSynchronizer.take_message`, `semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.take_message`

### Class `SubscribedJointPositionSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L137-L154`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L137-L154) | **Bases:** `JointStateInputSynchronizer`, `JointPositionSource`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

The joint positions one robot part reports on a ROS 2 topic.

A robot publishes all of its joints on one topic, so this source writes only the
connections of the part it is attached to and leaves the rest of the robot to
whatever reads it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connections` | `list[ActiveConnection1DOF]` | `field(kw_only=True)` | The connections of the part this source is attached to. |

#### `SubscribedJointPositionSource.writes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L153-L154`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L153-L154) (2 LOC)

```python
def writes(self, connection: ActiveConnection1DOF) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.input_synchronization.JointStateInputSynchronizer.writes`):** Whether the position this synchronizer received for a connection is its to
write.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `connection`: `ActiveConnection1DOF` — The connection the message reports a position for.

**Returns:** `bool` — Returns `connection in self.connections`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.input_synchronization.JointStateInputSynchronizer.writes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.input_synchronization.JointStateInputSynchronizer.writes`

### Class `PendingJointPositionSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L158-L171`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L158-L171) | **Bases:** `SubscribedJointPositionSource`, `PendingJointStateSynchronizer` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 14 test

The joint positions of one robot part, written once per message the robot publishes.

#### `PendingJointPositionSource.rewriting_every_cycle`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L165-L171`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L165-L171) (7 LOC)

```python
def rewriting_every_cycle(self) -> LatestJointPositionSource
```

**Explanation (Inherited from `semantic_digital_twin.input_synchronization.InputSynchronizer.rewriting_every_cycle`):** Defaults to this input, which already writes whatever it holds whenever it is
applied.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `LatestJointPositionSource` — An input that writes what it last read in every cycle, for a loop that moves the world state away from it between cycles.

**Implementation Details:**
- Key calls: `LatestJointPositionSource`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.input_synchronization.InputSynchronizer.rewriting_every_cycle) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.input_synchronization.InputSynchronizer.rewriting_every_cycle`
- Test references: `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:403 (test_a_part_source_hands_out_a_rewriting_reader_of_the_same_topic)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:499 (test_a_rewriting_reader_shares_the_subscription_of_its_source)`

### Class `LatestJointPositionSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L175-L181`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L175-L181) | **Bases:** `SubscribedJointPositionSource`, `LatestJointStateSynchronizer` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 7 test

The joint positions of one robot part, written again in every cycle however old the
last message is.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OdometrySynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L188-L208`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L188-L208) | **Bases:** `TopicInputSynchronizer[Odometry]` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 5 test

Writes the pose of an odometry message into a drive connection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection` | `Union[OmniDrive, DifferentialDrive]` | `field(kw_only=True)` | The drive connection whose origin follows the odometry. |

#### `OdometrySynchronizer.apply_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L198-L208`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L198-L208) (11 LOC)

```python
def apply_message(self, message: Odometry) -> None
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.apply_message`):** Write the message into the world state.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `message`: `Odometry`

**Returns:** `None`

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_xyz_quaternion`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.apply_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.adapters.ros.input_synchronization.TopicInputSynchronizer.apply_message`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2458 (DelayedApplyWorldSynchronizer.apply_message)`

### Class `SubscribedBasePoseSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L212-L215`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L212-L215) | **Bases:** `OdometrySynchronizer`, `BasePoseSource` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 10 test

The pose a real mobile base reports as odometry on a ROS 2 topic.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TfFrameSynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L219-L278`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L219-L278) | **Bases:** `InputSynchronizer`, `HasROS2Node` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 7 test

Writes tf transforms into 6 degree of freedom connections.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection_to_frames` | `dict[Connection6DoF, tuple[str, str]]` | `field(init=False, default_factory=dict)` | Maps each tracked connection to its tf parent and child frame. |
| `tf_wrapper` | `TFWrapper` | `field(init=False)` | Provides the tf lookups. |

#### `TfFrameSynchronizer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L236-L237`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L236-L237) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes a `TFWrapper` bound to `self.node` during `TfFrameSynchronizer` construction so tracked `Connection6DoF` joints can query ROS TF2 transforms.

**Implementation Details:**
- Mutates state: `self.tf_wrapper`
- Key calls: `TFWrapper`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TfFrameSynchronizer.track`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L239-L257`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L239-L257) (19 LOC)

```python
def track(self, connection: Connection6DoF, tf_parent_frame: str, tf_child_frame: str) -> None
```

**Explanation:** Registers a `Connection6DoF` to track the live ROS TF2 transform between `tf_parent_frame` and `tf_child_frame`. It raises `AlreadyTrackedByTfFrameError` if `connection` is already registered and `ConnectionCannotBeTrackedByTfFrameError` if `connection` is not a `Connection6DoF`.

**Contract (Docstring):** Make the origin of `connection` follow the transform between the two frames.

**Parameters:**
- `connection`: `Connection6DoF`
- `tf_parent_frame`: `str`
- `tf_child_frame`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `ConnectionCannotBeTrackedByTfFrameError`, `AlreadyTrackedByTfFrameError`, `str`
- Raises: `AlreadyTrackedByTfFrameError` (If the connection is already tracked.); `ConnectionCannotBeTrackedByTfFrameError` (If the connection has not exactly 6 degrees of freedom.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 4)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:206 (ClosedLoopRobotInterfaceConfig.sync_6dof_joint_with_tf_frame)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:697 (test_apply_writes_the_looked_up_transform_into_the_connection)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:733 (test_tracking_a_connection_twice_is_rejected)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:736 (test_tracking_a_connection_twice_is_rejected)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:754 (test_tracking_a_connection_without_six_degrees_of_freedom_is_rejected)`

#### `TfFrameSynchronizer.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:L259-L278`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py#L259-L278) (20 LOC)

```python
def apply(self) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.input_synchronization.InputSynchronizer.apply`):** Write the most recent input into the world state.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `bool` — Whether anything was written.

**Implementation Details:**
- Key calls: `bool`, `self.connection_to_frames.items`, `self.tf_wrapper.lookup_pose`, `HomogeneousTransformationMatrix.from_xyz_quaternion`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.input_synchronization.InputSynchronizer.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.input_synchronization.InputSynchronizer.apply`
- Test references: `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:521 (test_a_reader_consuming_a_message_leaves_it_to_the_other_readers)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:699 (test_apply_writes_the_looked_up_transform_into_the_connection)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:721 (test_apply_writes_nothing_without_a_tracked_connection)`
