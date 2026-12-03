[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.control_loop_experiments.scenarios`

- **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py) (800 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 13 classes, 0 top-level functions, 37 total functions/methods (37 active, 0 test-only, 0 unreferenced)

## Overview

Defines the PR2 test harness (`BenchmarkRobot`, `RealTimeStandAloneRobotInterfaceConfig`, `IsolatedBenchmarkSession`, `ScenarioRunner`, `PlotterMode`) and six benchmark motion scenarios (`BENCHMARK_SCENARIOS`): `CartesianGoalScenario`, `CollisionAvoidanceScenario`, `ApartmentDrivingScenario`, `KitchenPointingScenario`, `LongSequenceScenario`, and `DeeplyNestedCascadeScenario`. Exercises Giskard's standalone real-time control loop across empty worlds, collision-avoidance boxes, full IAI apartment/kitchen URDFs, multi-task parallel pointing, and deeply nested Cramph statecharts.

> **Module docstring:** The robot and the scenarios whose control loop the benchmark measures.

## Contents

- **Classes:** [`PlotterMode`](#class-plottermode) (1 methods), [`RealTimeStandAloneRobotInterfaceConfig`](#class-realtimestandalonerobotinterfaceconfig) (1 methods), [`BenchmarkRobot`](#class-benchmarkrobot) (5 methods), [`BenchmarkScenarioName`](#class-benchmarkscenarioname) (0 methods), [`BenchmarkScenario`](#class-benchmarkscenario) (4 methods), [`CartesianGoalScenario`](#class-cartesiangoalscenario) (3 methods), [`CollisionAvoidanceScenario`](#class-collisionavoidancescenario) (4 methods), [`ApartmentDrivingScenario`](#class-apartmentdrivingscenario) (4 methods), [`KitchenPointingScenario`](#class-kitchenpointingscenario) (4 methods), [`LongSequenceScenario`](#class-longsequencescenario) (3 methods), [`DeeplyNestedCascadeScenario`](#class-deeplynestedcascadescenario) (4 methods), [`IsolatedBenchmarkSession`](#class-isolatedbenchmarksession) (2 methods), [`ScenarioRunner`](#class-scenariorunner) (2 methods)

## Classes

### Class `PlotterMode`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L75-L98`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L75-L98) | **Bases:** `StrEnum` | **Class references:** 13 prod, 10 test

Whether Giskard records the trajectory of the motion while it is measured.

Recording costs time in every cycle, so the same motion is measured under both modes
to show what it costs.

#### `PlotterMode.debug_output`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L94-L98`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L94-L98) (5 LOC)

```python
@property
def debug_output(self) -> DebugOutput
```

**Explanation:** Read-only property returning `DebugOutput(plots_trajectory=self is PlotterMode.DEBUG)`.

**Returns:** `DebugOutput` — What the measured goal asks Giskard to produce to debug it.

**Implementation Details:**
- Key calls: `DebugOutput`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:790 (ScenarioRunner._execute)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:206 (test_only_the_debug_mode_asks_for_the_trajectory_plot)`

### Class `RealTimeStandAloneRobotInterfaceConfig`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L105-L115`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L105-L115) | **Bases:** `StandAloneRobotInterfaceConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Simulates the motion in place, at the pace a robot is commanded at.

#### `RealTimeStandAloneRobotInterfaceConfig.create_pacer`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L110-L115`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L110-L115) (6 LOC)

```python
def create_pacer(self) -> Pacer
```

**Explanation:** Unlike `StandAloneRobotInterfaceConfig.create_pacer`, holds a simulated
motion to real time as well.

**Returns:** `Pacer` — Returns `RealTimePacer()`.

**Implementation Details:**
- Key calls: `RealTimePacer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.robot_interface_config.RobotInterfaceConfig.create_pacer) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.StandAloneRobotInterfaceConfig.create_pacer`, `giskardpy.middleware.ros2.robot_interface_config.RobotInterfaceConfig.create_pacer`

### Class `BenchmarkRobot`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L119-L282`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L119-L282) | **Bases:** `GiskardTester` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 20 prod, 5 test

