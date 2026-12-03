[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_tracy_montessori_demo.demo`

- **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py) (515 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 6 classes, 0 top-level functions, 11 total functions/methods (9 active, 0 test-only, 2 unreferenced)

## Overview

Shared scene and plan definitions (`ShapeSortingPieceSet`, `SolidContact`, `PieceGrip`, `MontessoriScene`, `ShapeSortingPlan`, and abstract `DemoRunner`) for the dual-arm Tracy Montessori shape-sorting demonstration. Builds stiff-contact wooden sorting pieces (cube, cylinder, rectangular prism, triangular prism) paired with holes read from `ShapeSortingBoard` and constructs a sequential pick-and-drop `Statechart` reused identically by the MuJoCo, RViz, and real-robot runners.

> **Module docstring:** Tracy sorting the Montessori pieces from its table into the holes of the shape-sorting
board.

The scene and the plan are the same however the demo is carried out; only the runner
differs. Run the runner for the execution type wanted from this folder::

    python mujoco_demo.py  # physically simulated, in a MuJoCo viewer
    python rviz_demo.py    # kinematically simulated, drawn in RViz
    python real_demo.py    # on the real robot

## Contents

- **Classes:** [`ShapeSortingPieceSet`](#class-shapesortingpieceset) (1 methods), [`SolidContact`](#class-solidcontact) (1 methods), [`PieceGrip`](#class-piecegrip) (1 methods), [`MontessoriScene`](#class-montessoriscene) (5 methods), [`ShapeSortingPlan`](#class-shapesortingplan) (2 methods), [`DemoRunner`](#class-demorunner) (1 methods)

## Classes

### Class `ShapeSortingPieceSet`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L64-L128`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L64-L128) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The loose pieces of the set, with the sizes and colours measured off the real set.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `piece_height` | `float` | `0.03` | How tall every piece of the set stands. |
| `cube_edge_length` | `float` | `0.03` | Edge length of the cube, which goes through the square hole. |
| `cylinder_diameter` | `float` | `0.028` | Diameter of the cylinder, which goes through a circular hole. |
| `rectangular_prism_width` | `float` | `0.02` | Short side of the rectangular prism, which goes through the rectangular hole. |
| `rectangular_prism_length` | `float` | `0.04` | Long side of the rectangular prism, along y as the rectangular hole's long side is. |
| `triangular_prism_side` | `float` | `0.037` | Side of the triangular prism's equilateral cross-section, which goes through the triangular hole. |

#### `ShapeSortingPieceSet.shapes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L100-L128`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L100-L128) (29 LOC)

```python
def shapes(self) -> dict[HoleShape, Shape]
```

**Explanation:** Returns an ordered mapping from `HoleShape` (`SQUARE`, `CIRCLE`, `RECTANGLE`, `TRIANGLE`) to the matching `semantic_digital_twin` `Shape` primitives (`Box`, `Cylinder`, and `Mesh.triangular_prism`) sized and colored to match the real wooden Montessori set.

**Returns:** `dict[HoleShape, Shape]` — The shape of the piece that goes through each hole, turned the way that hole is, in the order the pieces are sorted.

**Implementation Details:**
- Key calls: `Box`, `Scale`, `Color.CYAN`, `Cylinder`, `Color.YELLOW`, `Mesh.triangular_prism`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:343 (MontessoriScene.populate)`

### Class `SolidContact`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L135-L170`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L135-L170) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

How the solid bodies of the scene push back once something touches them.

The wooden pieces, the board and the robot are solid, so nothing may sink into them;
MuJoCo's soft defaults let a firmly held piece sink several millimetres into the
pads.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stiffness` | `ContactStiffness` | `field(default_factory=lambda: ContactStiffness(time_constant=timedelta(milliseconds=2), damping_ratio=1.0))` | As stiff as a physics engine stepping every millisecond stays stable at: a time constant of two steps, where MuJoCo's default is 20 ms. |
| `impedance` | `ContactImpedance` | `field(default_factory=lambda: ContactImpedance(minimum=0.99, maximum=0.999, width=0.001))` | How little the solid bodies give way under load: nearly not at all. |

#### `SolidContact.contact_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L163-L170`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L163-L170) (8 LOC)

```python
def contact_parameters(self, *, friction: ContactFriction) -> ContactParameters
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `friction`: `ContactFriction` — The friction the surface offers.

**Returns:** `ContactParameters` — The contact of a solid surface offering `friction`.

**Implementation Details:**
- Key calls: `ContactParameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:320 (MontessoriScene.build_world)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:362 (MontessoriScene._stand_the_board)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:419 (MontessoriScene._stand_piece)`

### Class `PieceGrip`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L177-L209`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L177-L209) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

How low on a piece the sorting gripper takes hold of it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `closed_pad_clearance` | `float` | `0.005` | How far the closed finger pads stay above what a gripped piece stands on. |

#### `PieceGrip.grasp_height`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L187-L209`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L187-L209) (23 LOC)

```python
def grasp_height(self, *, gripper: HasTwoFingers) -> float
```

**Explanation:** A grasp is aimed at where the closed fingers meet.

