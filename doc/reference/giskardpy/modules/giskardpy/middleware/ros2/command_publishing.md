[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.command_publishing`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py) (599 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 15 classes, 0 top-level functions, 26 total functions/methods (23 active, 1 test-only, 2 unreferenced)

## Overview

Translates QP-computed velocities from `semantic_digital_twin.world.World` state arrays into ROS 2 hardware commands via `JointGroupVelocityCommandPublisher` (`Float64MultiArray` / `MultiDOFCommand`) and `DriveVelocityCommandPublisher` (`Twist` / `TwistStamped`). Supports cached DOF column indexing via `StateVelocityReader` (re-bound on world model version changes) and per-joint or linear/angular hardware deadband compensation through `MinimumVelocity` and `JointMinimumVelocities`.

> **Module docstring:** Publishes commanded velocities from the world state to the robot's hardware interfaces.

Throughout this module, *joint* refers to the real robot's hardware actuators and the
ROS topics/parameters used to command them, while *connection* refers to our internal
kinematic representation (`semantic_digital_twin.world_description.connections.ActiveConnection1DOF`
and related types). A connection is read from the world state and translated into a
velocity published to a joint.

## Contents

- **Classes:** [`MinimumVelocity`](#class-minimumvelocity) (2 methods), [`JointMinimumVelocity`](#class-jointminimumvelocity) (0 methods), [`JointMinimumVelocities`](#class-jointminimumvelocities) (3 methods), [`StateVelocityReader`](#class-statevelocityreader) (2 methods), [`JointVelocityCommand`](#class-jointvelocitycommand) (2 methods), [`CommandFormat`](#class-commandformat) (1 methods), [`GroupCommandFormat`](#class-groupcommandformat) (1 methods), [`Float64MultiArrayFormat`](#class-float64multiarrayformat) (1 methods), [`MultiDOFCommandFormat`](#class-multidofcommandformat) (1 methods), [`DriveCommandFormat`](#class-drivecommandformat) (1 methods), [`TwistFormat`](#class-twistformat) (1 methods), [`TwistStampedFormat`](#class-twiststampedformat) (1 methods), [`CommandPublisher`](#class-commandpublisher) (2 methods), [`JointGroupVelocityCommandPublisher`](#class-jointgroupvelocitycommandpublisher) (3 methods), [`DriveVelocityCommandPublisher`](#class-drivevelocitycommandpublisher) (5 methods)

## Classes

### Class `MinimumVelocity`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L38-L72`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L38-L72) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 13 test

Smallest velocity magnitude a hardware interface still reacts to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `magnitude` | `float` | `0.0` | Velocities below this magnitude are increased to it. `0.0` disables the minimum. |

#### `MinimumVelocity.enforce_on_vector`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L48-L59`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L48-L59) (12 LOC)

```python
def enforce_on_vector(self, *, velocities: list[float]) -> list[float]
```

**Explanation:** Scale a velocity vector up to `magnitude`, keeping its direction.

**Parameters:**
- `velocities`: `list[float]` — The velocity vector to scale.

**Returns:** `list[float]` — The scaled velocity vector.

**Implementation Details:**
- Key calls: `math.hypot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:574 (DriveVelocityCommandPublisher.publish)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:282 (test_zero_magnitude_disables_raising)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:288 (test_vector_below_minimum_is_scaled_to_the_minimum_norm)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:295 (test_vector_below_minimum_keeps_its_direction)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:303 (test_single_element_vector_matches_the_scalar_case)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:309 (test_vector_above_minimum_is_unchanged)` (+1 more)

#### `MinimumVelocity.enforce_on_scalar`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L61-L72`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L61-L72) (12 LOC)

```python
def enforce_on_scalar(self, *, velocity: float) -> float
```

**Explanation:** Increase a single velocity to `magnitude`, keeping its sign.

**Parameters:**
- `velocity`: `float` — The velocity to increase.