A PR2 that runs its motions in place at the pace of a real robot, so the control
loop is measured without a simulator or hardware in between.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_frequency` | `float` | `field(kw_only=True)` | Frequency the controller is discretized for, in hertz. |
| `default_joint_state` | `ClassVar[dict[str, float]]` | `{PR2Joint.RIGHT_ELBOW_FLEX: -0.15, PR2Joint.RIGHT_FOREARM_ROLL: 0, PR2Joint.RIGHT_SHOULDER_LIFT: 0, PR2Joint.RIGHT_SHOULDER_PAN: 0, PR2Joint.RIGHT_UPPER_ARM_ROLL: 0, PR2Joint.RIGHT_WRIST_FLEX: -0.10001, PR2Joint.RIGHT_WRIST_ROLL: 0, PR2Joint.LEFT_ELBOW_FLEX: -0.15, PR2Joint.LEFT_FOREARM_ROLL: 0, PR2Joint.LEFT_SHOULDER_LIFT: 0, PR2Joint.LEFT_SHOULDER_PAN: 0, PR2Joint.LEFT_UPPER_ARM_ROLL: 0, PR2Joint.LEFT_WRIST_FLEX: -0.10001, PR2Joint.LEFT_WRIST_ROLL: 0, PR2Joint.TORSO_LIFT: 0.2, PR2Joint.HEAD_PAN: 0, PR2Joint.HEAD_TILT: 0, PR2Joint.LEFT_GRIPPER_LEFT_FINGER: 0.55, PR2Joint.RIGHT_GRIPPER_LEFT_FINGER: 0.55}` | The neutral configuration the arms start from. |
| `better_pose` | `ClassVar[dict[str, float]]` | `{PR2Joint.RIGHT_SHOULDER_PAN: -1.7125, PR2Joint.RIGHT_SHOULDER_LIFT: -0.25672, PR2Joint.RIGHT_UPPER_ARM_ROLL: -1.46335, PR2Joint.RIGHT_ELBOW_FLEX: -2.12, PR2Joint.RIGHT_FOREARM_ROLL: 1.76632, PR2Joint.RIGHT_WRIST_FLEX: -0.10001, PR2Joint.RIGHT_WRIST_ROLL: 0.05106, PR2Joint.LEFT_SHOULDER_PAN: 1.9652, PR2Joint.LEFT_SHOULDER_LIFT: -0.26499, PR2Joint.LEFT_UPPER_ARM_ROLL: 1.3837, PR2Joint.LEFT_ELBOW_FLEX: -2.12, PR2Joint.LEFT_FOREARM_ROLL: 16.99, PR2Joint.LEFT_WRIST_FLEX: -0.10001, PR2Joint.LEFT_WRIST_ROLL: 0, PR2Joint.TORSO_LIFT: 0.2, PR2Joint.LEFT_GRIPPER_LEFT_FINGER: 0.55, PR2Joint.RIGHT_GRIPPER_LEFT_FINGER: 0.55, PR2Joint.HEAD_PAN: 0, PR2Joint.HEAD_TILT: 0}` | The configuration with the arms tucked in, used when the robot has to drive around. |
| `pocky_pose` | `ClassVar[dict[str, float]]` | `{PR2Joint.RIGHT_ELBOW_FLEX: -1.29610152504, PR2Joint.RIGHT_FOREARM_ROLL: -0.0301682323805, PR2Joint.RIGHT_SHOULDER_LIFT: 1.20324921318, PR2Joint.RIGHT_SHOULDER_PAN: -0.73456435706, PR2Joint.RIGHT_UPPER_ARM_ROLL: -0.70790051778, PR2Joint.RIGHT_WRIST_FLEX: -0.10001, PR2Joint.RIGHT_WRIST_ROLL: 0.258268529825, PR2Joint.LEFT_ELBOW_FLEX: -1.29610152504, PR2Joint.LEFT_FOREARM_ROLL: 0.0301682323805, PR2Joint.LEFT_SHOULDER_LIFT: 1.20324921318, PR2Joint.LEFT_SHOULDER_PAN: 0.73456435706, PR2Joint.LEFT_UPPER_ARM_ROLL: 0.70790051778, PR2Joint.LEFT_WRIST_FLEX: -0.1001, PR2Joint.LEFT_WRIST_ROLL: -0.258268529825, PR2Joint.TORSO_LIFT: 0.2, PR2Joint.HEAD_PAN: 0, PR2Joint.HEAD_TILT: 0, PR2Joint.LEFT_GRIPPER_LEFT_FINGER: 0.55, PR2Joint.RIGHT_GRIPPER_LEFT_FINGER: 0.55}` | The configuration with both arms stretched out in front of the robot. |

#### `BenchmarkRobot.setup_giskard`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L205-L215`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L205-L215) (11 LOC)