The pads reach further along the gripper than that point: open, they end at the tool frame, as on Tracy's
Robotiq gripper, and closing carries them
`semantic_digital_twin.robots.robot_part_mixins.HasTwoFingers.travel_when_closing`
further. Gripped this high, the closed pads stay `closed_pad_clearance`
above what the piece stands on, and the piece hangs as little as possible below
them when it is let go of over its hole.

**Parameters:**
- `gripper`: `HasTwoFingers` — The gripper that takes hold of the pieces.

**Returns:** `float` — How far above its bottom face a piece is gripped, at the point the closed fingers meet.

**Implementation Details:**
- Key calls: `float`, `gripper.tool_P_grasp_when_closed.vector3.dot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:338 (MontessoriScene.populate)`

### Class `MontessoriScene`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L216-L424`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L216-L424) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Tracy's table, with the shape-sorting board standing on it and a row of loose pieces
in front of the board, each to be sorted into the hole it fits through.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `table_top_z` | `float` | `0.88` | Height of the work surface of the table Tracy is bolted to, which every piece and the board rest on.  It is the top of the table's own collision slab, read off the robot's description rather than guessed. |
| `board_x` | `float` | `0.85` | How far in front of Tracy the shape-sorting board stands, straight ahead of it, with its drawers facing the robot. |
| `board_y` | `float` | `0.0` | Where the board stands sideways. |
| `piece_row_x` | `float` | `0.55` | How far in front of Tracy the loose pieces stand: nearer than the board, and far enough from it that reaching for a piece does not sweep the arm through the drawer handles. |
| `piece_row_start_y` | `float` | `0.1` | Where the first loose piece stands sideways, on the side of the sorting arm. |
| `piece_row_spacing` | `float` | `0.1` | How far apart the loose pieces stand, so reaching for one does not sweep the arm into its neighbour. |
| `resting_clearance` | `float` | `0.001` | Gap left between a piece and what it stands on, so it rests rather than intersects. |
| `pieces` | `ShapeSortingPieceSet` | `field(default_factory=ShapeSortingPieceSet)` | The loose pieces. |
| `solid_contact` | `SolidContact` | `field(default_factory=SolidContact)` | How the robot, the board and the pieces push back once touched. |
| `grip` | `PieceGrip` | `field(default_factory=PieceGrip)` | How low on a piece the sorting gripper takes hold of it. |
| `shape_sorting_board` | `ShapeSortingBoard` | `field(default_factory=ShapeSortingBoard)` | The board, as read off its mesh, and the body it becomes. |
| `board` | `Body` | `field(init=False)` | The board's body, once `populate` has stood it on the table. |
| `holes_of_pieces` | `dict[ShapeSortingPiece, HoleShape]` | `field(init=False, default_factory=dict)` | The hole each loose piece is sorted into, in the order the pieces are sorted. |

#### `MontessoriScene.sorting_arm`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L298-L304`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L298-L304) (7 LOC)

```python
@staticmethod
def sorting_arm(*, tracy: Tracy) -> Arm
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tracy`: `Tracy` — The robot.

**Returns:** `Arm` — The arm that sorts the pieces: the left one, as in every Tracy demo in this repository.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:339 (MontessoriScene.populate)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:457 (ShapeSortingPlan.build)`

#### `MontessoriScene.build_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L306-L326`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L306-L326) (21 LOC)

```python
def build_world(self) -> World
```

**Explanation:** Create a world holding Tracy, read from its own description, which also equips
its arms and grippers with the servos a physical simulation needs, with its arms
parked and its body as solid as the pieces it holds, and stand the board and the
pieces in it.

A contact is as soft as the softer of the two shapes in it, so a solid piece
held between soft pads would still sink into them.

**Returns:** `World` — The world.

**Implementation Details:**
- Key calls: `self.populate`, `arm.get_joint_state_by_type(StaticJointState.PARK).apply_to`, `arm.get_joint_state_by_type`, `self.solid_contact.contact_parameters(friction=ContactFriction()).apply_to`, `self.solid_contact.contact_parameters`, `ContactFriction`, `Tracy.from_world`, `URDFParser.from_file(Tracy.get_ros_file_path()).create_world`, `URDFParser.from_file`, `Tracy.get_ros_file_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py:73 (MujocoRunner.run)`, `coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:43 (RvizRunner.run)`

#### `MontessoriScene.populate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L328-L351`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L328-L351) (24 LOC)

```python
def populate(self, *, world: World) -> None
```

**Explanation:** Stand the shape-sorting board and the loose pieces on Tracy's table.

The board is bolted down, while every piece hangs off a connection with six
degrees of freedom, which is what lets the robot take it somewhere else.

**Parameters:**
- `world`: `World` — The world holding Tracy.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `self._stand_the_board`, `enumerate`, `self.pieces.shapes().items`, `self.pieces.shapes`, `self._stand_piece`, `PrefixedName`, `self.grip.grasp_height`, `self.sorting_arm`, `world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:325 (MontessoriScene.build_world)`

#### `MontessoriScene._stand_the_board`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L353-L378`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L353-L378) (26 LOC)

```python
def _stand_the_board(self, *, world: World) -> None
```