**Returns:** `float` — The velocity, raised to the minimum magnitude if necessary.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:233 (JointVelocityCommand.from_state_velocity)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:580 (DriveVelocityCommandPublisher.publish)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:264 (test_scalar_below_minimum_keeps_its_sign)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:265 (test_scalar_below_minimum_keeps_its_sign)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:269 (test_scalar_at_zero_stays_zero)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:275 (test_scalar_above_minimum_is_unchanged)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:281 (test_zero_magnitude_disables_raising)` (+1 more)

### Class `JointMinimumVelocity`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L76-L84`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L76-L84) | **Bases:** `MinimumVelocity` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Minimum velocity of a single joint, overriding the default of its publisher.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_name` | `str` | `field(kw_only=True)` | Name of the joint this minimum applies to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JointMinimumVelocities`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L88-L155`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L88-L155) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Minimum velocities of the joints a publisher commands.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `default` | `MinimumVelocity` | `field(default_factory=MinimumVelocity)` | Minimum applied to every joint without an override. |
| `overrides` | `list[JointMinimumVelocity]` | `field(default_factory=list)` | Minimums of individual joints, e.g. to exempt hardware without a velocity deadband. |

#### `JointMinimumVelocities.from_magnitudes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L104-L120`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L104-L120) (17 LOC)

```python
@classmethod
def from_magnitudes(cls, *, default: float=0.0, overrides: dict[str, float] | None=None) -> Self
```

**Explanation:** Build minimum velocities from a default magnitude and per-joint magnitudes.

**Parameters:**
- `default`: `float` = `0.0` — Minimum magnitude applied to every joint without an override.
- `overrides`: `dict[str, float] | None` = `None` — Minimum magnitudes of individual joints, keyed by joint name.

**Returns:** `Self` — The built minimum velocities.

**Implementation Details:**
- Key calls: `cls`, `MinimumVelocity`, `JointMinimumVelocity`, `(overrides or {}).items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:332 (ClosedLoopRobotInterfaceConfig.add_joint_group_velocity_command_topic)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:185 (group_publisher_for)`

#### `JointMinimumVelocities.of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L122-L132`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L122-L132) (11 LOC)

```python
def of(self, *, connection: ActiveConnection1DOF) -> MinimumVelocity
```

**Explanation:** Minimum velocity that applies to the given connection.

**Parameters:**
- `connection`: `ActiveConnection1DOF` — The connection to look up the minimum velocity for.

**Returns:** `MinimumVelocity` — The minimum velocity that applies to the connection.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:257 (JointVelocityCommand.for_connections)`

#### `JointMinimumVelocities.validate_overrides_apply_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L134-L155`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L134-L155) (22 LOC)

```python
def validate_overrides_apply_to(self, *, connections: list[ActiveConnection1DOF]) -> None
```

**Explanation:** Make sure every override is used by one of the given connections.

An override for a joint that is not commanded reads like that joint is exempt,
while the hardware keeps receiving the default minimum.

**Parameters:**
- `connections`: `list[ActiveConnection1DOF]` — The connections that are actually commanded.

**Returns:** `None` — None

**Implementation Details:**
- Key calls: `UnknownMinimumVelocityJointError`
- Raises: `UnknownMinimumVelocityJointError` (If an override applies to no connection.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:253 (JointVelocityCommand.for_connections)`

### Class `StateVelocityReader`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L162-L207`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L162-L207) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Reads the velocities of a fixed set of degrees of freedom.

Where the degrees of freedom live in the state data is resolved once and refreshed
whenever the world model changes, so that a control cycle needs a single read of the
state instead of one lookup per degree of freedom.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world holding the commanded velocities. |
| `degrees_of_freedom` | `list[DegreeOfFreedom]` | *(required)* | The degrees of freedom to read, in the order the velocities are returned in. |
| `columns` | `list[int]` | `field(init=False, default_factory=list)` | Column of every degree of freedom in the state data. |
| `model_version` | `int` | `field(init=False, default=-1)` | Model version the columns were resolved for. |

#### `StateVelocityReader.velocities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L191-L200`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L191-L200) (10 LOC)

```python
def velocities(self) -> list[float]
```

**Explanation:** The current velocity of every degree of freedom.

**Returns:** `list[float]` — The velocities, in the order `degrees_of_freedom` lists them.

**Implementation Details:**
- Key calls: `self.world.state.velocities.tolist`, `self.world.get_world_model_manager`, `self.bind_to_state`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:479 (JointGroupVelocityCommandPublisher.publish)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:573 (DriveVelocityCommandPublisher.publish)`

#### `StateVelocityReader.bind_to_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L202-L207`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L202-L207) (6 LOC)

```python
def bind_to_state(self) -> None
```

**Explanation:** Resolve where the degrees of freedom live in the state data.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.columns`, `self.model_version`
- Key calls: `self.world.get_world_model_manager`, `self.world.state.column_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:198 (StateVelocityReader.velocities)`

