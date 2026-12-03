[Master Index](../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.tools.joystick_e_stop`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py) (87 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 1 classes, 1 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements the `giskard_e_stop` ROS 2 safety node (`JoystickEStop`), which inspects `/joy` to determine button count, filters configured `button_ids`, and sends an all-zero `CancelGoal` request to `<giskard_node_name>/command/_action/cancel_goal` to immediately abort all active Giskard motions when any watched button is pressed.

> **Module docstring:** Joystick e-stop node for Giskard.

Needs one message to determine button count! :usage: ``ros2 run giskardpy_ros
joystick_e_stop` or `python3 joystick_e_stop.py`` :ros-param button_ids: Joystick
button indices that trigger the e-stop (default: all buttons).

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`JoystickEStop`](#class-joystickestop) (2 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py:L67-L83`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py#L67-L83) (17 LOC)

```python
def main(args=None)
```

**Explanation:** CLI entry point for the joystick emergency stop node: initializes `giskard_e_stop`, blocks on `/joy` for an initial `Joy` message to determine button count, declares and reads the `button_ids` parameter, instantiates `JoystickEStop`, and waits on the ROS spinner thread until shutdown.

**Contract (Docstring):** Initializes the node, reads the button_ids parameter, and starts the e-stop.

**Parameters:**
- `args` = `None`

**Implementation Details:**
- Key calls: `rclpy.shutdown`, `background_node.spinner_thread.join`, `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `background_node.get_node`, `JoystickEStop`, `background_node.get_node().get_parameter`, `background_node.get_node().declare_parameter`, `list`, `range` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py:87 (<module>)`

## Classes

### Class `JoystickEStop`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py:L20-L64`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py#L20-L64) | **Class references:** 1 prod, 0 test

Cancels all active Giskard goals on any monitored joystick button press.

#### `JoystickEStop.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py:L27-L42`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py#L27-L42) (16 LOC)

```python
def __init__(self, num_buttons: int, button_ids: list, giskard_node_name: str='giskard')
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `num_buttons`: `int` — Total number of buttons on the joystick.
- `button_ids`: `list` — Indices of buttons that trigger the e-stop.
- `giskard_node_name`: `str` = `'giskard'` — Name of the Giskard ROS 2 node.

**Implementation Details:**
- Mutates state: `self.button_filter`, `self.cancel_client`, `self.joy_sub`
- Key calls: `background_node.get_node().create_subscription`, `background_node.get_node`, `np.zeros`, `background_node.get_node().create_client`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `JoystickEStop.joy_cb`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py:L45-L64`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py#L45-L64) (20 LOC)

```python
@called_positionally
def joy_cb(self, joy_msg: Joy)
```

**Explanation:** Cancels all Giskard goals.

Called if any monitored button is pressed.

**Parameters:**
- `joy_msg`: `Joy`

**Implementation Details:**
- Key calls: `np.any`, `background_node.get_node().get_logger().warning`, `background_node.get_node().get_logger`, `background_node.get_node`, `np.argwhere(filtered_buttons).tolist`, `np.argwhere`, `self.cancel_client.service_is_ready`, `self.cancel_client.call_async`, `CancelGoal.Request`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py:41 (JoystickEStop.__init__)`