**Explanation:** Instantiates `self.board` via `self.shape_sorting_board.body`, applies `self.solid_contact` parameters to it, adds it to `world`, and bolts it to `world.root` via a `FixedConnection` positioned at `(board_x, board_y, table_top_z - geometry.bottom)` so its underside sits flush on Tracy's table.

**Contract (Docstring):** Bolt the board to the table straight in front of Tracy.

**Parameters:**
- `world`: `World` — The world being built, already open for modification.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.board`
- Key calls: `world.add_connection`, `FixedConnection.create_with_dofs`, `PrefixedName`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `world.add_kinematic_structure_entity`, `self.solid_contact.contact_parameters(friction=ContactFriction()).apply_to`, `self.solid_contact.contact_parameters`, `ContactFriction`, `self.shape_sorting_board.body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:342 (MontessoriScene.populate)`

#### `MontessoriScene._stand_piece`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L380-L424`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L380-L424) (45 LOC)

```python
def _stand_piece(self, *, world: World, name: PrefixedName, shape: Shape, row_y: float, grasp_height: float) -> ShapeSortingPiece
```

**Explanation:** Creates a loose sorting-piece `Body` with identical collision and deep-copied visual `ShapeCollection` centered at its frame, mounts it to `world.root` via a `Connection6DoF` at `(piece_row_x, row_y, table_top_z + resting_clearance + piece_height / 2)`, applies stiff grasped-object contact friction, and registers a `ShapeSortingPiece` semantic annotation with `grasp_height`.

**Contract (Docstring):** Stand one loose piece in the row in front of Tracy.

**Parameters:**
- `world`: `World` — The world being built, already open for modification.
- `name`: `PrefixedName` — The name the piece's body carries.
- `shape`: `Shape` — The piece's geometry, centred on its own origin.
- `row_y`: `float` — Where along the row it stands.
- `grasp_height`: `float` — How far above its bottom face the piece is gripped.

**Returns:** `ShapeSortingPiece` — The piece.

**Implementation Details:**
- Key calls: `world.add_semantic_annotations`, `ShapeSortingPiece`, `self.solid_contact.contact_parameters(friction=ContactParameters.create_for_grasped_object().friction).apply_to`, `self.solid_contact.contact_parameters`, `ContactParameters.create_for_grasped_object`, `world.add_connection`, `Connection6DoF.create_with_dofs`, `PrefixedName`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `world.add_kinematic_structure_entity` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:344 (MontessoriScene.populate)`

### Class `ShapeSortingPlan`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L431-L493`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L431-L493) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The plan that picks every piece of a scene up in turn and lets it go over the hole
it fits through.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene` | `MontessoriScene` | *(required)* | The scene whose pieces are sorted. |
| `release_height` | `float` | `0.01` | How far above the board's lid a piece is let go of, so it drops into its hole rather than being pushed against the lid. |

#### `ShapeSortingPlan.build`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L448-L472`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L448-L472) (25 LOC)

```python
def build(self, *, context: StatechartContext) -> Statechart
```

**Explanation:** Builds the Tracy Montessori sorting `Statechart` inside `context` as a `Sequence` that parks all arms, iterates over `(piece, hole)` in `self.scene.holes_of_pieces` appending `PickUpAction` and `PlaceAction` (targeting `release_pose_over(hole=hole, world=context.world)`) for `sorting_arm`, and ends by parking all arms again.

**Contract (Docstring):** The plan begins by parking the arms: a simulated Tracy starts parked already,
the real one wherever it was left.

**Parameters:**
- `context`: `StatechartContext` — The context of the executor that performs the plan.

**Returns:** `Statechart` — The statechart that sorts the pieces.

**Implementation Details:**
- Key calls: `statechart.add_node`, `Sequence`, `Statechart`, `actions.append`, `ParkArmsAction`, `self.scene.holes_of_pieces.items`, `piece.grasp_candidates`, `PickUpAction`, `PlaceAction`, `self.release_pose_over` (+2 more)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ShapeSortingPlan.release_pose_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L474-L493`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L474-L493) (20 LOC)

```python
def release_pose_over(self, *, hole: HoleShape, world: World) -> Pose
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `hole`: `HoleShape` — The hole a piece is sorted into.
- `world`: `World` — The world the board stands in.

**Returns:** `Pose` — Where that piece is let go of: straight above the hole, `release_height` above the lid. The piece keeps the orientation it stood in, which is the hole's.

**Implementation Details:**
- Key calls: `world.transform`, `Pose.from_xyz_rpy`, `self.scene.shape_sorting_board.geometry.hole_of_shape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:466 (ShapeSortingPlan.build)`

### Class `DemoRunner`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L500-L515`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L500-L515) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Carries the sorting plan out in one way: physically simulated, kinematically
simulated, or on the real robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene` | `MontessoriScene` | `field(default_factory=MontessoriScene)` | The scene the pieces are sorted in. |

#### `DemoRunner.run`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L512-L515`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py#L512-L515) (4 LOC)

```python
@abstractmethod
def run(self) -> None
```

**Explanation:** Build the scene, build the plan that sorts its pieces, and carry the plan out.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
