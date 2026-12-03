[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.ros_frames`

- **Source:** [`robokudo/src/robokudo/utils/ros_frames.py`](../../../../../../robokudo/src/robokudo/utils/ros_frames.py) (55 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides `normalize_ros_frame_id` (stripping optional leading slashes and validating non-empty ROS frame names) and `find_bodies_for_ros_frame` (matching full or unprefixed `semantic_digital_twin` body names to a ROS TF frame ID).

> **Module docstring:** Normalize ROS frame identifiers and resolve their world bodies.

## Contents

- **Top-Level Functions:** [`normalize_ros_frame_id`](#normalize_ros_frame_id), [`find_bodies_for_ros_frame`](#find_bodies_for_ros_frame)

## Top-Level Functions

### `normalize_ros_frame_id`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/ros_frames.py:L19-L30`](../../../../../../robokudo/src/robokudo/utils/ros_frames.py#L19-L30) (12 LOC)

```python
def normalize_ros_frame_id(frame_id: str) -> str
```

**Explanation:** Return a frame identifier without ROS's optional leading slash.

**Parameters:**
- `frame_id`: `str` — ROS frame identifier to normalize.

**Returns:** `str` — Frame identifier with leading slashes removed.

**Implementation Details:**
- Key calls: `InvalidROSFrameId`, `frame_id.lstrip`
- Raises: `InvalidROSFrameId` (If normalization leaves an empty identifier.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:170 (CameraInterface.bind_world_T_camera)`, `robokudo/src/robokudo/io/camera_interface.py:171 (CameraInterface.bind_world_T_camera)`, `robokudo/src/robokudo/io/camera_interface.py:331 (CameraInterface.store_camera_observation)`, `robokudo/src/robokudo/io/camera_interface.py:379 (CameraInterface._resolve_or_create_camera)`, `robokudo/src/robokudo/io/camera_interface.py:471 (ROSCameraInterface.__init__)`, `robokudo/src/robokudo/io/camera_interface.py:479 (ROSCameraInterface.__init__)` (+6 more)
- Test references: `test/robokudo_test/test_ros_frames.py:26 (test_normalization_rejects_empty_ros_identifier)`

### `find_bodies_for_ros_frame`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/ros_frames.py:L36-L55`](../../../../../../robokudo/src/robokudo/utils/ros_frames.py#L36-L55) (20 LOC)

```python
def find_bodies_for_ros_frame(world: World, frame_id: str) -> list[Body]
```

**Explanation:** Find the bodies a ROS frame identifies: those whose full name, prefix included, is
the frame, or else those whose name without prefix is, as a robot driver publishes
the frames of a robot whose bodies carry its name as prefix.

**Parameters:**
- `world`: `World` — World containing the bodies to search.
- `frame_id`: `str` — ROS frame identifier, with or without leading slashes.

**Returns:** `list[Body]` — All bodies matching the normalized frame identifier.

**Implementation Details:**
- Key calls: `normalize_ros_frame_id`, `str`
- Raises: `InvalidROSFrameId` (If the frame identifier is empty.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:215 (CameraInterface._find_body_of_frame)`
- Test references: `test/robokudo_test/test_ros_frames.py:35 (test_body_lookup_rejects_empty_ros_identifier)`, `test/robokudo_test/test_ros_frames.py:62 (test_frame_names_the_body_of_its_full_name)`, `test/robokudo_test/test_ros_frames.py:75 (test_frame_without_a_prefix_names_the_prefixed_body_of_that_name)`, `test/robokudo_test/test_ros_frames.py:88 (test_frame_names_the_body_of_its_full_name_before_prefixed_ones)`, `test/robokudo_test/test_ros_frames.py:104 (test_frame_without_a_prefix_names_every_prefixed_body_of_that_name)`
