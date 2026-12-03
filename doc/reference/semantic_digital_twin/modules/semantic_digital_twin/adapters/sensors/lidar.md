[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.sensors.lidar`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py) (177 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Defines the abstract `LidarSource` interface, `SimulatedLidarSource`, and the `Lidar` sensor adapter bridging scan sources into `World`.

## Contents

- **Classes:** [`LidarSource`](#class-lidarsource) (1 methods), [`SimulatedLidarSource`](#class-simulatedlidarsource) (2 methods), [`Lidar`](#class-lidar) (8 methods)

## Classes

### Class `LidarSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L33-L43`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L33-L43) | **Bases:** `InputSource`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 15 prod, 6 test

Where the readings of a lidar come from, either the world or a real scanner.

#### `LidarSource.get_lidar_reading`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L39-L43`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L39-L43) (5 LOC)

```python
@abstractmethod
def get_lidar_reading(self, lidar: Lidar) -> LidarReading
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `lidar`: `Lidar` — The lidar whose beams are read.

**Returns:** `LidarReading` — The most recent sweep of that lidar.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 16)
- Overridden by: `semantic_digital_twin.adapters.ros.lidar.SubscribedLidarSource.get_lidar_reading`, `semantic_digital_twin.adapters.sensors.lidar.SimulatedLidarSource.get_lidar_reading`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:136 (Lidar.get_lidar_reading)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:758 (HasLidar.get_lidar_reading)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:110 (test_the_mobile_base_reports_one_measurement_per_beam)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:119 (test_the_beams_are_expressed_in_the_lidars_own_frame)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:132 (test_a_lidar_in_a_furnished_world_measures_the_surfaces_around_it)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:195 (test_subscribed_source_reports_the_reading_of_its_latest_scan)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:208 (test_a_subscribed_source_reports_a_scan_without_changing_the_lidar)` (+11 more)

### Class `SimulatedLidarSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L47-L101`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L47-L101) | **Bases:** `LidarSource` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 8 test

A source that measures the world's collision geometry by casting a ray along every
beam of the lidar's scan pattern.

#### `SimulatedLidarSource.get_lidar_reading`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L53-L76`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L53-L76) (24 LOC)

```python
def get_lidar_reading(self, lidar: Lidar) -> LidarReading
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `lidar`: `Lidar` — The lidar whose beams are read.

**Returns:** `LidarReading` — The most recent sweep of that lidar.

**Implementation Details:**
- Key calls: `LidarReading`, `self._nearest_hit_per_beam`, `lidar.root._world.ray_tracer.ray_test`, `np.tile`, `lidar.root.global_transform.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 16)
- Overrides: `semantic_digital_twin.adapters.sensors.lidar.LidarSource.get_lidar_reading`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:136 (Lidar.get_lidar_reading)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:758 (HasLidar.get_lidar_reading)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:110 (test_the_mobile_base_reports_one_measurement_per_beam)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:119 (test_the_beams_are_expressed_in_the_lidars_own_frame)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:132 (test_a_lidar_in_a_furnished_world_measures_the_surfaces_around_it)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:195 (test_subscribed_source_reports_the_reading_of_its_latest_scan)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:208 (test_a_subscribed_source_reports_a_scan_without_changing_the_lidar)` (+11 more)

#### `SimulatedLidarSource._nearest_hit_per_beam`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L78-L101`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L78-L101) (24 LOC)

```python
def _nearest_hit_per_beam(self, points: npt.NDArray[np.float64], index_ray: npt.NDArray[np.int_], world_P_lidar: npt.NDArray[np.float64], beam_count: int) -> npt.NDArray[np.float64]
```

**Explanation:** Reduces the hits of a ray test to the one distance each beam measures.

> **Note:** A beam can meet several surfaces, and the ray test does not order its
    hits, so the closest one is picked explicitly.

**Parameters:**
- `points`: `npt.NDArray[np.float64]` — The positions where the beams met a surface.
- `index_ray`: `npt.NDArray[np.int_]` — The beam each of those positions belongs to.
- `world_P_lidar`: `npt.NDArray[np.float64]` — The origin of every beam.
- `beam_count`: `int` — How many beams were cast.

**Returns:** `npt.NDArray[np.float64]` — The distance of the closest hit per beam, and `numpy.inf` for beams that hit nothing.