### Class `JointVelocityCommand`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L211-L260`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L211-L260) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The velocity to send for a single joint.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection` | `ActiveConnection1DOF` | *(required)* | The commanded connection. |
| `minimum_velocity` | `MinimumVelocity` | *(required)* | Minimum velocity of this joint. |

#### `JointVelocityCommand.from_state_velocity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L226-L235`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L226-L235) (10 LOC)

```python
def from_state_velocity(self, *, state_velocity: float) -> float
```

**Explanation:** Scale a raw state velocity to the joint and raise it to the minimum.

**Parameters:**
- `state_velocity`: `float` — The raw velocity read from the world state.

**Returns:** `float` — The velocity to send to the joint's hardware interface.

**Implementation Details:**
- Key calls: `self.minimum_velocity.enforce_on_scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:477 (JointGroupVelocityCommandPublisher.publish)`

#### `JointVelocityCommand.for_connections`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L238-L260`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L238-L260) (23 LOC)

```python
@classmethod
def for_connections(cls, *, connections: list[ActiveConnection1DOF], minimum_velocities: JointMinimumVelocities) -> list[Self]
```

**Explanation:** Resolve the minimum velocity of every connection once.

**Parameters:**
- `connections`: `list[ActiveConnection1DOF]` — The connections to build commands for.
- `minimum_velocities`: `JointMinimumVelocities` — The minimum velocities to resolve per connection.

**Returns:** `list[Self]` — One command per connection, in the same order.

**Implementation Details:**
- Key calls: `cls`, `minimum_velocities.of`, `minimum_velocities.validate_overrides_apply_to`
- Raises: `UnknownMinimumVelocityJointError` (If an override applies to no connection.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:463 (JointGroupVelocityCommandPublisher.__post_init__)`

### Class `CommandFormat`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L272-L285`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L272-L285) | **Bases:** `Generic[CommandMessage]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The message format a controller consumes.

Each subclass binds the message type it builds, so the type a format publishes and
the type it packs are the same declaration.

#### `CommandFormat.message_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L281-L285`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L281-L285) (5 LOC)

```python
@classmethod
def message_type(cls) -> type[CommandMessage]
```

**Explanation:** The ROS message type published on the command topic.

**Returns:** `type[CommandMessage]` — Returns `cls.get_generic_type_parameters()[0]`.

**Implementation Details:**
- Key calls: `cls.get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:452 (JointGroupVelocityCommandPublisher.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:547 (DriveVelocityCommandPublisher.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:284 (ClosedLoopRobotInterfaceConfig.add_drive_velocity_command_topic)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:524 (test_a_diff_drive_controller_is_commanded_on_its_topic_in_its_message_type)`

### Class `GroupCommandFormat`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L292-L306`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L292-L306) | **Bases:** `CommandFormat[CommandMessage]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 3 test

Builds the message a joint group velocity controller consumes from the velocities of
the joints it commands.

#### `GroupCommandFormat.create_message`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L299-L306`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L299-L306) (8 LOC)

```python
@abstractmethod
def create_message(self, *, velocities: list[float]) -> CommandMessage
```

**Explanation:** Pack the velocities into a fresh message of `message_type`.

**Parameters:**
- `velocities`: `list[float]` — The velocity of every commanded joint, in the order the controller expects them.

**Returns:** `CommandMessage` — The message to publish.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.middleware.ros2.command_publishing.Float64MultiArrayFormat.create_message`, `giskardpy.middleware.ros2.command_publishing.MultiDOFCommandFormat.create_message`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:483 (JointGroupVelocityCommandPublisher.publish)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:488 (JointGroupVelocityCommandPublisher.stop)`

### Class `Float64MultiArrayFormat`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L310-L318`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L310-L318) | **Bases:** `GroupCommandFormat[Float64MultiArray]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Commands a controller that consumes `std_msgs.msg.Float64MultiArray`.

#### `Float64MultiArrayFormat.create_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L315-L318`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L315-L318) (4 LOC)

```python
def create_message(self, *, velocities: list[float]) -> Float64MultiArray
```

**Explanation (Inherited from `giskardpy.middleware.ros2.command_publishing.GroupCommandFormat.create_message`):** Pack the velocities into a fresh message of `message_type`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `velocities`: `list[float]` — The velocity of every commanded joint, in the order the controller expects them.

