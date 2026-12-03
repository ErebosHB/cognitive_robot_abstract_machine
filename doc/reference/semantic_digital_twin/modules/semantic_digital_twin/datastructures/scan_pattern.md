[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.scan_pattern`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py) (90 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ScanPattern`, a validated dataclass specifying planar LiDAR/range-finder angular sweep bounds, angular increment, and min/max range limits used by ray-tracing sensors.

## Contents

- **Classes:** [`ScanPattern`](#class-scanpattern) (4 methods)

## Classes

### Class `ScanPattern`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py:L12-L90`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py#L12-L90) | **Decorators:** `@dataclass` | **Class references:** 16 prod, 12 test

The directions a lidar sweeps and the distances it can measure.

The beams lie in the xy plane of the scanner's frame, with the first beam at
`minimum_angle` measured from the x axis and rotating about the z axis, as
`sensor_msgs/LaserScan` defines it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_angle` | `float` | *(required)* | The angle of the first beam, in radians. |
| `maximum_angle` | `float` | *(required)* | The angle of the last beam, in radians. |
| `angle_increment` | `float` | *(required)* | The angle between two neighbouring beams, in radians. |
| `minimum_range` | `float` | *(required)* | The closest distance the scanner can measure, in meters. |
| `maximum_range` | `float` | *(required)* | The farthest distance the scanner can measure, in meters. |

#### `ScanPattern.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py:L46-L64`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py#L46-L64) (19 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates all geometric scan invariants on construction: `angle_increment > 0`, `maximum_angle >= minimum_angle`, `minimum_range >= 0`, and `maximum_range > minimum_range`, raising `InvalidScanPattern` with a descriptive reason on any violation.

**Implementation Details:**
- Key calls: `InvalidScanPattern`
- Raises: `InvalidScanPattern`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ScanPattern.beam_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py:L67-L74`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py#L67-L74) (8 LOC)

```python
@property
def beam_count(self) -> int
```

**Explanation:** Read-only property returning `int(round((self.maximum_angle - self.minimum_angle) / self.angle_increment)) + 1`.

**Returns:** `int` — How many beams one scan holds.

**Implementation Details:**
- Key calls: `int`, `round`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 2, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:292 (LaserScanToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:290 (LaserScanToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:57 (SimulatedLidarSource.get_lidar_reading)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:74 (SimulatedLidarSource.get_lidar_reading)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py:82 (ScanPattern.beam_angles)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:108 (test_the_mobile_base_reports_one_measurement_per_beam)`, `test/semantic_digital_twin_test/test_sensors/test_lidar.py:168 (test_beam_directions_cover_the_pattern_from_its_minimum_to_its_maximum_angle)`, `test/semantic_digital_twin_test/test_sensors/test_lidar.py:262 (test_simulated_source_returns_one_range_per_beam)`

#### `ScanPattern.beam_angles`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py:L77-L82`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py#L77-L82) (6 LOC)

```python
@property
def beam_angles(self) -> npt.NDArray[np.float64]
```

**Explanation:** Read-only property returning `self.minimum_angle + np.arange(self.beam_count) * self.angle_increment`.

**Returns:** `npt.NDArray[np.float64]` — The angle of every beam, in radians, ordered from `minimum_angle` outwards.

**Implementation Details:**
- Key calls: `np.arange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py:89 (ScanPattern.beam_directions)`

#### `ScanPattern.beam_directions`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py:L85-L90`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/scan_pattern.py#L85-L90) (6 LOC)

```python
@property
def beam_directions(self) -> npt.NDArray[np.float64]
```

**Explanation:** Read-only property returning `np.column_stack((np.cos(angles), np.sin(angles), np.zeros_like(angles)))`.

**Returns:** `npt.NDArray[np.float64]` — A unit vector along every beam, one per row, in the scanner's frame.

**Implementation Details:**
- Key calls: `np.column_stack`, `np.cos`, `np.sin`, `np.zeros_like`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:55 (SimulatedLidarSource.get_lidar_reading)`
- Test references: `test/semantic_digital_twin_test/test_sensors/test_lidar.py:166 (test_beam_directions_cover_the_pattern_from_its_minimum_to_its_maximum_angle)`
