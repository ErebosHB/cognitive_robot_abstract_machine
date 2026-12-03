[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.lidar_reading`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/lidar_reading.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/lidar_reading.py) (39 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `LidarReading`, a dataclass packaging planar LiDAR range measurements and scan metadata produced by simulated or hardware range sensors.

## Contents

- **Classes:** [`LidarReading`](#class-lidarreading) (0 methods)

## Classes

### Class `LidarReading`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/lidar_reading.py:L18-L39`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/lidar_reading.py#L18-L39) | **Decorators:** `@dataclass` | **Class references:** 13 prod, 5 test

One sweep of a lidar, laid out like `sensor_msgs/LaserScan`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reference_frame` | `KinematicStructureEntity` | *(required)* | The frame the sweep was measured in. |
| `scan_pattern` | `ScanPattern` | *(required)* | The directions the sweep covered and the distances it could measure. |
| `ranges` | `npt.NDArray[np.float64]` | *(required)* | The distance each beam travelled before it hit a surface, in meters, ordered like the beams of `scan_pattern`.  A beam that hit nothing within the scan pattern's range measures `math.inf`. |

*No methods defined directly on this class (pure data/enum/marker class).*
