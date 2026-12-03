[Master Index](../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.tools.interactive_marker`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py) (525 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 3 classes, 1 top-level functions, 16 total functions/methods (16 active, 0 test-only, 0 unreferenced)

## Overview

Implements the `interactive_marker` ROS 2 tool (`RootTipPair`, `InteractiveMarkerNode`, `KinematicChainMarker`) that exposes 6-DoF RViz interactive markers on specified kinematic chains. Releasing a dragged marker compiles and asynchronously dispatches a `CartesianPose` motion statechart (with a `CountSeconds` timeout) to Giskard via `GiskardClientExecutor` and resets the marker to the tip frame.

> **Module docstring:** A ROS 2 tool that lets a user drag markers in RViz to move the tips of kinematic chains
to Cartesian poses.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`RootTipPair`](#class-roottippair) (1 methods), [`InteractiveMarkerNode`](#class-interactivemarkernode) (6 methods), [`KinematicChainMarker`](#class-kinematicchainmarker) (8 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L508-L521`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L508-L521) (14 LOC)

```python
def main(args: None=None) -> None
```

**Explanation:** CLI entry point for the interactive marker server: initializes the `interactive_marker` background ROS 2 node, instantiates `InteractiveMarkerNode()` (reading `root_links`/`tip_links` parameters), joins the background spinner thread, and shuts down `rclpy`.

**Contract (Docstring):** Main entry point for the interactive marker ROS 2 node.

Initializes the ROS 2 node, creates the InteractiveMarkerNode instance, logs a
startup message, and keeps the node running until shutdown is requested.

**Parameters:**
- `args`: `None` = `None` — Optional command-line arguments (currently unused)

**Returns:** `None`

**Implementation Details:**
- Key calls: `rclpy.shutdown`, `background_node.spinner_thread.join`, `node.giskard.node_handle.get_logger().info`, `node.giskard.node_handle.get_logger`, `InteractiveMarkerNode`, `background_node.init_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:525 (<module>)`

## Classes

### Class `RootTipPair`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L35-L69`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L35-L69) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 10 prod, 6 test

The two links that delimit a kinematic chain a marker controls.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root_link` | `str` | *(required)* | Name of the link the chain starts at. |
| `tip_link` | `str` | *(required)* | Name of the link the chain ends at. |

#### `RootTipPair.pair_up`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L51-L69`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L51-L69) (19 LOC)

```python
@classmethod
def pair_up(cls, *, root_links: list[str], tip_links: list[str]) -> list[RootTipPair]
```

**Explanation:** Pair each root link with the tip link at the same index.

**Parameters:**
- `root_links`: `list[str]` — Names of the links the chains start at.
- `tip_links`: `list[str]` — Names of the links the chains end at.

**Returns:** `list[RootTipPair]` — The endpoints of every chain.

**Implementation Details:**
- Key calls: `cls`, `zip`, `len`, `UnpairedKinematicChainParametersError`
- Raises: `UnpairedChainEndpointParametersError` (If the two lists differ in length.); `UnpairedKinematicChainParametersError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:178 (InteractiveMarkerNode._read_chains_from_parameters)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_interactive_marker.py:24 (test_endpoints_are_paired_by_index)`, `test/giskardpy_test/test_ros2_stuff/test_interactive_marker.py:34 (test_more_root_links_than_tip_links_raises)`, `test/giskardpy_test/test_ros2_stuff/test_interactive_marker.py:39 (test_more_tip_links_than_root_links_raises)`

### Class `InteractiveMarkerNode`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L76-L294`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L76-L294) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 0 test

ROS 2 node that manages interactive markers for Cartesian pose control.

This node creates interactive markers for specified kinematic chains and allows
users to manipulate them via RViz. When a marker is moved, it generates motion
goals that are sent to Giskard for execution.

The chains to control may be supplied directly as a constructor argument. When
omitted, they are read from the `root_links` and `tip_links` ROS 2 node
parameters, which allows configuration via a launch file.

Example Node for .launch.py:

.. code-block:: python

    Node(
        package="giskardpy_ros",
        executable="interactive_marker",
        name="giskard_interactive_marker",
        parameters=[
            {
                "root_links": ["map", "map", "map"],
                "tip_links": [
                    "r_gripper_tool_frame",
                    "l_gripper_tool_frame",
                    "base_footprint",
                ],
            }
        ],
        output="screen",
    ),

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `motion_timeout_seconds` | `float` | `20` | Timeout in seconds for motion execution. |
| `chains` | `list[RootTipPair] \| None` | `None` | The kinematic chains to create a marker for.  When `None`, read from the `root_links` and `tip_links` ROS 2 parameters. |
| `giskard` | `GiskardClientExecutor` | `field(init=False)` | Sends the motions to Giskard. |
| `markers` | `dict[str, KinematicChainMarker]` | `field(init=False)` | Dictionary mapping marker names to KinematicChainMarker instances. |
| `server` | `InteractiveMarkerServer \| None` | `field(init=False)` | Interactive marker server for RViz. |