**Returns:** `Float64MultiArray` — The message to publish.

**Implementation Details:**
- Key calls: `Float64MultiArray`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.command_publishing.GroupCommandFormat.create_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.command_publishing.GroupCommandFormat.create_message`

### Class `MultiDOFCommandFormat`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L322-L333`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L322-L333) | **Bases:** `GroupCommandFormat[MultiDOFCommand]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

Commands a controller that consumes `control_msgs.msg.MultiDOFCommand`.

> **Note:** `dof_names` is left empty, so the controller applies the values in its own
    joint order.

#### `MultiDOFCommandFormat.create_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L330-L333`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L330-L333) (4 LOC)

```python
def create_message(self, *, velocities: list[float]) -> MultiDOFCommand
```

**Explanation (Inherited from `giskardpy.middleware.ros2.command_publishing.GroupCommandFormat.create_message`):** Pack the velocities into a fresh message of `message_type`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `velocities`: `list[float]` — The velocity of every commanded joint, in the order the controller expects them.

**Returns:** `MultiDOFCommand` — The message to publish.

**Implementation Details:**
- Key calls: `MultiDOFCommand`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.command_publishing.GroupCommandFormat.create_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.command_publishing.GroupCommandFormat.create_message`

### Class `DriveCommandFormat`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L340-L352`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L340-L352) | **Bases:** `CommandFormat[CommandMessage]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Builds the message a drive controller consumes from the twist the drive is
commanded.

#### `DriveCommandFormat.create_message`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L347-L352`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L347-L352) (6 LOC)

```python
@abstractmethod
def create_message(self, *, twist: Twist, frame_id: str) -> CommandMessage
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `twist`: `Twist` — The commanded twist.
- `frame_id`: `str` — The frame the twist is expressed in.

**Returns:** `CommandMessage` — The message to publish.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.middleware.ros2.command_publishing.TwistFormat.create_message`, `giskardpy.middleware.ros2.command_publishing.TwistStampedFormat.create_message`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:596 (DriveVelocityCommandPublisher._publish_twist)`

### Class `TwistFormat`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L356-L362`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L356-L362) | **Bases:** `DriveCommandFormat[Twist]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Commands a drive controller that consumes `geometry_msgs.msg.Twist`.

#### `TwistFormat.create_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L361-L362`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L361-L362) (2 LOC)

```python
def create_message(self, *, twist: Twist, frame_id: str) -> Twist
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `twist`: `Twist` — The commanded twist.
- `frame_id`: `str` — The frame the twist is expressed in.

**Returns:** `Twist` — The message to publish.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.command_publishing.DriveCommandFormat.create_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.command_publishing.DriveCommandFormat.create_message`

### Class `TwistStampedFormat`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L366-L377`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L366-L377) | **Bases:** `DriveCommandFormat[TwistStamped]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

Commands a drive controller that consumes `geometry_msgs.msg.TwistStamped`,
stamped with the current time.

#### `TwistStampedFormat.create_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L372-L377`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L372-L377) (6 LOC)

```python
def create_message(self, *, twist: Twist, frame_id: str) -> TwistStamped
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `twist`: `Twist` — The commanded twist.
- `frame_id`: `str` — The frame the twist is expressed in.

**Returns:** `TwistStamped` — The message to publish.

**Implementation Details:**
- Key calls: `background_node.get_node().get_clock().now().to_msg`, `background_node.get_node().get_clock().now`, `background_node.get_node().get_clock`, `background_node.get_node`, `TwistStamped`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.command_publishing.DriveCommandFormat.create_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.command_publishing.DriveCommandFormat.create_message`

### Class `CommandPublisher`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L384-L399`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L384-L399) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 5 test

Sends the velocities computed by the controller to the robot.

#### `CommandPublisher.publish`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L390-L393`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L390-L393) (4 LOC)

```python
@abstractmethod
def publish(self) -> None
```

**Explanation:** Publish the velocities currently stored in the world state.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overridden by: `giskardpy.middleware.ros2.command_publishing.JointGroupVelocityCommandPublisher.publish`, `giskardpy.middleware.ros2.command_publishing.DriveVelocityCommandPublisher.publish`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:482 (JointGroupVelocityCommandPublisher.publish)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:487 (JointGroupVelocityCommandPublisher.stop)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:595 (DriveVelocityCommandPublisher._publish_twist)`, `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:150 (ControlLoop.publish_commands)`

#### `CommandPublisher.stop`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L396-L399`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L396-L399) (4 LOC)

