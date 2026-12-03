[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_unitree_g1_warehouse_demo.demo`

- **Source:** [`coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py`](../../../../../../coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py) (267 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 0 classes, 6 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Standalone humanoid warehouse demonstration moving a parcel repeatedly between two pallet stacks using a `UnitreeG1` in the `aws_robomaker_small_warehouse_world` Gazebo world. Combines `build_world`, `straighten_torso`, `standing_pose_in_front_of`, `build_statechart`, `lowest_collision_point_of`, and `run` with `KinematicallySimulatedPlanExecutor` and `RobotDemonstrationRosSession`.

> **Module docstring:** A Unitree G1 moves a parcel between two pallet stacks of the AWS RoboMaker small
warehouse.

Needs the `aws_robomaker_small_warehouse_world` package built in the workspace, since
the world and its meshes are read from its share directory.

## Contents

- **Top-Level Functions:** [`build_world`](#build_world), [`straighten_torso`](#straighten_torso), [`standing_pose_in_front_of`](#standing_pose_in_front_of), [`build_statechart`](#build_statechart), [`lowest_collision_point_of`](#lowest_collision_point_of), [`run`](#run)

## Top-Level Functions

### `build_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:L93-L118`](../../../../../../coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py#L93-L118) (26 LOC)

```python
def build_world() -> World
```

**Explanation:** Loads the roofless AWS RoboMaker small warehouse Gazebo world via `WorldSpecification.from_gazebo`, spawns a `UnitreeG1` at `ROBOT_START_POSE` (lifted by `PELVIS_HEIGHT_ABOVE_FLOOR`) and a box `parcel` at `PICK_POSE`, and registers a `Parcel` semantic annotation on the parcel body.

**Returns:** `World` — The warehouse with the G1 and the parcel in it.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_semantic_annotation`, `Parcel`, `world.get_body_by_name`, `WorldSpecification.from_gazebo(WORLD_URI, robots=[RobotSpecification(semantic_annotation_type=UnitreeG1, localization_po`, `WorldSpecification.from_gazebo`, `RobotSpecification`, `BodySpecification.box`, `Color.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:248 (<module>)`

### `straighten_torso`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:L121-L131`](../../../../../../coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py#L121-L131) (11 LOC)

```python
def straighten_torso(robot: AbstractRobot) -> JointPositionList
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `robot`: `AbstractRobot` — The robot whose torso is straightened.

**Returns:** `JointPositionList` — The goal driving every torso joint back to zero, so the robot carries the parcel upright while it drives.

**Implementation Details:**
- Key calls: `JointPositionList`, `JointState.from_mapping`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:197 (build_statechart)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:178 (build_statechart)`

### `standing_pose_in_front_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:L134-L147`](../../../../../../coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py#L134-L147) (14 LOC)

```python
def standing_pose_in_front_of(pose: Pose, world: World) -> Pose2D
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `pose`: `Pose` — The pose the robot should approach from its FRONT-facing side.
- `world`: `World` — The world the pose is expressed in.

**Returns:** `Pose2D` — The spot on the floor the robot stands at to reach that pose with a FRONT grasp.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`, `np.cos`, `np.sin`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:185 (build_statechart)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:171 (build_statechart)`

### `build_statechart`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:L150-L201`](../../../../../../coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py#L150-L201) (52 LOC)

```python
def build_statechart(context: StatechartContext, source: Pose, destination: Pose, turn: float) -> Statechart
```

**Explanation:** Builds a one-way parcel-transport `Statechart` for the Unitree G1 as a `Sequence`: parks arms, navigates in front of `source`, picks up the parcel with `robot.torso.left_arm` via `GraspCandidate.from_body_origin`, parks arms and straightens the torso, turns in place by `turn` radians to avoid the pallet stack, navigates in front of `destination`, places the parcel, and parks arms and straightens the torso again.

**Parameters:**
- `context`: `StatechartContext` — The context the plan runs in, holding the robot carrying it out.
- `source`: `Pose` — Where the parcel stands when the plan starts.
- `destination`: `Pose` — Where the parcel is to be put down.
- `turn`: `float` — The yaw the robot turns by on the spot before it walks to the destination, so it does not walk through the pallet stack it took the parcel from.

**Returns:** `Statechart` — The statechart carrying the parcel from one pallet stack to the other.

**Implementation Details:**
- Key calls: `statechart.add_node`, `Sequence`, `ParkArmsAction`, `NavigateAction`, `standing_pose_in_front_of`, `PickUpAction`, `GraspCandidate.from_body_origin`, `straighten_torso`, `Pose2D.from_xy_yaw`, `PlaceAction` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:243 (run)`

### `lowest_collision_point_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:L204-L216`](../../../../../../coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py#L204-L216) (13 LOC)

```python
def lowest_collision_point_of(robot: UnitreeG1, world: World) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `robot`: `UnitreeG1` — The robot to measure.
- `world`: `World` — The world the height is expressed in.

**Returns:** `float` — The height of the robot's lowest collision geometry above the world's floor.

**Implementation Details:**
- Key calls: `min`, `body.collision.as_bounding_box_collection_in_frame(world.root).bounding_box`, `body.collision.as_bounding_box_collection_in_frame`, `world.get_kinematic_structure_entities_of_branch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:253 (<module>)`

### `run`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:L222-L245`](../../../../../../coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py#L222-L245) (24 LOC)

```python
def run(source: Pose, destination: Pose, turn: float, world: World, robot: UnitreeG1, ros_node: Node, visualizations: list[ExecutorExtension]) -> None
```

**Explanation:** Carry the parcel from `source` to `destination` with `robot` in `world`, simulated,
see `build_statechart`, showing it with `visualizations`.

**Parameters:**
- `source`: `Pose`
- `destination`: `Pose`
- `turn`: `float`
- `world`: `World`
- `robot`: `UnitreeG1`
- `ros_node`: `Node`
- `visualizations`: `list[ExecutorExtension]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `executor.execute`, `executor.compile`, `build_statechart`, `KinematicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:262 (<module>)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:261 (<module>)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:258 (<module>)`