#### `InteractiveMarkerNode.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L137-L160`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L137-L160) (24 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Sets up the Giskard client, resolves the chains to control, creates markers, and
initializes the interactive marker server.

When no chains were passed to the constructor, they are paired up from the
`root_links` and `tip_links` ROS 2 node parameters.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.chains`, `self.giskard`, `self.markers`, `self.server`
- Key calls: `self._setup_marker_server`, `self._initialize_markers`, `self._read_chains_from_parameters`, `GiskardClientExecutor`, `background_node.get_node`
- Raises: `UnpairedChainEndpointParametersError` (If the two node parameters differ in length.); `WorldEntityNotFoundError` (If kinematic structure entities cannot be found.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `InteractiveMarkerNode._read_chains_from_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L162-L181`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L162-L181) (20 LOC)

```python
def _read_chains_from_parameters(self) -> list[RootTipPair]
```

**Explanation:** Pair up the chains declared by the `root_links` and `tip_links` node
parameters.

**Returns:** `list[RootTipPair]` — The endpoints of every declared chain.

**Implementation Details:**
- Key calls: `RootTipPair.pair_up`, `self.giskard.node_handle.get_parameter`, `self.giskard.node_handle.declare_parameters`
- Raises: `UnpairedChainEndpointParametersError` (If the two parameters differ in length.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:157 (InteractiveMarkerNode.__post_init__)`

#### `InteractiveMarkerNode.start_in_background_thread`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L184-L198`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L184-L198) (15 LOC)

```python
@classmethod
def start_in_background_thread(cls, *, chains: list[RootTipPair]) -> Thread
```

**Explanation:** Start an interactive marker node for the given kinematic chains in a daemon
thread.

**Parameters:**
- `chains`: `list[RootTipPair]` — The kinematic chains to create a marker for.

**Returns:** `Thread` — The started daemon thread running the node.

**Implementation Details:**
- Key calls: `thread.start`, `Thread`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:42 (create_giskard_with_interactive_markers)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_standalone.py:38 (main)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:77 (main)`

#### `InteractiveMarkerNode._initialize_markers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L200-L219`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L200-L219) (20 LOC)

```python
def _initialize_markers(self) -> None
```

**Explanation:** Attempts to find kinematic structure entities and create markers for them.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.giskard.world.get_kinematic_structure_entity_by_name`, `KinematicChainMarker`
- Raises: `WorldEntityNotFoundError` (If entities cannot be found after all retries.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:159 (InteractiveMarkerNode.__post_init__)`

#### `InteractiveMarkerNode._setup_marker_server`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L221-L237`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L221-L237) (17 LOC)

```python
def _setup_marker_server(self) -> None
```

**Explanation:** Set up the interactive marker server and register all markers.

Creates the server, configures each marker with controls, and registers feedback
callbacks.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.server`
- Key calls: `self.server.applyChanges`, `self.markers.values`, `marker.create_marker`, `self.server.insert`, `self.server.setCallback`, `InteractiveMarkerServer`, `background_node.get_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:160 (InteractiveMarkerNode.__post_init__)`

#### `InteractiveMarkerNode.process_feedback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L240-L294`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L240-L294) (55 LOC)

```python
@called_positionally
def process_feedback(self, feedback: InteractiveMarkerFeedback) -> None
```

**Explanation:** Callback invoked by `InteractiveMarkerServer` on marker interaction; ignores everything except `InteractiveMarkerFeedback.MOUSE_UP`. On release, converts the dragged pose into a `HomogeneousTransformationMatrix` relative to `tip_body`, builds a `Statechart` containing a `CartesianPose` task, a `CountSeconds` timeout, and `EndMotion.when_any_true`, compiles and dispatches it asynchronously via `self.giskard.execute_async()`, and resets the marker back to identity pose in RViz.

**Contract (Docstring):** Process feedback from interactive markers when user interactions occur.

When a marker is released (MOUSE_UP event), this method extracts the new pose,
creates a motion goal with a timeout, and sends it to Giskard for execution. The
marker is then reset to its default pose.

**Parameters:**
- `feedback`: `InteractiveMarkerFeedback` — The interactive marker feedback containing pose and event information.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.server.applyChanges`, `self.server.insert`, `kinematic_chain_marker.reset_pose`, `self.giskard.execute_async`, `self.giskard.compile`, `motion_statechart.add_node`, `EndMotion.when_any_true`, `motion_statechart.add_nodes`, `CartesianPose`, `KinematicChain` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:235 (InteractiveMarkerNode._setup_marker_server)`

### Class `KinematicChainMarker`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L298-L505`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L298-L505) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Represents an interactive marker for a kinematic chain in RViz.