```python
@abstractmethod
def stop(self) -> None
```

**Explanation:** Publish zero velocities so the robot comes to a halt.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.middleware.ros2.command_publishing.JointGroupVelocityCommandPublisher.stop`, `giskardpy.middleware.ros2.command_publishing.DriveVelocityCommandPublisher.stop`

### Class `JointGroupVelocityCommandPublisher`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L403-L489`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L403-L489) | **Bases:** `CommandPublisher` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 9 test

Publishes the velocities of a group of joints as a single message.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world holding the commanded velocities. |
| `command_topic` | `str` | *(required)* | Topic the velocity array is published on. |
| `connections` | `list[ActiveConnection1DOF]` | *(required)* | The controlled connections, in the order expected by the controller. |
| `minimum_velocities` | `JointMinimumVelocities` | `field(default_factory=JointMinimumVelocities)` | Minimum velocities of the commanded joints. |
| `command_format` | `GroupCommandFormat` | `field(default_factory=Float64MultiArrayFormat)` | Message format the controller on `command_topic` consumes. |
| `commands` | `list[JointVelocityCommand]` | `field(init=False, default_factory=list)` | What to send for every connection. |
| `velocity_reader` | `StateVelocityReader` | `field(init=False)` | Reads the commanded velocities from the world state. |
| `command_publisher` | `Publisher` | `field(init=False)` | The publisher for `cmd_topic`. |

#### `JointGroupVelocityCommandPublisher.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L450-L473`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L450-L473) (24 LOC)

```python
def __post_init__(self)
```

**Explanation:** Creates the ROS 2 publisher on `self.command_topic` for `self.command_format.message_type()`, flags every active DOF of `self.connections` as having a hardware interface inside `world.modify_world()`, validates and resolves per-joint `JointVelocityCommand` entries via `JointVelocityCommand.for_connections`, and initializes a `StateVelocityReader` over `[connection.raw_dof for connection in self.connections]`.

**Implementation Details:**
- Mutates state: `self.command_publisher`, `self.commands`, `self.velocity_reader`
- Key calls: `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `background_node.get_node`, `StateVelocityReader`, `JointVelocityCommand.for_connections`, `self.world.modify_world`, `self.world.set_dofs_has_hardware_interface`, `background_node.get_node().create_publisher`, `self.command_format.message_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `JointGroupVelocityCommandPublisher.publish`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L475-L484`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L475-L484) (10 LOC)

```python
def publish(self) -> None
```

**Explanation (Inherited from `giskardpy.middleware.ros2.command_publishing.CommandPublisher.publish`):** Publish the velocities currently stored in the world state.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.command_publisher.publish`, `self.command_format.create_message`, `command.from_state_velocity`, `zip`, `self.velocity_reader.velocities`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 5)
- Overrides: `giskardpy.middleware.ros2.command_publishing.CommandPublisher.publish`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:487 (JointGroupVelocityCommandPublisher.stop)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:595 (DriveVelocityCommandPublisher._publish_twist)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:198 (publish_group_message)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:440 (test_group_publisher_publishes_the_velocities_of_the_current_cycle)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:442 (test_group_publisher_publishes_the_velocities_of_the_current_cycle)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:718 (test_drive_publisher_publishes_the_velocities_of_the_current_cycle)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:720 (test_drive_publisher_publishes_the_velocities_of_the_current_cycle)`

#### `JointGroupVelocityCommandPublisher.stop`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L486-L489`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L486-L489) (4 LOC)

```python
def stop(self) -> None
```

**Explanation (Inherited from `giskardpy.middleware.ros2.command_publishing.CommandPublisher.stop`):** Publish zero velocities so the robot comes to a halt.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.command_publisher.publish`, `self.command_format.create_message`, `len`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.middleware.ros2.command_publishing.CommandPublisher.stop`
- Test references: `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:208 (stop_group_message)`

