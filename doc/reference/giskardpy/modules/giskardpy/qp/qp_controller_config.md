[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.qp_controller_config`

- **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py) (279 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 14 total functions/methods (13 active, 0 test-only, 1 unreferenced)

## Overview

Defines `QPControllerConfig`, centralizing control frequency (`target_frequency`), `braking_time`, `prediction_horizon` (auto-derived from `JerkLimitedBraking` steps plus resting steps when `None`), per-DOF derivative weights (`dof_weights`), linear horizon weight ramping (`horizon_weight_gain_scalar`, `executed_to_mean_velocity_ratio`), `max_derivative`, and solver selection (`qp_solver_class`, defaulting to `QPSolverPIQP`). Exposes preset factories `create_with_simulation_defaults`, `create_with_fast_simulation_defaults`, and `create_with_physical_simulation_defaults` used cross-package by `coraplex` executors.

## Contents

- **Classes:** [`QPControllerConfig`](#class-qpcontrollerconfig) (14 methods)

## Classes

### Class `QPControllerConfig`

**Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L28-L279`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L28-L279) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

Configuration for the QPController.

> **Warning:** Giskard relies on the robot tracking velocity commands well. Make sure it does!
> **Note:**
Tuning works the following way:
    1. Look at the frequency you get feedback from the robot and choose a frequency slightly below it.
        e.g. joint_states publishes at 100hz -> start with 90hz for the controller.
    2. Leave the prediction horizon unset, so it is derived from the braking time.
    3. If the robot is NOT moving smoothly, increase the braking time until it does.
    4. If Giskard cannot keep up with the frequency, reduce hz and go back to step 2.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_frequency` | `float` | *(required)* | Target frequency of the control loop in Hz.  A higher value will result in a more responsive and thus smoother control signal, but the QP will have to be solved more often per second. If the value is too low, the QP might start running into infeasiblity issues.  > **Note:** On a real robot:     Pick a value equal to or below the frequency at which we get feedback.     Computing control commands at a higher frequency than the robot can provide feedback can result in instability.     If you cannot match the frequency due to hardware limitations, pick one that is as close to it as possible.  > **Note:** In simulation:     Pick 20. It is high enough to be stable and low enough for quick simulations. |
| `braking_time` | `timedelta` | `field(default=timedelta(seconds=0.3))` | Time a degree of freedom without a jerk limit of its own takes to brake from its velocity limit to rest.  It sets that degree of freedom's jerk limit to ``4 * velocity_limit / braking_time**2``, independent of the control frequency. Increasing it makes the motion smoother and less aggressive, and lengthens the derived prediction horizon. |
| `prediction_horizon` | `int \| None` | `field(default=None)` | The prediction horizon in time steps used for the QP formulation.  Each step will have a length of 1/hz, meaning the prediction horizon in seconds is prediction_horizon / hz. Every plan must come to rest within it, so it has to cover the braking time. `None` derives the shortest horizon that does.  > **Note:** Larger values increase the computational cost of the controller and slow     down tracking of moving goals. > **Warning:** Minimum value is `minimum_prediction_horizon`. |
| `dof_weights` | `dict[PrefixedName, DerivativeMap[float]]` | `field(default_factory=lambda: defaultdict(lambda: DerivativeMap(None, 0.01, None, None)))` | Weights for the derivatives of the DOFs.  A lower weight for a dof will make it cheaper for Giskard to use it. If you think Giskard is using a certain DOF too much, you can increase its weight here. > **Warning:** If you increase the weights too much, Giskard might prefer violating goals over moving Dofs. |
| `horizon_weight_gain_scalar` | `float` | `0.1` | Fraction of the dof_weights applied at the first step of the prediction horizon.  The weights grow linearly from this fraction to the full weight at the end of the horizon, so the controller prefers using the early steps, whose commands are the ones that get executed.  > **Warning:** Only change if you really know what you are doing. |
| `max_derivative` | `Derivatives` | `field(default=Derivatives.jerk)` | The highest derivative that will be considered in the QP formulation.  > **Warning:** Only change if you really know what you are doing. |
| `verbose` | `bool` | `field(default=True)` | If True, prints config. |
| `qp_solver_class` | `type[QPSolver]` | `field(default=QPSolverPIQP)` | Reference to the resolved QP solver class. |

#### `QPControllerConfig.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L125-L150`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L125-L150) (26 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates and finalizes the QP controller timing and horizon parameters upon construction. Emits a warning if `target_frequency < 20` Hz, derives `prediction_horizon = max(number_of_braking_steps + number_of_resting_steps, minimum_prediction_horizon)` when left `None`, and enforces that any explicit `prediction_horizon` satisfies both `minimum_prediction_horizon` (`PredictionHorizonTooShortForDerivativeError`) and the braking horizon (`BrakingTimeExceedsHorizonError`).

**Implementation Details:**
- Mutates state: `self.prediction_horizon`
- Key calls: `BrakingTimeExceedsHorizonError`, `PredictionHorizonTooShortForDerivativeError`, `max`, `logging.warning`
- Raises: `BrakingTimeExceedsHorizonError`; `PredictionHorizonTooShortForDerivativeError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_hsr.py:43 (HSRTester.__post_init__)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:83 (PR2Tester.__post_init__)`, `test/giskardpy_test/test_ros2_stuff/test_integration_stretch.py:50 (StretchTester.__post_init__)`

#### `QPControllerConfig.control_time_step`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L153-L161`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L153-L161) (9 LOC)