```python
def setup_giskard(self) -> Giskard
```

**Explanation:** Implementation defined in source.

**Returns:** `Giskard` — The Giskard to test, not yet set up.

**Implementation Details:**
- Key calls: `Giskard`, `WorldSpecification`, `RobotSpecification.specify_real_robot`, `RealTimeStandAloneRobotInterfaceConfig`, `GiskardServerConfig`, `QPControllerConfig`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.giskard_tester.GiskardTester.setup_giskard) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.giskard_tester.GiskardTester.setup_giskard`

#### `BenchmarkRobot.control_delta_time`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L218-L226`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L218-L226) (9 LOC)

```python
@property
def control_delta_time(self) -> float
```

**Explanation:** Seconds one control cycle may take before the robot is commanded too late.

**Returns:** `float` — The length of one control cycle in seconds.

**Implementation Details:**
- Key calls: `self.giskard.executor.context.require_extension(extension_type=MotionControlContext).qp_controller_config.control_time_s`, `self.giskard.executor.context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:775 (ScenarioRunner.run)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:331 (TestControlLoopPacing.test_the_control_loop_is_paced_at_one_cycle_per_control_time_step)`

#### `BenchmarkRobot.get_kinematic_structure_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L228-L235`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L228-L235) (8 LOC)

```python
def get_kinematic_structure_entity(self, *, name: str) -> KinematicStructureEntity
```

**Explanation:** The kinematic structure entity of the given name.

**Parameters:**
- `name`: `str` — Name of the kinematic structure entity in the world.

**Returns:** `KinematicStructureEntity` — The entity registered under that name.

**Implementation Details:**
- Key calls: `self.api.world.get_kinematic_structure_entity_by_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (16 sites) (cross-pkg: 0, intra-pkg: 16, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:357 (CartesianGoalScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:363 (CartesianGoalScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:398 (CollisionAvoidanceScenario.prepare)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:408 (CollisionAvoidanceScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:464 (ApartmentDrivingScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:470 (ApartmentDrivingScenario.build_motion_statechart)` (+10 more)

#### `BenchmarkRobot.teleport_to_configuration`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L237-L270`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L237-L270) (34 LOC)

```python
def teleport_to_configuration(self, *, joint_state: dict[str, float]) -> None
```

**Explanation:** Resets the standalone PR2 robot to a deterministic initial joint configuration (`joint_state`) and origin odometry before a benchmark scenario runs. Builds a small `Statechart` containing `SetSeedConfiguration` (and `SetOdometry` at world root if `has_odometry_joint()` is true), triggers `EndMotion` once both observe true via `logic_and`, and compiles and executes it through `self.api`.

**Contract (Docstring):** Teleport the robot into the given configuration and reset its odometry.

This runs as a motion of its own, so the measured motion starts from a defined
state.

**Parameters:**
- `joint_state`: `dict[str, float]` — Target position for each connection, by connection name.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.api.execute`, `self.api.compile`, `motion_statechart.add_node`, `EndMotion`, `self.has_odometry_joint`, `SetOdometry`, `HomogeneousTransformationMatrix`, `logic_and`, `SetSeedConfiguration`, `JointState.from_mapping` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:769 (ScenarioRunner.run)`

#### `BenchmarkRobot.add_environment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L272-L282`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L272-L282) (11 LOC)

```python
def add_environment(self, *, name: str, package_path: str, pose: Pose) -> None
```

**Explanation:** Load a whole environment into the world, which grows the cost of forward
kinematics and collision checking.

