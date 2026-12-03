[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.lidar`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/lidar.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/lidar.py) (38 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `SubscribedLidarSource`, a `LidarSource` adapter that feeds live `sensor_msgs.msg.LaserScan` messages from a ROS 2 topic into a `World` `Lidar` sensor.

## Contents

- **Classes:** [`SubscribedLidarSource`](#class-subscribedlidarsource) (2 methods)

## Classes

### Class `SubscribedLidarSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/lidar.py:L19-L38`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/lidar.py#L19-L38) | **Bases:** `LatestMessageSubscriber[LaserScan]`, `LidarSource` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 7 test

A source that reports what a real scanner publishes on a ROS 2 topic.

The scanner itself decides what it sweeps, so a reading carries the pattern the
received scan was taken with.

#### `SubscribedLidarSource.received_scan`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/lidar.py:L28-L35`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/lidar.py#L28-L35) (8 LOC)

```python
@property
def received_scan(self) -> LaserScan
```

**Explanation:** Read-only property returning `self.latest_message`.

**Returns:** `LaserScan` — The most recently received scan.

**Implementation Details:**
- Key calls: `NoLaserScanReceived`
- Raises: `NoLaserScanReceived` (If no scan has arrived yet.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/lidar.py:38 (SubscribedLidarSource.get_lidar_reading)`

#### `SubscribedLidarSource.get_lidar_reading`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/lidar.py:L37-L38`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/lidar.py#L37-L38) (2 LOC)

```python
def get_lidar_reading(self, lidar: Lidar) -> LidarReading
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `lidar`: `Lidar` — The lidar whose beams are read.

**Returns:** `LidarReading` — The most recent sweep of that lidar.

**Implementation Details:**
- Key calls: `LaserScanToSemDTConverter.convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 16)
- Overrides: `semantic_digital_twin.adapters.sensors.lidar.LidarSource.get_lidar_reading`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:136 (Lidar.get_lidar_reading)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:758 (HasLidar.get_lidar_reading)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:110 (test_the_mobile_base_reports_one_measurement_per_beam)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:119 (test_the_beams_are_expressed_in_the_lidars_own_frame)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:132 (test_a_lidar_in_a_furnished_world_measures_the_surfaces_around_it)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:195 (test_subscribed_source_reports_the_reading_of_its_latest_scan)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:208 (test_a_subscribed_source_reports_a_scan_without_changing_the_lidar)` (+11 more)