```python
@cached_property
def control_time_step(self) -> timedelta
```

**Explanation:** Time step of the control loop, which the QP also predicts with.

> **Warning:** The robot has to execute each command for exactly this long. Longer
    makes the motion overshoot; shorter makes it outrun the prediction, and the
    QP can become infeasible.

**Returns:** `timedelta` — Returns `timedelta(seconds=1 / self.target_frequency)`.

**Implementation Details:**
- Key calls: `timedelta`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (15 sites) (cross-pkg: 0, intra-pkg: 15, dynamic: 4, tests: 19)
- Intra-package callers: `giskardpy/src/giskardpy/motion_control.py:76 (MotionControl.extend_context)`, `giskardpy/src/giskardpy/motion_control.py:122 (MotionControl.after_tick)`, `giskardpy/src/giskardpy/qp/dof_limits.py:207 (DegreeOfFreedomLimitProfiler.time_step)`, `giskardpy/src/giskardpy/qp/dof_limits.py:722 (DegreeOfFreedomDecisionVariables.init_weights)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:256 (IntegralStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:275 (IntegralStrategy.create_slack_matrix)` (+9 more)
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:528 (test_a_physically_simulated_plan_steps_the_physics_one_control_period_per_tick)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1938 (TestCartesianTasks.test_orientation_goal_never_turns_faster_than_its_cruise_velocity)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2160 (TestPoseGoalCruiseVelocity.test_a_pose_goal_never_moves_faster_than_its_linear_cruise_velocity)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2180 (TestPoseGoalCruiseVelocity.test_a_far_pose_goal_moves_at_its_linear_cruise_velocity)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2199 (TestPoseGoalCruiseVelocity.test_a_pose_goal_never_turns_faster_than_its_angular_cruise_velocity)` (+14 more)

#### `QPControllerConfig.number_of_braking_steps`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L164-L171`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L164-L171) (8 LOC)

```python
@property
def number_of_braking_steps(self) -> int
```

**Explanation:** Number of time steps a degree of freedom without a jerk limit of its own needs
to brake from its velocity limit to rest.

**Returns:** `int` — Returns `JerkLimitedBraking.number_of_steps_for_braking_time(braking_time=self.braking_time, time_step=self.control_time_step)`.

**Implementation Details:**
- Key calls: `JerkLimitedBraking.number_of_steps_for_braking_time`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller_config.py:132 (QPControllerConfig.__post_init__)`
- Test references: `test/giskardpy_test/test_qp/test_qp_controller_config.py:59 (test_derived_prediction_horizon_covers_braking_and_resting_steps)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:84 (test_derived_prediction_horizon_is_at_least_the_minimum)`

#### `QPControllerConfig.number_of_resting_steps`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L174-L182`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L174-L182) (9 LOC)

```python
@property
def number_of_resting_steps(self) -> int
```

**Explanation:** Number of final prediction horizon steps whose velocity is fixed at zero, so
that every plan ends at rest.

One step is needed per derivative above velocity that the QP optimizes: two when
`max_derivative` is jerk, one when it is acceleration.

**Returns:** `int` — Returns `self.max_derivative - Derivatives.velocity`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 7)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:582 (DegreeOfFreedomLimitProfiler._raise_if_braking_exceeds_horizon)`, `giskardpy/src/giskardpy/qp/qp_controller_config.py:132 (QPControllerConfig.__post_init__)`, `giskardpy/src/giskardpy/qp/qp_controller_config.py:198 (QPControllerConfig.control_horizon)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:231 (test_braking_that_does_not_fit_the_horizon_raises)`, `test/giskardpy_test/test_qp/test_dof_limits.py:286 (_peak_acceleration_moving_to)`, `test/giskardpy_test/test_qp/test_position_limits.py:519 (_config_covering_braking)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:34 (test_resting_steps_follow_the_highest_optimized_derivative)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:59 (test_derived_prediction_horizon_covers_braking_and_resting_steps)` (+2 more)

#### `QPControllerConfig.minimum_prediction_horizon`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L185-L190`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L185-L190) (6 LOC)