**Parameters:**
- `name`: `str` — Name the environment is added under.
- `package_path`: `str` — Package path of the xacro or urdf describing the environment.
- `pose`: `Pose` — Where the environment is placed in the world.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_urdf_to_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:455 (ApartmentDrivingScenario.prepare)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:497 (KitchenPointingScenario.prepare)`

### Class `BenchmarkScenarioName`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L288-L298`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L288-L298) | **Bases:** `StrEnum` | **Class references:** 13 prod, 0 test

The names the scenarios are reported under.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BenchmarkScenario`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L302-L337`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L302-L337) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 8 prod, 0 test

One motion whose control loop is measured.

#### `BenchmarkScenario.name`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L309-L312`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L309-L312) (4 LOC)

```python
@classproperty
@abstractmethod
def name(cls) -> BenchmarkScenarioName
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `BenchmarkScenarioName` — The name the scenario is reported under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.control_loop_experiments.scenarios.CartesianGoalScenario.name`, `experiments.control_loop_experiments.scenarios.CollisionAvoidanceScenario.name`, `experiments.control_loop_experiments.scenarios.ApartmentDrivingScenario.name`, `experiments.control_loop_experiments.scenarios.KitchenPointingScenario.name`, `experiments.control_loop_experiments.scenarios.LongSequenceScenario.name`, `experiments.control_loop_experiments.scenarios.DeeplyNestedCascadeScenario.name`
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:775 (ScenarioRunner.run)`

#### `BenchmarkScenario.seed_joint_state`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L315-L321`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L315-L321) (7 LOC)

```python
@abstractmethod
def seed_joint_state(self, robot: BenchmarkRobot) -> dict[str, float]
```

**Explanation:** The configuration the robot is teleported into before the motion starts.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `dict[str, float]` — Target position for each connection, by connection name.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.control_loop_experiments.scenarios.CartesianGoalScenario.seed_joint_state`, `experiments.control_loop_experiments.scenarios.CollisionAvoidanceScenario.seed_joint_state`, `experiments.control_loop_experiments.scenarios.ApartmentDrivingScenario.seed_joint_state`, `experiments.control_loop_experiments.scenarios.KitchenPointingScenario.seed_joint_state`, `experiments.control_loop_experiments.scenarios.LongSequenceScenario.seed_joint_state`, `experiments.control_loop_experiments.scenarios.DeeplyNestedCascadeScenario.seed_joint_state`
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:770 (ScenarioRunner.run)`

#### `BenchmarkScenario.prepare`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L323-L328`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L323-L328) (6 LOC)

```python
def prepare(self, robot: BenchmarkRobot) -> None
```

**Explanation:** Put everything the motion needs into the world before it is measured.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.control_loop_experiments.scenarios.CollisionAvoidanceScenario.prepare`, `experiments.control_loop_experiments.scenarios.ApartmentDrivingScenario.prepare`, `experiments.control_loop_experiments.scenarios.KitchenPointingScenario.prepare`
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:772 (ScenarioRunner.run)`

#### `BenchmarkScenario.build_motion_statechart`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L331-L337`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L331-L337) (7 LOC)

```python
@abstractmethod
def build_motion_statechart(self, robot: BenchmarkRobot) -> Statechart
```

**Explanation:** Describe the motion that is measured.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `Statechart` — The statechart describing the measured motion.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.control_loop_experiments.scenarios.CartesianGoalScenario.build_motion_statechart`, `experiments.control_loop_experiments.scenarios.CollisionAvoidanceScenario.build_motion_statechart`, `experiments.control_loop_experiments.scenarios.ApartmentDrivingScenario.build_motion_statechart`, `experiments.control_loop_experiments.scenarios.KitchenPointingScenario.build_motion_statechart`, `experiments.control_loop_experiments.scenarios.LongSequenceScenario.build_motion_statechart`, `experiments.control_loop_experiments.scenarios.DeeplyNestedCascadeScenario.build_motion_statechart`
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:773 (ScenarioRunner.run)`

### Class `CartesianGoalScenario`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L341-L375`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L341-L375) | **Bases:** `BenchmarkScenario` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Moves one gripper backwards, with nothing else active.

The cheapest motion Giskard can run: no collision checking and a world holding
nothing but the robot.

#### `CartesianGoalScenario.name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L350-L351`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L350-L351) (2 LOC)

```python
@classproperty
def name(cls) -> BenchmarkScenarioName
```

