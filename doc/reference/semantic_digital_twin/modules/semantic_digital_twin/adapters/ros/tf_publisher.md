[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.tf_publisher`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py) (386 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 16 total functions/methods (15 active, 1 test-only, 0 unreferenced)

## Overview

Implements `TFPublisher`, `TfPublisherModelCallback`, `TfFrameNames`, and `TfTopic` to publish compiled dynamic transforms on `/tf` and static transforms on `/tf_static` (with optional frame prefixing and existing-TF exclusion).

## Contents

- **Classes:** [`TfTopic`](#class-tftopic) (0 methods), [`TfFrameNames`](#class-tfframenames) (1 methods), [`TfPublisherModelCallback`](#class-tfpublishermodelcallback) (9 methods), [`TFPublisher`](#class-tfpublisher) (6 methods)

## Classes

### Class `TfTopic`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L39-L47`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L39-L47) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The topics tf is published on.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TfFrameNames`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L51-L70`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L51-L70) | **Bases:** `UniqueEntityNames` | **Decorators:** `@dataclass` | **Class references:** 8 prod, 8 test

Names the tf frame every kinematic structure entity is published under, unique
across the whole tf tree.

An entity another publisher already broadcasts keeps that publisher's frame name,
which is where our tree joins theirs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `prefix` | `str` | `field(default='', kw_only=True)` | Put in front of every frame name, so a copy of a world can be published next to the world it copies without the two trees claiming the same frames.  It is prepended as it is, so it carries its own separator: `"copy/"` names a body `copy/milk`, while `"copy"` would name it `copymilk`. |

#### `TfFrameNames.preferred_name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L69-L70`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L69-L70) (2 LOC)

```python
def preferred_name(self, entity: KinematicStructureEntity) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `KinematicStructureEntity` — The entity to name.

**Returns:** `str` — the name the entity gets unless another entity already has it.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.unique_entity_names.UniqueEntityNames.preferred_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.unique_entity_names.UniqueEntityNames.preferred_name`

### Class `TfPublisherModelCallback`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L74-L238`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L74-L238) | **Bases:** `ModelChangeCallback`, `HasROS2Node` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 2 test

Publishes the TF tree of the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ignored_kinematic_structure_entities` | `set[KinematicStructureEntity]` | `field(default_factory=set)` | Kinematic structure entities that should not be published in the tf tree.  Useful, if the robot is already publishing some tf. |
| `connections_to_expression` | `dict[tuple[UUID, UUID], Matrix]` | `field(init=False, default_factory=OrderedDict)` | Maps the ids of the parent and child of every published connection whose origin depends on the world state to its position and quaternion expression. |
| `fixed_connections_to_expression` | `dict[tuple[UUID, UUID], Matrix]` | `field(init=False, default_factory=OrderedDict)` | Maps the ids of the parent and child of every published connection whose origin does not depend on the world state to its position and quaternion expression. |
| `tf_message` | `TFMessage` | `field(init=False)` | Cache for the tf message that is published on every state change. |
| `static_tf_message` | `TFMessage` | `field(init=False)` | The transforms of `fixed_connections_to_expression`, published once per model change. |
| `static_tf_pub` | `Publisher` | `field(init=False)` | Publisher of `static_tf_message`, latched for late subscribers. |
| `compiled_tf` | `CompiledFunction` | `field(init=False)` | Compiled function for evaluating the tf expressions. |
| `frame_names` | `TfFrameNames` | `field(default_factory=TfFrameNames)` | The tf frame name of every entity published so far. |

#### `TfPublisherModelCallback.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L130-L136`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L130-L136) (7 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Calls `super().__post_init__()` to register on world model changes and creates a `TRANSIENT_LOCAL` `TFMessage` publisher on `TfTopic.STATIC` (`/tf_static`) for static connections.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.static_tf_pub`
- Key calls: `self.node.create_publisher`, `QoSProfile`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `TfPublisherModelCallback.on_model_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L138-L142`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L138-L142) (5 LOC)

```python
def on_model_change(self, **kwargs)
```

