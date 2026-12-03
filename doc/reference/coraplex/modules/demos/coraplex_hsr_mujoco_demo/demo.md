[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_hsr_mujoco_demo.demo`

- **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py) (317 lines)
- **Package / Subpackage:** `coraplex`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 3 classes, 1 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Physics-simulated HSRB demonstration (`MilkTransportDemonstration`) using `PhysicallySimulatedPlanExecutor` and `MujocoSim` with elliptic friction cones, high impedance ratio, and no-slip iterations. Builds a simple counter-and-table world with a contact-parameterized milk carton, picks it up with contact-only friction using `GraspsByCloseness`, drives to the table, and places it down.

> **Module docstring:** The HSR carries a milk carton from a counter to a table in MuJoCo.

Run it from this folder::

    python demo.py

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`SceneFile`](#class-scenefile) (0 methods), [`SceneBody`](#class-scenebody) (0 methods), [`MilkTransportDemonstration`](#class-milktransportdemonstration) (10 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L306-L313`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L306-L313) (8 LOC)

```python
def main(headless: bool=False) -> World
```

**Explanation:** Entry point for the HSR MuJoCo physics demo, instantiating `MilkTransportDemonstration(headless=headless)` and returning the final `World` produced by `.run()`.

**Contract (Docstring):** Run the demonstration.

**Parameters:**
- `headless`: `bool` = `False` — Whether the physics runs without a viewer.

**Returns:** `World` — The world the milk was carried in.

**Implementation Details:**
- Key calls: `MilkTransportDemonstration(headless=headless).run`, `MilkTransportDemonstration`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:317 (<module>)`

## Classes

### Class `SceneFile`

**Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L56-L64`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L56-L64) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The files the scene is built from, as `package://` URIs.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SceneBody`

**Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L67-L75`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L67-L75) | **Bases:** `StrEnum` | **Class references:** 9 prod, 0 test

The names of the scene's bodies.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MilkTransportDemonstration`

**Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L82-L303`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L82-L303) | **Bases:** `RobotDemonstration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The HSR carries the milk from the counter in front of it to the table behind it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `used_robot` | `type[AbstractRobot]` | `HSRB` |  |
| `ros_node_name` | `str` | `'hsr_milk_transport_demo'` |  |
| `executor_type` | `type[PlanExecutor]` | `PhysicallySimulatedPlanExecutor` |  |
| `floor` | `BodySpecification` | `field(default_factory=lambda: BodySpecification.box(SceneBody.FLOOR, Scale(4.0, 4.0, 0.02), parent_T_self=HomogeneousTransformationMatrix.from_xyz_rpy(z=-0.01)))` | The floor the robot drives on. |
| `counter` | `BodySpecification` | `field(default_factory=lambda: BodySpecification.box(SceneBody.COUNTER, Scale(0.6, 1.0, 0.75), parent_T_self=HomogeneousTransformationMatrix.from_xyz_rpy(x=1.0, z=0.375)))` | The counter the milk starts on, in front of the robot. |
| `table` | `BodySpecification` | `field(default_factory=lambda: BodySpecification.box(SceneBody.TABLE, Scale(0.6, 1.0, 0.7), parent_T_self=HomogeneousTransformationMatrix.from_xyz_rpy(x=-1.0, z=0.35)))` | The table the milk is carried to, behind the robot. |
| `milk_depth` | `float` | `0.15` | How far behind the near edge of the counter the milk starts, and of the table it is set down, in meters. |
| `standing_distance` | `float` | `0.5` | How far from the milk the robot's base stands to take it and to set it down, in meters. |
| `grasp_height` | `float` | `0.05` | How far above the milk's origin the hand takes hold of it, in meters. |
| `friction_cone` | `mujoco.mjtCone` | `mujoco.mjtCone.mjCONE_ELLIPTIC` | The friction cone the contacts use: the elliptic cone is the exact one, where the default pyramid only approximates it and lets a held carton creep between the fingers. |
| `impedance_ratio` | `float` | `10.0` | How much harder sliding is than pressing in: MuJoCo's own guidance for grasping with an elliptic cone. |
| `no_slip_iterations` | `int` | `10` | Passes spent removing the slip soft contacts leave, so a held carton stays where the fingers hold it. |

#### `MilkTransportDemonstration.scene_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L162-L163`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L162-L163) (2 LOC)

```python
def scene_specification(self) -> WorldSpecification
```

**Explanation:** Implementation defined in source.

**Returns:** `WorldSpecification` — The map this demonstration acts in, without any robot, see `build_scene`.

**Implementation Details:**
- Key calls: `WorldSpecification`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.scene_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.scene_specification`

#### `MilkTransportDemonstration.robot_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L165-L166`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L165-L166) (2 LOC)

```python
def robot_specification(self) -> RobotSpecification
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.robot_specification`):** How a simulated run puts `used_robot` into the scene. A real run takes the
robot from the controller instead.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `RobotSpecification` — The robot to put into the scene, with where it starts and how fast its drive is.

**Implementation Details:**
- Key calls: `RobotSpecification`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.robot_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.robot_specification`

#### `MilkTransportDemonstration.is_scene_populated`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L168-L169`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L168-L169) (2 LOC)

```python
def is_scene_populated(self, *, world: World) -> bool
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.is_scene_populated`):** Whether `world` already holds the scene, for instance because the controller
serving it was given the scene by an earlier run, in which case a real run does
not merge it in a second time.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world the controller serves.