**Explanation:** Class-level property returning `BenchmarkScenarioName.CARTESIAN_GOAL_ONE_END_EFFECTOR`.

**Returns:** `BenchmarkScenarioName` — The name the scenario is reported under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/scenarios.py:684 (<module>)`

#### `CartesianGoalScenario.seed_joint_state`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L353-L354`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L353-L354) (2 LOC)

```python
def seed_joint_state(self, robot: BenchmarkRobot) -> dict[str, float]
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`):** The configuration the robot is teleported into before the motion starts.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `dict[str, float]` — Target position for each connection, by connection name.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`

#### `CartesianGoalScenario.build_motion_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L356-L375`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L356-L375) (20 LOC)

```python
def build_motion_statechart(self, robot: BenchmarkRobot) -> Statechart
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`):** Describe the motion that is measured.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `Statechart` — The statechart describing the measured motion.

**Implementation Details:**
- Key calls: `motion_statechart.add_node`, `EndMotion.when_true`, `CartesianPose`, `KinematicChain`, `robot.get_kinematic_structure_entity`, `HomogeneousTransformationMatrix.from_xyz_quaternion`, `Statechart`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`

### Class `CollisionAvoidanceScenario`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L379-L438`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L379-L438) | **Bases:** `BenchmarkScenario` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Reaches around a table sized box, so collisions are checked in every cycle.

#### `CollisionAvoidanceScenario.name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L385-L386`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L385-L386) (2 LOC)

```python
@classproperty
def name(cls) -> BenchmarkScenarioName
```

**Explanation:** Class-level property returning `BenchmarkScenarioName.AVOID_COLLISION_GO_AROUND_CORNER`.

**Returns:** `BenchmarkScenarioName` — The name the scenario is reported under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/scenarios.py:684 (<module>)`

#### `CollisionAvoidanceScenario.seed_joint_state`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L388-L389`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L388-L389) (2 LOC)

```python
def seed_joint_state(self, robot: BenchmarkRobot) -> dict[str, float]
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`):** The configuration the robot is teleported into before the motion starts.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `dict[str, float]` — Target position for each connection, by connection name.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`

#### `CollisionAvoidanceScenario.prepare`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L391-L400`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L391-L400) (10 LOC)

```python
def prepare(self, robot: BenchmarkRobot) -> None
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.prepare`):** Put everything the motion needs into the world before it is measured.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `None`

**Implementation Details:**
- Key calls: `robot.add_box_to_world`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `robot.get_kinematic_structure_entity`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.prepare) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.prepare`

#### `CollisionAvoidanceScenario.build_motion_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L402-L438`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L402-L438) (37 LOC)

```python
def build_motion_statechart(self, robot: BenchmarkRobot) -> Statechart
```

**Explanation:** Constructs the `avoid_collision_go_around_corner` Giskard motion `Statechart` for reaching around a 1 m cube obstacle. Combines a `CartesianPose` target for `r_gripper_tool_frame` in `robot.default_root`, an `UpdateTemporaryCollisionRules` node enabling `AvoidExternalCollisions` (0.1 m buffer zone), an `ExternalCollisionAvoidance` task, a `LocalMinimumReached` monitor, and `EndMotion.when_true`.

**Inherited Contract (`experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`):** Describe the motion that is measured.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `Statechart` — The statechart describing the measured motion.

**Implementation Details:**
- Key calls: `motion_statechart.add_node`, `EndMotion.when_true`, `LocalMinimumReached`, `ExternalCollisionAvoidance`, `UpdateTemporaryCollisionRules`, `AvoidExternalCollisions`, `CartesianPose`, `KinematicChain`, `robot.get_kinematic_structure_entity`, `Pose.from_xyz_axis_angle` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`

### Class `ApartmentDrivingScenario`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L442-L479`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L442-L479) | **Bases:** `BenchmarkScenario` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Drives the base two meters through a fully loaded apartment.

#### `ApartmentDrivingScenario.name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L448-L449`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L448-L449) (2 LOC)

```python
@classproperty
def name(cls) -> BenchmarkScenarioName
```

**Explanation:** Class-level property returning `BenchmarkScenarioName.DRIVE_INTO_APARTMENT`.