**Explanation:** Rebuilds connection pose expressions (`update_connections_to_expression`), recompiles the stacked dynamic TF evaluator (`compile_tf_expression`), initializes the `TFMessage` templates (`init_tf_message`), and publishes updated static transforms on `static_tf_pub`.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Key calls: `self.static_tf_pub.publish`, `self.init_tf_message`, `self.compile_tf_expression`, `self.update_connections_to_expression`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change`

#### `TfPublisherModelCallback.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L144-L146`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L144-L146) (3 LOC)

```python
def stop(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.callbacks.callback.Callback.stop`):** Stop the callback.

Should be overridden by the Subclasses. Subclasses should call super().stop()
after their own cleanup.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().stop`, `super`, `self.node.destroy_publisher`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.stop`, `semantic_digital_twin.callbacks.callback.Callback.stop`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:331 (TFPublisher.stop)`

#### `TfPublisherModelCallback.update_connections_to_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L148-L166`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L148-L166) (19 LOC)

```python
def update_connections_to_expression(self)
```

**Explanation:** Sorts every connection that is not ignored into
`connections_to_expression` or `fixed_connections_to_expression`.

**Implementation Details:**
- Key calls: `connection.origin_as_position_quaternion`, `expression.is_constant`, `self.fixed_connections_to_expression.clear`, `self.connections_to_expression.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:139 (TfPublisherModelCallback.on_model_change)`

#### `TfPublisherModelCallback.compile_tf_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L168-L181`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L168-L181) (14 LOC)

```python
def compile_tf_expression(self)
```

**Explanation:** Vertically stacks all dynamic connection pose expressions into one `Matrix`, compiles it over `world.state.position_float_variables`, and binds argument 0 directly to `world.state.positions` for zero-copy evaluation unless the compiled result is empty.

**Implementation Details:**
- Mutates state: `self.compiled_tf`
- Key calls: `self.compiled_tf.bind_args_to_memory_view`, `self.compiled_tf.is_result_empty`, `tf.compile`, `VariableParameters.from_lists`, `Matrix.vstack`, `self.connections_to_expression.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:140 (TfPublisherModelCallback.on_model_change)`

#### `TfPublisherModelCallback.init_tf_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L183-L205`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L183-L205) (23 LOC)

```python
def init_tf_message(self)
```

**Explanation:** Builds `tf_message` with the frames of every connection whose origin
depends on the world state, and `static_tf_message` complete with the
transforms of every other one.

Frame names are assigned in the order of the world's connections, whichever
message a connection goes to.

**Implementation Details:**
- Mutates state: `self.static_tf_message`, `self.tf_message`
- Key calls: `self.tf_message.transforms.append`, `self._transform_between`, `self._write_pose`, `self.fixed_connections_to_expression[ids].to_np().ravel`, `self.fixed_connections_to_expression[ids].to_np`, `self.static_tf_message.transforms.append`, `self.node.get_clock().now().to_msg`, `self.node.get_clock().now`, `self.node.get_clock`, `TFMessage`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:141 (TfPublisherModelCallback.on_model_change)`

#### `TfPublisherModelCallback._transform_between`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L207-L215`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L207-L215) (9 LOC)

```python
def _transform_between(self, connection: Connection) -> TransformStamped
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `connection`: `Connection` — A published connection.

**Returns:** `TransformStamped` — A transform from the frame of its parent to the frame of its child.

**Implementation Details:**
- Key calls: `self.frame_names.assign`, `TransformStamped`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:200 (TfPublisherModelCallback.init_tf_message)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:198 (TfPublisherModelCallback.init_tf_message)`

#### `TfPublisherModelCallback._write_pose`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L218-L229`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L218-L229) (12 LOC)

```python
@staticmethod
def _write_pose(transform: TransformStamped, pose: np.ndarray) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `transform`: `TransformStamped` — The transform to write into.
- `pose`: `np.ndarray` — The position followed by the quaternion of the transform.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:202 (TfPublisherModelCallback.init_tf_message)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:238 (TfPublisherModelCallback.update_tf_message)`

#### `TfPublisherModelCallback.update_tf_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L231-L238`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L231-L238) (8 LOC)

```python
def update_tf_message(self)
```

**Explanation:** Evaluates `self.compiled_tf` (returning early if empty), stamps every `TransformStamped` in `self.tf_message.transforms` with `self.node.get_clock().now().to_msg()`, and writes each evaluated pose via `_write_pose`.

**Implementation Details:**
- Key calls: `zip`, `self._write_pose`, `self.node.get_clock().now().to_msg`, `self.node.get_clock().now`, `self.node.get_clock`, `self.compiled_tf.evaluate`, `self.compiled_tf.is_result_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:385 (TFPublisher.on_state_change)`

### Class `TFPublisher`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L242-L386`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L242-L386) | **Bases:** `StateChangeCallback`, `HasROS2Node` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 18 prod, 42 test

On state change, publishes the TF tree of the world.