### Class `DriveVelocityCommandPublisher`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L493-L599`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L493-L599) | **Bases:** `CommandPublisher` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Publishes the velocity of a drive connection as a twist, expressed in the frame of
the body the drive moves.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world holding the commanded velocities. |
| `command_topic` | `str` | *(required)* | Topic the twist is published on. |
| `connection` | `Union[OmniDrive, DifferentialDrive]` | *(required)* | The drive connection that is commanded. |
| `minimum_linear_velocity` | `MinimumVelocity` | `field(default_factory=MinimumVelocity)` | Minimum magnitude of the commanded linear velocity. |
| `minimum_angular_velocity` | `MinimumVelocity` | `field(default_factory=MinimumVelocity)` | Minimum magnitude of the commanded rotational velocity. |
| `command_format` | `DriveCommandFormat` | `field(default_factory=TwistFormat)` | Message format the controller on `command_topic` consumes. |
| `velocity_reader` | `StateVelocityReader` | `field(init=False)` | Reads the commanded velocities of the drivable axes, rotation last. |
| `twist` | `Twist` | `field(init=False, default_factory=Twist)` | The twist reused for every publication, which `command_format` turns into the message it publishes. |
| `velocity_publisher` | `Publisher` | `field(init=False)` | The publisher for `cmd_topic`. |

#### `DriveVelocityCommandPublisher.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L545-L560`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L545-L560) (16 LOC)

```python
def __post_init__(self)
```

**Explanation:** Creates the ROS 2 velocity publisher on `self.command_topic` for `self.command_format.message_type()`, marks `self.connection.active_dofs` as hardware-interfaced inside `world.modify_world()`, and sets up a `StateVelocityReader` covering `self.translation_degrees_of_freedom() + [self.connection.yaw]` so `publish()` can pack linear and angular twist components directly.

**Implementation Details:**
- Mutates state: `self.velocity_publisher`, `self.velocity_reader`
- Key calls: `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `background_node.get_node`, `StateVelocityReader`, `self.translation_degrees_of_freedom`, `self.world.modify_world`, `self.world.set_dofs_has_hardware_interface`, `background_node.get_node().create_publisher`, `self.command_format.message_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DriveVelocityCommandPublisher.translation_degrees_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L562-L570`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L562-L570) (9 LOC)

```python
def translation_degrees_of_freedom(self) -> list[DegreeOfFreedom]
```

**Explanation:** The degrees of freedom the drive can translate along.

**Returns:** `list[DegreeOfFreedom]` — The translation degrees of freedom, in publish order.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:555 (DriveVelocityCommandPublisher.__post_init__)`

#### `DriveVelocityCommandPublisher.publish`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L572-L583`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L572-L583) (12 LOC)

```python
def publish(self) -> None
```

**Explanation (Inherited from `giskardpy.middleware.ros2.command_publishing.CommandPublisher.publish`):** Publish the velocities currently stored in the world state.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._publish_twist`, `self.minimum_angular_velocity.enforce_on_scalar`, `len`, `self.minimum_linear_velocity.enforce_on_vector`, `self.velocity_reader.velocities`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 5)
- Overrides: `giskardpy.middleware.ros2.command_publishing.CommandPublisher.publish`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:482 (JointGroupVelocityCommandPublisher.publish)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:487 (JointGroupVelocityCommandPublisher.stop)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:595 (DriveVelocityCommandPublisher._publish_twist)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:225 (publish_drive)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:440 (test_group_publisher_publishes_the_velocities_of_the_current_cycle)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:442 (test_group_publisher_publishes_the_velocities_of_the_current_cycle)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:718 (test_drive_publisher_publishes_the_velocities_of_the_current_cycle)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:720 (test_drive_publisher_publishes_the_velocities_of_the_current_cycle)`

#### `DriveVelocityCommandPublisher.stop`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L585-L589`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L585-L589) (5 LOC)

```python
def stop(self) -> None
```

**Explanation (Inherited from `giskardpy.middleware.ros2.command_publishing.CommandPublisher.stop`):** Publish zero velocities so the robot comes to a halt.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._publish_twist`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.command_publishing.CommandPublisher.stop`

#### `DriveVelocityCommandPublisher._publish_twist`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L591-L599`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/command_publishing.py#L591-L599) (9 LOC)

```python
def _publish_twist(self) -> None
```

**Explanation:** Publish `twist` in the format the controller consumes.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.velocity_publisher.publish`, `self.command_format.create_message`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:583 (DriveVelocityCommandPublisher.publish)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:589 (DriveVelocityCommandPublisher.stop)`