**Returns:** `BenchmarkScenarioName` — The name the scenario is reported under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/scenarios.py:684 (<module>)`

#### `ApartmentDrivingScenario.seed_joint_state`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L451-L452`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L451-L452) (2 LOC)

```python
def seed_joint_state(self, robot: BenchmarkRobot) -> dict[str, float]
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`):** The configuration the robot is teleported into before the motion starts.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `dict[str, float]` — Target position for each connection, by connection name.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`

#### `ApartmentDrivingScenario.prepare`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L454-L461`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L454-L461) (8 LOC)

```python
def prepare(self, robot: BenchmarkRobot) -> None
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.prepare`):** Put everything the motion needs into the world before it is measured.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `None`

**Implementation Details:**
- Key calls: `robot.add_environment`, `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.prepare) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.prepare`

#### `ApartmentDrivingScenario.build_motion_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L463-L479`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L463-L479) (17 LOC)

```python
def build_motion_statechart(self, robot: BenchmarkRobot) -> Statechart
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`):** Describe the motion that is measured.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `Statechart` — The statechart describing the measured motion.

**Implementation Details:**
- Key calls: `motion_statechart.add_node`, `EndMotion.when_true`, `CartesianPose`, `KinematicChain`, `robot.get_kinematic_structure_entity`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Statechart`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`

### Class `KitchenPointingScenario`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L483-L563`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L483-L563) | **Bases:** `BenchmarkScenario` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Drives through a kitchen while keeping the camera on a fridge handle and folding the
arms, so several tasks run at once in a large world.

#### `KitchenPointingScenario.name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L490-L491`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L490-L491) (2 LOC)

```python
@classproperty
def name(cls) -> BenchmarkScenarioName
```

**Explanation:** Class-level property returning `BenchmarkScenarioName.POINTING_KITCHEN`.

**Returns:** `BenchmarkScenarioName` — The name the scenario is reported under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/scenarios.py:684 (<module>)`

#### `KitchenPointingScenario.seed_joint_state`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L493-L494`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L493-L494) (2 LOC)

```python
def seed_joint_state(self, robot: BenchmarkRobot) -> dict[str, float]
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`):** The configuration the robot is teleported into before the motion starts.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `dict[str, float]` — Target position for each connection, by connection name.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`

#### `KitchenPointingScenario.prepare`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L496-L501`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L496-L501) (6 LOC)

```python
def prepare(self, robot: BenchmarkRobot) -> None
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.prepare`):** Put everything the motion needs into the world before it is measured.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `None`

**Implementation Details:**
- Key calls: `robot.add_environment`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.prepare) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.prepare`

#### `KitchenPointingScenario.build_motion_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L503-L563`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L503-L563) (61 LOC)

```python
def build_motion_statechart(self, robot: BenchmarkRobot) -> Statechart
```

**Explanation:** Constructs the `pointing_kitchen` Giskard motion `Statechart` inside the full `iai_kitchen` URDF world. Computes the fridge handle position via forward kinematics and builds a `Sequence` that first aims `head_mount_kinect_rgb_link` at the handle with `Pointing`, then executes a `Parallel` composite combining continuous camera `Pointing`, a 2 m / 1 rad base `CartesianPose` drive, and a `JointPositionList` arm tuck (excluding head joints), terminating on `EndMotion.when_true(sequence)`.

**Inherited Contract (`experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`):** Describe the motion that is measured.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `Statechart` — The statechart describing the measured motion.

**Implementation Details:**
- Key calls: `motion_statechart.add_node`, `EndMotion.when_true`, `Sequence`, `Pointing`, `KinematicChain`, `Parallel`, `CartesianPose`, `robot.get_kinematic_structure_entity`, `HomogeneousTransformationMatrix.from_xyz_axis_angle`, `Vector3.Z` (+6 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`

### Class `LongSequenceScenario`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L567-L609`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L567-L609) | **Bases:** `BenchmarkScenario` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Reaches a chain of waypoints with both grippers while avoiding self collisions.

The motion is long on purpose: a short goal cannot say whether the cycle time is
stable, and this one runs long enough for the tail of the distribution to mean
something.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `waypoint_offsets` | `ClassVar[list[float]]` | `[-0.15, 0.15, -0.2, 0.2, -0.1, 0.1]` | How far along x each waypoint moves the gripper, relative to the one before. |