Puts a frame in every kinematic structure entity that is not in the ignored_bodies
set.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ignored_kinematic_structure_entities` | `set[KinematicStructureEntity]` | `field(default_factory=set)` | Kinematic structure entities that should not be published in the tf tree.  Useful, if the robot is already publishing some tf. |
| `tf_topic` | `str` | `field(default='tf')` | Topic to which tf messages should be published. |
| `tf_pub` | `Publisher` | `field(init=False)` | Publisher for tf messages. |
| `tf_model_callback` | `TfPublisherModelCallback` | `field(init=False)` | Callback for updating the tf message cache on model update. |
| `throttle_state_updates` | `int` | `1` | Only published every n-th state update. |
| `frame_names` | `TfFrameNames` | `field(default_factory=TfFrameNames, kw_only=True)` | The tf frame name of every entity this publisher publishes. |
| `root_link_pub` | `Publisher \| None` | `field(init=False, default=None)` | Publisher of the static transform joining a prefixed tree to the unprefixed one, kept for as long as this publisher lives so the transform stays latched. |

#### `TFPublisher.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L290-L304`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L290-L304) (15 LOC)

```python
def __post_init__(self)
```

**Explanation:** Registers the state callback via `super().__post_init__()`, creates the `/tf` `TFMessage` publisher, attaches a `TfPublisherModelCallback` to track structural changes and `/tf_static`, optionally publishes a prefixed root link transform, and immediately publishes the initial TF state.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.tf_model_callback`, `self.tf_pub`
- Key calls: `self.on_state_change`, `self._publish_root_link`, `self.tf_model_callback.notify_model_change`, `TfPublisherModelCallback`, `sleep`, `self.node.create_publisher`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.StateChangeCallback.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `TFPublisher._publish_root_link`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L306-L322`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L306-L322) (17 LOC)

```python
def _publish_root_link(self)
```

**Explanation:** Publish the prefixed root as coinciding with the unprefixed root, the frame the
world this one copies is published under, so both trees can be shown in one
fixed frame.

**Implementation Details:**
- Mutates state: `self.root_link_pub`
- Key calls: `self.root_link_pub.publish`, `TFMessage`, `self.frame_names.assign`, `str`, `self.node.get_clock().now().to_msg`, `self.node.get_clock().now`, `self.node.get_clock`, `TransformStamped`, `self.node.create_publisher`, `QoSProfile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:303 (TFPublisher.__post_init__)`

#### `TFPublisher.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L324-L334`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L324-L334) (11 LOC)

```python
def stop(self)
```

**Explanation:** Stops the owned `tf_model_callback`, destroys `self.root_link_pub` if created, and deregisters this state callback from the world via `super().stop()`. Called cross-package by `cramph`, `giskardpy`, and `robokudo` on shutdown.

**Contract (Docstring):** Deregister this publisher and the model callback it owns.

The model callback registers itself on the world, so stopping only the state
callback would leave it publishing on a node that may already be gone.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().stop`, `super`, `self.node.destroy_publisher`, `self.tf_model_callback.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.stop`, `semantic_digital_twin.callbacks.callback.Callback.stop`
- Cross-package callers: `cramph/src/cramph/visualization.py:187 (RvizVisualization._prefixed_tf_publisher)`, `giskardpy/src/giskardpy/middleware/ros2/giskard.py:387 (Giskard.close_world_model_ros_interface)`, `robokudo/src/robokudo/process.py:289 (RoboKudo.close)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:239 (VizMarkerPublisher.stop)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:389 (test_looking_for_existing_frames_leaves_no_listener_behind)`

#### `TFPublisher.create_with_ignore_robot`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L337-L350`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L337-L350) (14 LOC)

```python
@classmethod
def create_with_ignore_robot(cls, robot: AbstractRobot, node: Node) -> Self
```

**Explanation:** Creates a TF publisher that ignores the robot's kinematic structure.

Useful, if the robot is already publishing some tf.

**Parameters:**
- `robot`: `AbstractRobot` — The robot for which to create the TF publisher.
- `node`: `Node` — The ROS2 node used to create the publisher.

**Returns:** `Self` — Returns `cls(node=node, _world=robot._world, ignored_kinematic_structure_entities=ignored_bodies)`.

**Implementation Details:**
- Key calls: `cls`, `set`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:97 (test_tf_publisher_ignore_robot)`

#### `TFPublisher.create_with_ignore_existing_tf`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L353-L380`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L353-L380) (28 LOC)

```python
@classmethod
def create_with_ignore_existing_tf(cls, world: World, node: Node, wait_for_existing_tf: int=5) -> Self
```

**Explanation:** Constructs a `TFPublisher` that avoids TF frame conflicts by listening to existing ROS TF frames via `TFWrapper` for `wait_for_existing_tf` seconds (default 5 s), collecting all `world.kinematic_structure_entities` whose names already appear on TF into `ignored_kinematic_structure_entities`, and instantiating `cls`.

**Contract (Docstring):** Checks if any kinematic structure entity is already published in tf and ignores
them.

**Parameters:**
- `world`: `World` — The world for which to create the TF publisher.
- `node`: `Node` — The ROS2 node used to create the publisher.
- `wait_for_existing_tf`: `int` = `5` — The time to wait for existing tf to be published.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `set`, `str`, `tf_wrapper.stop`, `tf_wrapper.get_tf_frames`, `sleep`, `TFWrapper`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:354 (Giskard.setup_world_model_ros_interface)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:338 (test_double_tf_publisher)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:349 (test_double_tf_publisher)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:384 (test_looking_for_existing_frames_leaves_no_listener_behind)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:573 (publisher_ignoring_existing_frames)`

#### `TFPublisher.on_state_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L382-L386`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py#L382-L386) (5 LOC)

```python
def on_state_change(self, **kwargs)
```

**Explanation:** World state-change callback that throttles updates by `self.throttle_state_updates` (skipping unless `state.version % throttle == 0`), updates the dynamic `TFMessage` via `tf_model_callback.update_tf_message()`, and publishes it on `self.tf_pub`.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Key calls: `self.tf_pub.publish`, `self.tf_model_callback.update_tf_message`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change`
- Cross-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:200 (_start_rviz_publisher)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:304 (TFPublisher.__post_init__)`