**Implementation Details:**
- Key calls: `np.minimum.at`, `np.linalg.norm`, `np.full`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:73 (SimulatedLidarSource.get_lidar_reading)`

### Class `Lidar`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L108-L177`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L108-L177) | **Bases:** `Sensor`, `AbstractRobotPart`, `HasInputSource[LidarSource]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 12 prod, 7 test

A lidar is a sensor that measures the distance to the surfaces around it along a fan
of beams.

Subclasses state where they are mounted, and a source decides whether the readings
are measured in the world or received from a real scanner.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scan_pattern` | `ScanPattern` | `field(kw_only=True)` | The directions this lidar sweeps and the distances it can measure. |
| `source` | `TGenericInputSource` | `field(default_factory=SimulatedLidarSource, kw_only=True)` | Where the readings of this lidar come from. |

#### `Lidar.get_lidar_reading`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L129-L136`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L129-L136) (8 LOC)

```python
def get_lidar_reading(self) -> LidarReading
```

**Explanation:** Implementation defined in source.

**Returns:** `LidarReading` — The most recent sweep of this lidar.

**Implementation Details:**
- Key calls: `self.source.get_lidar_reading`, `MissingInputSourceError`
- Raises: `MissingInputSourceError` (If nothing says where the readings come from.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 16)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:758 (HasLidar.get_lidar_reading)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:110 (test_the_mobile_base_reports_one_measurement_per_beam)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:119 (test_the_beams_are_expressed_in_the_lidars_own_frame)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:132 (test_a_lidar_in_a_furnished_world_measures_the_surfaces_around_it)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:195 (test_subscribed_source_reports_the_reading_of_its_latest_scan)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:208 (test_a_subscribed_source_reports_a_scan_without_changing_the_lidar)` (+11 more)

#### `Lidar.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L138-L139`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L138-L139) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `Lidar.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L141-L142`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L141-L142) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `Lidar.simulated_source`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L145-L146`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L145-L146) (2 LOC)

```python
@classmethod
def simulated_source(cls) -> LidarSource
```

**Explanation:** Implementation defined in source.

**Returns:** `LidarSource` — The source reading this part from the world it stands in.

**Implementation Details:**
- Key calls: `SimulatedLidarSource`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.simulated_source`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:171 (Lidar.with_simulated_source)`

#### `Lidar.real_source`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L148-L151`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L148-L151) (4 LOC)

```python
def real_source(self, node: Node) -> LidarSource
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `Node` — The ros node the messages are received on.

**Returns:** `LidarSource` — The source reading this part from the robot itself, on the topic this part declares.

**Implementation Details:**
- Key calls: `SubscribedLidarSource`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasInputSource.real_source) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.real_source`

#### `Lidar.with_source`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L155-L163`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L155-L163) (9 LOC)

```python
@classmethod
@abstractmethod
def with_source(cls, robot_root: KinematicStructureEntity, source: LidarSource) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `robot_root`: `KinematicStructureEntity` — The root of the robot carrying this lidar.
- `source`: `LidarSource` — Where the readings come from, such as a real scanner on a topic.

**Returns:** `Self` — This lidar, mounted on the body and sweeping the pattern its robot description declares.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.robots.hsrb.HSRBBaseLidar.with_source`, `semantic_digital_twin.robots.pr2.PR2BaseLidar.with_source`, `semantic_digital_twin.robots.stretch.StretchBaseLidar.with_source`, `semantic_digital_twin.robots.tiago.TiagoBaseLidar.with_source`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:171 (Lidar.with_simulated_source)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:161 (subscribed_lidar)`

#### `Lidar.with_simulated_source`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L166-L171`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L166-L171) (6 LOC)

```python
@classmethod
def with_simulated_source(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `robot_root`: `KinematicStructureEntity` — The root of the robot carrying this lidar.

**Returns:** `Self` — This lidar, measuring the world it stands in.

**Implementation Details:**
- Key calls: `cls.with_source`, `cls.simulated_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:177 (Lidar.setup_default_configuration_in_world_below_robot_root)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:92 (test_the_lidar_sweeps_the_pattern_its_description_declares)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:169 (test_a_lidar_switched_onto_its_robot_listens_on_the_given_topic)`, `test/semantic_digital_twin_test/test_sensors/test_lidar.py:338 (test_a_lidar_is_built_where_its_own_class_mounts_it)`, `test/semantic_digital_twin_test/test_sensors/test_lidar.py:347 (test_a_lidar_built_with_a_simulated_source_measures_the_world)`, `test/semantic_digital_twin_test/test_sensors/test_lidar.py:364 (test_a_lidar_is_not_read_from_a_source_of_another_kind)`

#### `Lidar.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:L174-L177`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py#L174-L177) (4 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls.with_simulated_source(robot_root)`.

**Implementation Details:**
- Key calls: `cls.with_simulated_source`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_sensors/test_lidar.py:355 (test_a_lidar_annotated_from_a_robot_description_measures_the_world)`