This dataclass encapsulates all data and functionality needed to create and manage
an interactive marker for a robot kinematic chain. It handles marker visualization,
control setup (translation and rotation), and pose representation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root_link` | `str` | *(required)* | Name of the root link in the kinematic chain. |
| `tip_link` | `str` | *(required)* | Name of the tip/end-effector link in the kinematic chain. |
| `root_body` | `KinematicStructureEntity` | *(required)* | Kinematic structure entity representing the root body. |
| `tip_body` | `KinematicStructureEntity` | *(required)* | Kinematic structure entity representing the tip body. |
| `marker_scale` | `float` | `0.25` | Scale of the interactive marker in meters. |
| `marker_box_size` | `float` | `0.175` | Size of the marker box along each axis in meters. |
| `marker_color_value` | `float` | `0.5` | RGB color value for the marker box (0.0 to 1.0). |
| `marker_color_alpha` | `float` | `0.5` | Alpha transparency value for the marker box (0.0 to 1.0). |
| `name` | `str` | `field(init=False)` | Formatted name combining root and tip links. |
| `interactive_marker_message` | `InteractiveMarker` | `field(init=False)` | ROS InteractiveMarker message object. |

#### `KinematicChainMarker.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L357-L362`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L357-L362) (6 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Creates the name attribute and initializes an empty InteractiveMarker object.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.interactive_marker_message`, `self.name`
- Key calls: `InteractiveMarker`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `KinematicChainMarker.create_marker`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L364-L374`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L364-L374) (11 LOC)

```python
def create_marker(self) -> None
```

**Explanation:** Configure and create the interactive marker with all controls.

Sets up marker frame, appearance (cube visualization), and movement and rotation
controls for all axes.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._add_rotation_controls`, `self._add_movement_controls`, `self._add_box_control`, `self._setup_marker_properties`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:233 (InteractiveMarkerNode._setup_marker_server)`

#### `KinematicChainMarker._setup_marker_properties`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L376-L383`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L376-L383) (8 LOC)

```python
def _setup_marker_properties(self) -> None
```

**Explanation:** Set up basic marker properties and appearance.

**Returns:** `None`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:371 (KinematicChainMarker.create_marker)`

#### `KinematicChainMarker._add_box_control`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L385-L403`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L385-L403) (19 LOC)

```python
def _add_box_control(self) -> None
```

**Explanation:** Add the visual box control to the marker.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.interactive_marker_message.controls.append`, `box_control.markers.append`, `InteractiveMarkerControl`, `Marker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:372 (KinematicChainMarker.create_marker)`

#### `KinematicChainMarker._add_movement_controls`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L405-L432`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L405-L432) (28 LOC)

```python
def _add_movement_controls(self) -> None
```

**Explanation:** Adds three orthogonal `InteractiveMarkerControl.MOVE_AXIS` translation handles (`move_x`, `move_y`, `move_z`) to `self.interactive_marker_message` by calling `add_control` with axis-aligned quaternions.

**Contract (Docstring):** Add translation controls for X, Y, Z axes.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_control`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:373 (KinematicChainMarker.create_marker)`

#### `KinematicChainMarker._add_rotation_controls`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L434-L461`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L434-L461) (28 LOC)

```python
def _add_rotation_controls(self) -> None
```

**Explanation:** Adds three orthogonal `InteractiveMarkerControl.ROTATE_AXIS` rotation rings (`rotate_x`, `rotate_y`, `rotate_z`) to `self.interactive_marker_message` by calling `add_control` with axis-aligned quaternions.

**Contract (Docstring):** Add rotation controls for X, Y, Z axes.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_control`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:374 (KinematicChainMarker.create_marker)`

#### `KinematicChainMarker.add_control`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L463-L491`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L463-L491) (29 LOC)

```python
def add_control(self, *, name: str, interaction_mode: int, x: float, y: float, z: float, w: float) -> None
```

**Explanation:** Constructs an `InteractiveMarkerControl` with the given `name`, `interaction_mode`, and orientation quaternion `(x, y, z, w)` and appends it to `self.interactive_marker_message.controls`.

**Contract (Docstring):** Add a single interactive marker control for translation or rotation.

**Parameters:**
- `name`: `str` — Identifier for the control (e.g., "move_x", "rotate_z")
- `interaction_mode`: `int` — InteractiveMarkerControl mode (MOVE_AXIS or ROTATE_AXIS)
- `x`: `float` — X component of the control orientation quaternion
- `y`: `float` — Y component of the control orientation quaternion
- `z`: `float` — Z component of the control orientation quaternion
- `w`: `float` — W component of the control orientation quaternion

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.interactive_marker_message.controls.append`, `InteractiveMarkerControl`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:409 (KinematicChainMarker._add_movement_controls)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:417 (KinematicChainMarker._add_movement_controls)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:425 (KinematicChainMarker._add_movement_controls)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:438 (KinematicChainMarker._add_rotation_controls)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:446 (KinematicChainMarker._add_rotation_controls)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:454 (KinematicChainMarker._add_rotation_controls)`

#### `KinematicChainMarker.reset_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L493-L505`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py#L493-L505) (13 LOC)

```python
def reset_pose(self) -> None
```

**Explanation:** Reset the marker pose to the default identity position and orientation.

Sets position to origin and orientation to identity quaternion.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:291 (InteractiveMarkerNode.process_feedback)`