```python
@property
def minimum_prediction_horizon(self) -> int
```

**Explanation:** Shortest prediction horizon, in time steps, that can integrate
`max_derivative` into the QP formulation: one step more than its order.

**Returns:** `int` — Returns `self.max_derivative + 1`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 6, tests: 7)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller_config.py:136 (QPControllerConfig.__post_init__)`, `giskardpy/src/giskardpy/qp/qp_controller_config.py:141 (QPControllerConfig.__post_init__)`, `giskardpy/src/giskardpy/qp/qp_controller_config.py:138 (QPControllerConfig.__post_init__)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:230 (test_braking_that_does_not_fit_the_horizon_raises)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:46 (test_minimum_prediction_horizon_follows_the_highest_optimized_derivative)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:85 (test_derived_prediction_horizon_is_at_least_the_minimum)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:87 (test_derived_prediction_horizon_is_at_least_the_minimum)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:123 (test_explicit_prediction_horizon_too_short_for_the_braking_raises)` (+2 more)

#### `QPControllerConfig.control_horizon`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L193-L198`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L193-L198) (6 LOC)

```python
@property
def control_horizon(self) -> int
```

**Explanation:** Number of time steps over which commands are applied, fewer than the prediction
horizon by the final steps that only bring the system to rest.

**Returns:** `int` — Returns `self.prediction_horizon - self.number_of_resting_steps`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:577 (DegreeOfFreedomLimitProfiler._raise_if_braking_exceeds_horizon)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:259 (IntegralStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:312 (IntegralStrategy.create_slack_variables)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:301 (IntegralStrategy.create_slack_variables)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:369 (IntegralStrategy.change_within_control_horizon)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:510 (VelocityStrategy.create_slack_variables)` (+5 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:183 (test_rotation_goal_demands_the_angle_its_cruise_velocity_executes)`, `test/giskardpy_test/test_qp/test_dof_limits.py:479 (test_degree_of_freedom_with_jerk_limit_has_no_jerk_cost_by_default)`, `test/giskardpy_test/test_qp/test_dof_limits.py:506 (_first_jerk_weight)`

#### `QPControllerConfig.horizon_weight_scale`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L200-L208`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L200-L208) (9 LOC)

```python
def horizon_weight_scale(self, *, step: int) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `step`: `int` — Index of a prediction horizon step.

**Returns:** `float` — The fraction of a dof weight applied at that step, growing linearly from `horizon_weight_gain_scalar` at the first step to 1 at the last step of the control horizon.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:735 (DegreeOfFreedomDecisionVariables.init_weights)`, `giskardpy/src/giskardpy/qp/qp_controller_config.py:220 (QPControllerConfig.executed_to_mean_velocity_ratio)`

#### `QPControllerConfig.executed_to_mean_velocity_ratio`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L211-L223`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L211-L223) (13 LOC)

```python
@property
def executed_to_mean_velocity_ratio(self) -> float
```

**Explanation:** How much faster the executed first step of a plan moves than the plan's mean
velocity over the control horizon, while no jerk limit binds.

The cheaper early steps take a share of the motion inversely proportional to
their `horizon_weight_scale`.

**Returns:** `float` — Returns `inverse_scales[0] / (sum(inverse_scales) / self.control_horizon)`.

**Implementation Details:**
- Key calls: `sum`, `self.horizon_weight_scale`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:358 (IntegralStrategy.reachable_change_of_constraint)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:184 (test_rotation_goal_demands_the_angle_its_cruise_velocity_executes)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:215 (test_without_a_weight_ramp_the_executed_velocity_is_the_mean_velocity)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:222 (test_a_steeper_weight_ramp_front_loads_the_executed_velocity_more)`

#### `QPControllerConfig.create_with_simulation_defaults`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L226-L230`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L226-L230) (5 LOC)

```python
@classmethod
def create_with_simulation_defaults(cls)
```

**Explanation:** Creates a configuration with the default values used for kinematic simulation.