#### `LongSequenceScenario.name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L577-L578`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L577-L578) (2 LOC)

```python
@classproperty
def name(cls) -> BenchmarkScenarioName
```

**Explanation:** Class-level property returning `BenchmarkScenarioName.LONG_SEQUENCE`.

**Returns:** `BenchmarkScenarioName` — The name the scenario is reported under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/scenarios.py:684 (<module>)`

#### `LongSequenceScenario.seed_joint_state`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L580-L581`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L580-L581) (2 LOC)

```python
def seed_joint_state(self, robot: BenchmarkRobot) -> dict[str, float]
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`):** The configuration the robot is teleported into before the motion starts.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `dict[str, float]` — Target position for each connection, by connection name.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`

#### `LongSequenceScenario.build_motion_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L588-L609`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L588-L609) (22 LOC)

```python
def build_motion_statechart(self, robot: BenchmarkRobot) -> Statechart
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`):** Describe the motion that is measured.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `Statechart` — The statechart describing the measured motion.

**Implementation Details:**
- Key calls: `motion_statechart.add_node`, `EndMotion.when_true`, `SelfCollisionAvoidance`, `Sequence`, `Statechart`, `CartesianPose`, `KinematicChain`, `robot.get_kinematic_structure_entity`, `len`, `HomogeneousTransformationMatrix.from_xyz_quaternion` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`

### Class `DeeplyNestedCascadeScenario`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L613-L680`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L613-L680) | **Bases:** `BenchmarkScenario` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Reaches a chain of waypoints, each buried under many nested sequences behind steps
whose goal holds from the start.

Whenever a step ends, its outcome climbs through every nesting level and the next
step starts at the bottom of its own nesting within the same tick, so the statechart
settles such a tick in a number of passes that grows with `nesting_depth`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nesting_depth` | `int` | `7` | How many sequences wrap each step, and again each stage of steps, so a step sits about twice as deep. |
| `instant_steps_per_waypoint` | `int` | `2` | How many steps whose goal holds from the start run before each waypoint, each at the bottom of its own nesting. |
| `waypoint_offsets` | `list[float]` | `field(default_factory=lambda: [-0.1, 0.1, -0.1, 0.1])` | How far along x each waypoint moves the gripper, relative to the one before. |

#### `DeeplyNestedCascadeScenario.name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L624-L625`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L624-L625) (2 LOC)

```python
@classproperty
def name(cls) -> BenchmarkScenarioName
```

**Explanation:** Class-level property returning `BenchmarkScenarioName.DEEPLY_NESTED_CASCADE`.

**Returns:** `BenchmarkScenarioName` — The name the scenario is reported under.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/scenarios.py:684 (<module>)`

#### `DeeplyNestedCascadeScenario.seed_joint_state`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L644-L645`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L644-L645) (2 LOC)

```python
def seed_joint_state(self, robot: BenchmarkRobot) -> dict[str, float]
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`):** The configuration the robot is teleported into before the motion starts.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `dict[str, float]` — Target position for each connection, by connection name.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.seed_joint_state`

#### `DeeplyNestedCascadeScenario.build_motion_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L647-L670`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L647-L670) (24 LOC)

```python
def build_motion_statechart(self, robot: BenchmarkRobot) -> Statechart
```

**Explanation (Inherited from `experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`):** Describe the motion that is measured.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is measured on.

**Returns:** `Statechart` — The statechart describing the measured motion.

**Implementation Details:**
- Key calls: `motion_statechart.add_node`, `EndMotion.when_true`, `Sequence`, `Statechart`, `self._nested`, `CheckTickCount`, `range`, `CartesianPose`, `KinematicChain`, `robot.get_kinematic_structure_entity` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.control_loop_experiments.scenarios.BenchmarkScenario.build_motion_statechart`

#### `DeeplyNestedCascadeScenario._nested`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L672-L680`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L672-L680) (9 LOC)

```python
def _nested(self, step: StatechartNode) -> Sequence
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `step`: `StatechartNode` — The node to bury.

**Returns:** `Sequence` — `nesting_depth` sequences, each holding only the next, with `step` in the innermost one.

**Implementation Details:**
- Key calls: `range`, `Sequence`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:665 (DeeplyNestedCascadeScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:652 (DeeplyNestedCascadeScenario.build_motion_statechart)`