**Returns:** `bool` — Whether `world` holds the scene already.

**Implementation Details:**
- Key calls: `world.is_kinematic_structure_entity_in_world_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.is_scene_populated) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.is_scene_populated`

#### `MilkTransportDemonstration.populate_scene`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L171-L187`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L171-L187) (17 LOC)

```python
def populate_scene(self, *, world: World) -> None
```

**Explanation:** Stand the milk on the counter, free to be picked up.

**Parameters:**
- `world`: `World` — The scene, which holds no robot yet.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._milk_pose_on`, `world.get_body_by_name`, `ContactParameters.create_for_grasped_object().apply_to`, `ContactParameters.create_for_grasped_object`, `SemanticAnnotationWithRootSpecification(name=SceneBody.MILK, semantic_annotation_type=Milk, root_specification=BodySpeci`, `SemanticAnnotationWithRootSpecification`, `BodySpecification.mesh`, `Connection6DoFSpecification`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.populate_scene) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.populate_scene`

#### `MilkTransportDemonstration.build_context_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L189-L194`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L189-L194) (6 LOC)

```python
def build_context_extensions(self, *, world: World) -> list[ContextExtension]
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.build_context_extensions`):** Build what the plan's nodes read from their context, at least the
`coraplex.plans.context_extensions.RobotAccess` of the robot resolved in
`world`, and the `coraplex.plans.plan_transformation.PlanRewriting`
if the plan is to be rewritten.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World`

**Returns:** `list[ContextExtension]` — Returns `[RobotAccess(robot=world.get_semantic_annotations_by_type(self.used_robot)[0])]`.

**Implementation Details:**
- Key calls: `RobotAccess`, `world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_context_extensions`

#### `MilkTransportDemonstration.build_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L196-L234`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L196-L234) (39 LOC)

```python
def build_statechart(self, *, context: StatechartContext) -> Statechart
```

**Explanation:** Builds the HSRB MuJoCo milk-transport `Statechart` as a `Sequence`: raises torso (`TorsoState.HIGH`), parks the arm, drives to `taking_pose` facing the counter, picks up the milk with the raised closest grasp from `_grasp_from`, drives to face the table target, executes `PlaceAction`, and parks the arm.

**Contract (Docstring):** Raise the torso, park the arm, take the milk from the counter, carry it to the
table and set it down there.

**Parameters:**
- `context`: `StatechartContext`

**Returns:** `Statechart`

**Implementation Details:**
- Key calls: `statechart.add_node`, `Sequence`, `MoveTorsoAction`, `ParkArmsAction`, `NavigateAction`, `PickUpAction`, `self._grasp_from`, `self._standing_pose_facing`, `PlaceAction`, `Statechart` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_statechart`

#### `MilkTransportDemonstration.build_simulation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L236-L243`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L236-L243) (8 LOC)

```python
def build_simulation(self, *, world: World) -> MujocoSim
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world the plan is performed in.

**Returns:** `MujocoSim` — The physics of a physically simulated run, not started yet.

**Implementation Details:**
- Key calls: `MujocoSim`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_simulation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_simulation`

#### `MilkTransportDemonstration._milk_pose_on`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L245-L268`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L245-L268) (24 LOC)

```python
def _milk_pose_on(self, *, surface: Body, milk: Milk) -> Pose
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `surface`: `Body` — The counter or the table.
- `milk`: `Milk` — The milk.

**Returns:** `Pose` — Where the milk stands on `surface`, `milk_depth` behind the edge nearest the robot's start and turned the way the robot faces it.

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`, `milk.root.collision.as_bounding_box_collection_in_frame(milk.root).bounding_box`, `milk.root.collision.as_bounding_box_collection_in_frame`, `surface.collision.as_bounding_box_collection_in_frame(world.root).bounding_box`, `surface.collision.as_bounding_box_collection_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:185 (MilkTransportDemonstration.populate_scene)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:206 (MilkTransportDemonstration.build_statechart)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:210 (MilkTransportDemonstration.build_statechart)`

#### `MilkTransportDemonstration._standing_pose_facing`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L270-L283`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L270-L283) (14 LOC)

```python
def _standing_pose_facing(self, *, milk_pose: Pose) -> Pose2D
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `milk_pose`: `Pose` — Where the milk stands or is set down.

**Returns:** `Pose2D` — Where the robot's base stands on the floor to reach the milk there, `standing_distance` before it and facing it.

**Implementation Details:**
- Key calls: `Pose2D.from_pose`, `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:205 (MilkTransportDemonstration.build_statechart)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:227 (MilkTransportDemonstration.build_statechart)`

#### `MilkTransportDemonstration._grasp_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L285-L303`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py#L285-L303) (19 LOC)

```python
def _grasp_from(self, *, standing_pose: Pose2D, milk: Milk) -> GraspCandidate
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `standing_pose`: `Pose2D` — Where the robot stands to take the milk.
- `milk`: `Milk` — The milk.

**Returns:** `GraspCandidate` — The milk's grasp closest to the robot standing there, raised `grasp_height` above the milk's origin.

**Implementation Details:**
- Key calls: `replace`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `milk.root._world.transform`, `GraspsByCloseness(graspable=milk, standing_position=standing_pose, number_of_grasps=1)`, `GraspsByCloseness`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:221 (MilkTransportDemonstration.build_statechart)`