**Returns:** Returns `cls(target_frequency=20)`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 12)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py:30 (create_giskard)`, `giskardpy/src/giskardpy/motion_control.py:37 (MotionControl)`
- Test references: `test/giskardpy_test/test_executor/test_pacer.py:18 (test_with_executor)`, `test/giskardpy_test/test_motion_statechart/test_json_parsing.py:69 (_create_executor)`, `test/giskardpy_test/test_motion_statechart/test_node_json_round_trips.py:913 (receiving_executor)`, `test/giskardpy_test/test_motion_statechart/test_world_state_trajectory_recording.py:33 (compile_and_tick)`, `test/giskardpy_test/test_qp/test_dof_limits.py:439 (test_final_braking_step_uses_exactly_the_jerk_limit)` (+7 more)

#### `QPControllerConfig.create_with_fast_simulation_defaults`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L233-L240`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L233-L240) (8 LOC)

```python
@classmethod
def create_with_fast_simulation_defaults(cls) -> QPControllerConfig
```

**Explanation:** Convenience classmethod returning a silent (`verbose=False`) 20 Hz `QPControllerConfig` with a short `0.1 s` `braking_time` so kinematic simulations accelerate and stop much faster than the default `0.3 s` braking profile. Called cross-package by `coraplex.plans.executors.KinematicallySimulatedPlanExecutor.create_qp_controller_config`.

**Contract (Docstring):** Creates a silent configuration for kinematic simulation that brakes and
accelerates in much less time than `create_with_simulation_defaults`.

**Returns:** `QPControllerConfig`

**Implementation Details:**
- Key calls: `cls`, `timedelta`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:562 (KinematicallySimulatedPlanExecutor.create_qp_controller_config)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:314 (test_bowl_and_cup_are_moved_from_the_drawer_onto_the_kitchen_island)`

#### `QPControllerConfig.create_with_physical_simulation_defaults`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L243-L255`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L243-L255) (13 LOC)

```python
@classmethod
def create_with_physical_simulation_defaults(cls) -> QPControllerConfig
```

**Explanation:** Convenience classmethod returning a silent (`verbose=False`) 100 Hz `QPControllerConfig` with a `0.1 s` `braking_time` tailored for physics simulators (e.g., MuJoCo) where each QP output drives a servo setpoint and higher rate reduces simulated settling time while wall clock is dominated by physics stepping. Called cross-package by `coraplex.plans.executors.PhysicallySimulatedPlanExecutor.create_qp_controller_config`.

**Contract (Docstring):** Creates a silent configuration for a robot driven against a running physics,
where each command becomes the servos' set point.

The rate is higher than `create_with_fast_simulation_defaults` picks,
since the wall clock of such a run is spent stepping the physics rather than
solving the controller, and finer set points reach a goal in less simulated
time.

**Returns:** `QPControllerConfig`

**Implementation Details:**
- Key calls: `cls`, `timedelta`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:626 (PhysicallySimulatedPlanExecutor.create_qp_controller_config)`
- Test references: `test/giskardpy_test/test_qp/test_integral_bound_caps.py:139 (controller_preset)`

#### `QPControllerConfig.set_dof_weight`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L257-L263`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L257-L263) (7 LOC)

```python
def set_dof_weight(self, *, dof_name: PrefixedName, derivative: Derivatives, weight: float)
```

**Explanation:** Sets the objective weight of a single degree-of-freedom derivative.

**Parameters:**
- `dof_name`: `PrefixedName`
- `derivative`: `Derivatives`
- `weight`: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:45 (GarmiGiskard.setup)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:499 (_first_jerk_weight)`

#### `QPControllerConfig.set_dof_weights`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L265-L271`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L265-L271) (7 LOC)

```python
def set_dof_weights(self, *, dof_name: PrefixedName, weight_map: DerivativeMap[float])
```

**Explanation:** Sets the objective weights of all derivatives of a degree of freedom.

**Parameters:**
- `dof_name`: `PrefixedName`
- `weight_map`: `DerivativeMap[float]`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QPControllerConfig.get_degree_of_freedom_weight`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller_config.py:L273-L279`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller_config.py#L273-L279) (7 LOC)

```python
def get_degree_of_freedom_weight(self, *, dof_name: PrefixedName, derivative: Derivatives) -> float
```

**Explanation:** Returns the objective weight of a single degree-of-freedom derivative.

**Parameters:**
- `dof_name`: `PrefixedName`
- `derivative`: `Derivatives`

**Returns:** `float` — Returns `self.dof_weights[dof_name][derivative]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:732 (DegreeOfFreedomDecisionVariables.init_weights)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_garmi_configs.py:33 (test_garmi_giskard_weights_the_velocity_of_its_base)`