### Class `IsolatedBenchmarkSession`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L703-L733`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L703-L733) | **Bases:** `AbstractContextManager` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Gives one measurement a ros node and a symbol graph of its own.

A pytest run gets both from its fixtures; a script has to build them itself.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_name` | `str` | `'giskard'` | Name of the ros node the measured Giskard runs on. |
| `_class_diagram` | `ClassDiagram \| None` | `field(init=False, default=None)` | The class diagram backing the symbol graph of this session. |

#### `IsolatedBenchmarkSession.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L720-L728`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L720-L728) (9 LOC)

```python
def __enter__(self) -> IsolatedBenchmarkSession
```

**Explanation:** Establishes an isolated runtime environment for a single control-loop benchmark run: clears `SymbolGraph`, constructs a fresh `ClassDiagram` over `recursive_subclasses(Symbol) + [World]` with `DescriptorAwareIntrospector`, registers it on `SymbolGraph`, and initializes the background ROS 2 node via `background_node.init_node(self.node_name)`.

**Returns:** `IsolatedBenchmarkSession`

**Implementation Details:**
- Mutates state: `self._class_diagram`
- Key calls: `background_node.init_node`, `SymbolGraph`, `ClassDiagram`, `recursive_subclasses`, `DescriptorAwareIntrospector`, `SymbolGraph.clear`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `IsolatedBenchmarkSession.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L730-L733`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L730-L733) (4 LOC)

```python
def __exit__(self, exception_type, exception, traceback) -> None
```

**Explanation:** Tears down the benchmark session by shutting down the background ROS 2 node (`background_node.shutdown()`), clearing `SymbolGraph`, and clearing the session's `_class_diagram`.

**Parameters:**
- `exception_type`
- `exception`
- `traceback`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._class_diagram.clear`, `SymbolGraph.clear`, `background_node.shutdown`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ScenarioRunner`

**Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L737-L800`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L737-L800) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

Sets a scenario up, measures its motion and takes the robot down again.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plotter_mode` | `PlotterMode` | `PlotterMode.PLAIN` | Whether Giskard records the trajectory of the motion while it is measured. |
| `target_frequency` | `float` | `100.0` | Frequency the controller is discretized for, in hertz. |
| `python_profiler` | `cProfile.Profile \| None` | `None` | Records which python functions the measured motion spends its time in.  It is only active while the motion runs, so that building the world and loading its meshes cannot drown out the control loop. |

#### `ScenarioRunner.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L760-L781`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L760-L781) (22 LOC)

```python
def run(self, *, scenario: BenchmarkScenario) -> CallTreeProfile
```

**Explanation:** Measure one motion of the given scenario on a freshly built robot.

**Parameters:**
- `scenario`: `BenchmarkScenario` — The scenario whose motion is measured.

**Returns:** `CallTreeProfile` — The call tree recorded while the motion ran.

**Implementation Details:**
- Key calls: `robot.teleport_to_configuration`, `scenario.seed_joint_state`, `scenario.prepare`, `scenario.build_motion_statechart`, `ControlLoopProfiler`, `self._execute`, `robot.close`, `BenchmarkRobot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:391 (measure_one_scenario)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:282 (cartesian_goal_profile)`, `test/experiments_test/test_control_loop_benchmark.py:287 (long_sequence_profile)`, `test/experiments_test/test_control_loop_benchmark.py:359 (deeply_nested_cascade_profile)`

#### `ScenarioRunner._execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/scenarios.py:L783-L800`](../../../../../../experiments/src/experiments/control_loop_experiments/scenarios.py#L783-L800) (18 LOC)

```python
def _execute(self, robot: BenchmarkRobot, motion_statechart: Statechart) -> None
```

**Explanation:** Run the motion, with the python profiler active if one was given.

**Parameters:**
- `robot`: `BenchmarkRobot` — The robot the motion is executed on.
- `motion_statechart`: `Statechart` — The motion that is executed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `robot.api.compile`, `robot.api.execute`, `self.python_profiler.disable`, `self.python_profiler.enable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:778 (ScenarioRunner.run)`
