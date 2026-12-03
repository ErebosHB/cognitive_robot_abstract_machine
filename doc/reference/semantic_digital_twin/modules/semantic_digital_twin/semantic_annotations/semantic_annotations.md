[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.semantic_annotations`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py) (3011 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 172 classes, 1 top-level functions, 60 total functions/methods (55 active, 5 test-only, 0 unreferenced)

## Overview

Core domain ontology defining 170+ concrete `SemanticAnnotation` classes for indoor environments, furniture, appliances, containers, doors, handles, floors, walls, elevators, rooms, food, cutlery, and tools (`Tool`, `ToolWithHandle`, `Floor`, `Door`, `Handle`, `Wall`, `Elevator`, `SemanticEnvironmentAnnotation`, etc.) with default geometry specs, grasp candidates, and navigation/tool helpers.

> **Module docstring:** Semantic annotations of the furniture, appliances, doors, handles and other things a
world contains.

## Contents

- **Top-Level Functions:** [`_axial_top_down_grasp_candidates`](#_axial_top_down_grasp_candidates)
- **Classes:** [`Furniture`](#class-furniture) (0 methods), [`Handle`](#class-handle) (4 methods), [`Dishwasher`](#class-dishwasher) (1 methods), [`WashingMachine`](#class-washingmachine) (1 methods), [`Aperture`](#class-aperture) (4 methods), [`EntryWay`](#class-entryway) (1 methods), [`Door`](#class-door) (5 methods), [`DoubleDoor`](#class-doubledoor) (1 methods), [`Drawer`](#class-drawer) (2 methods), [`Elevator`](#class-elevator) (6 methods), [`ShelfLayer`](#class-shelflayer) (0 methods), [`Table`](#class-table) (0 methods), [`CounterTop`](#class-countertop) (0 methods), [`KitchenIsland`](#class-kitchenisland) (0 methods), [`Cabinet`](#class-cabinet) (1 methods), [`Fridge`](#class-fridge) (0 methods), [`TumbleDryer`](#class-tumbledryer) (1 methods), [`Oven`](#class-oven) (0 methods), [`Dresser`](#class-dresser) (0 methods), [`Cupboard`](#class-cupboard) (0 methods), [`Wardrobe`](#class-wardrobe) (0 methods), [`Floor`](#class-floor) (3 methods), [`Room`](#class-room) (0 methods), [`Kitchen`](#class-kitchen) (0 methods), [`Bedroom`](#class-bedroom) (0 methods), [`Bathroom`](#class-bathroom) (0 methods), [`LivingRoom`](#class-livingroom) (0 methods), [`Level`](#class-level) (1 methods), [`GroundFloor`](#class-groundfloor) (0 methods), [`FirstFloor`](#class-firstfloor) (0 methods), [`SecondFloor`](#class-secondfloor) (0 methods), [`Wall`](#class-wall) (4 methods), [`Container`](#class-container) (0 methods), [`Cookware`](#class-cookware) (0 methods), [`Tableware`](#class-tableware) (0 methods), [`Bottle`](#class-bottle) (0 methods), [`Statue`](#class-statue) (0 methods), [`SoapBottle`](#class-soapbottle) (0 methods), [`WineBottle`](#class-winebottle) (0 methods), [`MustardBottle`](#class-mustardbottle) (0 methods), [`DrinkingContainer`](#class-drinkingcontainer) (0 methods), [`Cup`](#class-cup) (0 methods), [`Mug`](#class-mug) (0 methods), [`CookingContainer`](#class-cookingcontainer) (0 methods), [`Lid`](#class-lid) (0 methods), [`Pan`](#class-pan) (0 methods), [`PanLid`](#class-panlid) (0 methods), [`Pot`](#class-pot) (0 methods), [`PotLid`](#class-potlid) (0 methods), [`Plate`](#class-plate) (0 methods), [`Rim`](#class-rim) (1 methods), [`Bowl`](#class-bowl) (0 methods), [`Food`](#class-food) (0 methods), [`TunaCan`](#class-tunacan) (0 methods), [`Bread`](#class-bread) (0 methods), [`CheezeIt`](#class-cheezeit) (0 methods), [`Pringles`](#class-pringles) (0 methods), [`GelatinBox`](#class-gelatinbox) (0 methods), [`TomatoSoup`](#class-tomatosoup) (0 methods), [`Candy`](#class-candy) (0 methods), [`Noodles`](#class-noodles) (0 methods), [`Cereal`](#class-cereal) (0 methods), [`Milk`](#class-milk) (0 methods), [`SaltContainer`](#class-saltcontainer) (0 methods), [`UnknownObject`](#class-unknownobject) (0 methods), [`Produce`](#class-produce) (0 methods), [`Fruit`](#class-fruit) (0 methods), [`FruitPart`](#class-fruitpart) (0 methods), [`Peel`](#class-peel) (0 methods), [`Flesh`](#class-flesh) (0 methods), [`CitrusSegment`](#class-citrussegment) (0 methods), [`Core`](#class-core) (0 methods), [`Seed`](#class-seed) (0 methods), [`Stem`](#class-stem) (0 methods), [`Pit`](#class-pit) (0 methods), [`SeedChamber`](#class-seedchamber) (0 methods), [`Pith`](#class-pith) (0 methods), [`Vegetable`](#class-vegetable) (0 methods), [`TomatoPeel`](#class-tomatopeel) (0 methods), [`TomatoFlesh`](#class-tomatoflesh) (0 methods), [`TomatoSeedChamber`](#class-tomatoseedchamber) (0 methods), [`Tomato`](#class-tomato) (0 methods), [`Lettuce`](#class-lettuce) (0 methods), [`Carrot`](#class-carrot) (0 methods), [`ApplePeel`](#class-applepeel) (0 methods), [`AppleFlesh`](#class-appleflesh) (0 methods), [`Apple`](#class-apple) (0 methods), [`AvocadoPeel`](#class-avocadopeel) (0 methods), [`AvocadoFlesh`](#class-avocadoflesh) (0 methods), [`Avocado`](#class-avocado) (0 methods), [`BananaPeel`](#class-bananapeel) (0 methods), [`BananaFlesh`](#class-bananaflesh) (0 methods), [`Banana`](#class-banana) (0 methods), [`CucumberFlesh`](#class-cucumberflesh) (0 methods), [`Cucumber`](#class-cucumber) (0 methods), [`CitrusFruit`](#class-citrusfruit) (0 methods), [`OrangePeel`](#class-orangepeel) (0 methods), [`Orange`](#class-orange) (0 methods), [`PeachPeel`](#class-peachpeel) (0 methods), [`Peach`](#class-peach) (0 methods), [`StrawberryFlesh`](#class-strawberryflesh) (0 methods), [`StrawberryPith`](#class-strawberrypith) (0 methods), [`Strawberry`](#class-strawberry) (0 methods), [`WatermelonPeel`](#class-watermelonpeel) (0 methods), [`WatermelonFlesh`](#class-watermelonflesh) (0 methods), [`Watermelon`](#class-watermelon) (0 methods), [`EggPart`](#class-eggpart) (0 methods), [`Shell`](#class-shell) (0 methods), [`Albumen`](#class-albumen) (0 methods), [`Yolk`](#class-yolk) (0 methods), [`EggShell`](#class-eggshell) (0 methods), [`Egg`](#class-egg) (0 methods), [`Salt`](#class-salt) (0 methods), [`CoffeeTable`](#class-coffeetable) (0 methods), [`DiningTable`](#class-diningtable) (0 methods), [`SideTable`](#class-sidetable) (0 methods), [`Desk`](#class-desk) (0 methods), [`Chair`](#class-chair) (0 methods), [`OfficeChair`](#class-officechair) (0 methods), [`Armchair`](#class-armchair) (0 methods), [`TrashCan`](#class-trashcan) (1 methods), [`Shelf`](#class-shelf) (0 methods), [`Bed`](#class-bed) (0 methods), [`Sofa`](#class-sofa) (0 methods), [`Sink`](#class-sink) (0 methods), [`Kettle`](#class-kettle) (0 methods), [`Decor`](#class-decor) (0 methods), [`WallDecor`](#class-walldecor) (0 methods), [`Cloth`](#class-cloth) (0 methods), [`Poster`](#class-poster) (0 methods), [`WallPanel`](#class-wallpanel) (0 methods), [`Potato`](#class-potato) (0 methods), [`GarbageBin`](#class-garbagebin) (0 methods), [`Drone`](#class-drone) (0 methods), [`ProcthorBox`](#class-procthorbox) (0 methods), [`Houseplant`](#class-houseplant) (0 methods), [`SprayBottle`](#class-spraybottle) (0 methods), [`Vase`](#class-vase) (0 methods), [`Book`](#class-book) (0 methods), [`BookFront`](#class-bookfront) (0 methods), [`SaltPepperShaker`](#class-saltpeppershaker) (0 methods), [`Cutlery`](#class-cutlery) (2 methods), [`Fork`](#class-fork) (0 methods), [`Knife`](#class-knife) (0 methods), [`Spoon`](#class-spoon) (0 methods), [`Pencil`](#class-pencil) (0 methods), [`Pen`](#class-pen) (0 methods), [`ShapeSortingPiece`](#class-shapesortingpiece) (1 methods), [`Baseball`](#class-baseball) (0 methods), [`BottleCap`](#class-bottlecap) (1 methods), [`BoltHead`](#class-bolthead) (1 methods), [`BoltShaft`](#class-boltshaft) (0 methods), [`Bolt`](#class-bolt) (2 methods), [`Agent`](#class-agent) (0 methods), [`Human`](#class-human) (0 methods), [`Parcel`](#class-parcel) (0 methods), [`SemanticEnvironmentAnnotation`](#class-semanticenvironmentannotation) (2 methods), [`RoomWithWallsAndDoors`](#class-roomwithwallsanddoors) (0 methods), [`DoorWithType`](#class-doorwithtype) (0 methods), [`Leg`](#class-leg) (0 methods), [`Cooktop`](#class-cooktop) (0 methods), [`Tool`](#class-tool) (4 methods), [`ToolWithHandle`](#class-toolwithhandle) (2 methods), [`Whisk`](#class-whisk) (1 methods), [`CuttingKnife`](#class-cuttingknife) (1 methods), [`PouringCup`](#class-pouringcup) (1 methods), [`Sponge`](#class-sponge) (2 methods), [`Screwdriver`](#class-screwdriver) (2 methods), [`Microwave`](#class-microwave) (0 methods), [`Hood`](#class-hood) (0 methods), [`Toaster`](#class-toaster) (0 methods), [`CoffeeMachine`](#class-coffeemachine) (0 methods)

## Top-Level Functions

### `_axial_top_down_grasp_candidates`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2462-L2487`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2462-L2487) (26 LOC)

```python
def _axial_top_down_grasp_candidates(graspable: IsGraspable) -> list[GraspCandidate]
```

**Explanation:** Helper function generating `graspable.grasp_candidate_count` evenly spaced axial `GraspCandidate` poses around `graspable.root`'s origin over `[0, 2*pi)`. Each pose approaches along local `-X` (`Vector3(-1, 0, 0)`) with its Y axis rotated by `angle` in the YZ plane.

**Contract (Docstring):** Generate evenly rotated top-down grasps along local `-X` at `graspable.root`'s
origin.

**Parameters:**
- `graspable`: `IsGraspable` — The annotation offering the grasp candidates.

**Returns:** `list[GraspCandidate]` — The generated grasp candidates in `graspable.root`'s frame.

**Implementation Details:**
- Key calls: `GraspCandidate`, `Pose`, `Point3`, `RotationMatrix.from_vectors`, `Vector3`, `float`, `np.cos`, `np.sin`, `np.linspace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2503 (BoltHead.default_grasp_candidates)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2554 (Bolt.default_grasp_candidates)`

## Classes

### Class `Furniture`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L139-L142`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L139-L142) | **Bases:** `SemanticAnnotation`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 9 prod, 0 test

A semantic annotation that represents a piece of furniture.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Handle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L146-L244`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L146-L244) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

A handle is a physical entity that can be grasped by a hand or a robotic gripper to
open or close an object.

#### `Handle.grasp_strategy`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L153-L154`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L153-L154) (2 LOC)

```python
@classproperty
def grasp_strategy(cls) -> GraspStrategy
```

**Explanation:** Class-level property returning `GraspABar()`.

**Returns:** `GraspStrategy` — Where the annotation may be grasped.

**Implementation Details:**
- Key calls: `GraspABar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_strategy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_strategy`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:318 (test_bowl_grasps_approach_from_above)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:329 (test_bowl_grasp_fingers_close_across_the_rim_wall)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:344 (test_bowl_grasps_close_on_the_middle_of_the_wall)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:119 (test_drawn_grasps_lie_where_the_annotation_states)`

#### `Handle._create_handle_geometry`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L157-L179`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L157-L179) (23 LOC)

```python
@classmethod
def _create_handle_geometry(cls, scale: Scale, thickness: float=0.0) -> SimpleEvent
```

**Explanation:** Create a box event representing the handle.

**Parameters:**
- `scale`: `Scale` — The scale of the handle.
- `thickness`: `float` = `0.0` — The thickness of the handle walls.

**Returns:** `SimpleEvent` — Returns `SimpleEvent.from_data({SpatialVariables.x.value: x_interval, SpatialVariables.y.value: y_interval, SpatialVariables.z.value: z_interval})`.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:206 (Handle.get_default_root_kinematic_structure_entity_specification)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:207 (Handle.get_default_root_kinematic_structure_entity_specification)`

#### `Handle.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L182-L214`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L182-L214) (33 LOC)

```python
@classmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None, *, thickness: float=0.005) -> BodySpecification
```

**Explanation:** Classmethod building the default hollow-bar `BodySpecification` for a `Handle`, defaulting `scale` to `Scale(0.05, 0.02, 0.1)`. It validates `scale.y <= scale.z` (raising `HandleWiderThanLong` otherwise), subtracts an inset inner box (`thickness=0.005`) from the outer handle event produced by `_create_handle_geometry`, and returns `BodySpecification.from_event`.

**Contract (Docstring):** Build the default handle body specification, matching the hollow handle geometry
generated by `create_with_new_body_in_world`.

**Parameters:**
- `name`: `str | None` = `None` — The name of bodies created from the specification.
- `scale`: `Scale | None` = `None` — The scale of the handle: depth as x, width as y and length as z. Defaults to `Scale(0.05, 0.02, 0.1)`.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.
- `thickness`: `float` = `0.005` — The thickness of the handle walls.

**Returns:** `BodySpecification` — A body specification with the handle geometry.

**Implementation Details:**
- Key calls: `BodySpecification.from_event`, `cls._create_handle_geometry(scale=scale, thickness=thickness).as_composite_set`, `cls._create_handle_geometry`, `cls._create_handle_geometry(scale=scale).as_composite_set`, `HandleWiderThanLong`, `Scale`
- Raises: `HandleWiderThanLong` (If the width of `scale` exceeds its length.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 19)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootBody.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:104 (SingleDoorRoom.spawn)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2395 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2243 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2154 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1896 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1828 (KitchenEnvironment._build_environment_furniture)` (+7 more)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:100 (TestFactories.test_handle_factory)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:904 (TestFactories.test_handle_with_thickness)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1087 (TestFactories.test_characterize_handle_geometry)`, `test/semantic_digital_twin_test/test_specifications.py:280 (test_nested_annotation_on_non_part_whole_field_raises)`, `test/semantic_digital_twin_test/test_specifications.py:1631 (test_default_spec_matches_handle)` (+14 more)

#### `Handle.default_grasp_candidates`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L216-L244`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L216-L244) (29 LOC)

```python
def default_grasp_candidates(self) -> list[GraspCandidate]
```

**Explanation:** Generates four orthogonal `GraspCandidate` poses centered on the handle's bounding-box midpoint (`mesh.bounds.mean(axis=0)`) approaching from each side perpendicular to the handle bar. It identifies the bar axis via `np.argmax(mesh.extents)` (raising `NoGraspGeometry` if `self.root` has no collision geometry) and constructs orientations with `x=approach` and `y=bar_direction.cross(approach)` in `self.root`'s frame.

**Contract (Docstring):** The grasps at the centre of the handle's bar that close around it, one
approaching from each of the four sides around it.

The bar runs along the longest extent of the root's collision geometry.

**Returns:** `list[GraspCandidate]` — The grasps offered while no model is given: the object at its own origin, approached from evenly spaced yaws about its z-axis, which needs no knowledge of its shape.

**Implementation Details:**
- Key calls: `GraspCandidate`, `Pose`, `Point3.from_iterable`, `mesh.bounds.mean`, `RotationMatrix.from_vectors`, `bar_direction.cross`, `map`, `np.delete`, `np.eye`, `Vector3.from_iterable` (+3 more)
- Raises: `NoGraspGeometry` (If the root body has no collision geometry to tell which way the bar runs.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates`

### Class `Dishwasher`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L248-L259`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L248-L259) | **Bases:** `HasCaseAsRootBody`, `HasDoors`, `HasDrawers` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 10 prod, 7 test

A dishwasher is a kitchen appliance used for cleaning dishes, utensils, and
cookware.

It typically has a front door that opens to reveal racks for loading dirty items and
a control panel for selecting wash cycles.

#### `Dishwasher._hole_direction_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L258-L259`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L258-L259) (2 LOC)

```python
@classproperty
def _hole_direction_axis(cls) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`):** The unit vector along the direction of the physical hole of the geometry, without
a reference frame.

Used to build this type's default geometry before any instance/root body exists to
serve as a reference frame. Use `hole_direction` instead once an instance
exists.

Class-level property returning `Vector3.NEGATIVE_X()`.

**Returns:** `Vector3` — Returns `Vector3.NEGATIVE_X()`.

**Implementation Details:**
- Key calls: `Vector3.NEGATIVE_X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`

### Class `WashingMachine`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L263-L272`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L263-L272) | **Bases:** `HasCaseAsRootBody`, `HasDoors`, `HasDrawers` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A washing machine is a household appliance that washes laundry in a drum.

It typically has a front door to load the drum and a pull-out detergent drawer.

#### `WashingMachine._hole_direction_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L271-L272`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L271-L272) (2 LOC)

```python
@classproperty
def _hole_direction_axis(cls) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`):** The unit vector along the direction of the physical hole of the geometry, without
a reference frame.

Used to build this type's default geometry before any instance/root body exists to
serve as a reference frame. Use `hole_direction` instead once an instance
exists.

Class-level property returning `Vector3.NEGATIVE_X()`.

**Returns:** `Vector3` — Returns `Vector3.NEGATIVE_X()`.

**Implementation Details:**
- Key calls: `Vector3.NEGATIVE_X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`

### Class `Aperture`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L276-L367`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L276-L367) | **Bases:** `HasRootRegion` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 10 prod, 30 test

An opening in a physical entity.

An example is like a hole in a wall that can be used to enter a room.

#### `Aperture.create_with_new_region_in_world_from_body`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L284-L299`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L284-L299) (16 LOC)

```python
@classmethod
def create_with_new_region_in_world_from_body(cls, name: str, world: World, body: Body, parent_T_self: HomogeneousTransformationMatrix | None=None) -> Self
```

**Explanation:** Classmethod that spawns a new `Aperture` region in `world` sized to match an existing `body`'s collision bounding box. It updates forward kinematics via `world.update_forward_kinematics()`, extracts `body.collision.as_bounding_box_collection_in_frame(body).bounding_box().scale`, and delegates to `cls.create_with_new_region_in_world`.

**Parameters:**
- `name`: `str`
- `world`: `World`
- `body`: `Body`
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.create_with_new_region_in_world`, `body.collision.as_bounding_box_collection_in_frame(body).bounding_box`, `body.collision.as_bounding_box_collection_in_frame`, `world.update_forward_kinematics`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:397 (TestFactories.test_aperture_from_body_factory)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:420 (TestFactories.test_has_aperture_factory)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1285 (test_add_routes_aperture_with_cut)`

#### `Aperture._mount_strategy`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L301-L319`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L301-L319) (19 LOC)

```python
def _mount_strategy(self, *, main_has_root_body_annotation: HasRootBody, relationship: IsPartWholeRelationship) -> None
```

**Explanation:** Cut this aperture out of the whole's geometry when the relationship calls for
it, then mount as a kinematic child.

An aperture mounted into a field that does not remove geometry marks a passage
rather than a hole, so the whole keeps its material.

**Parameters:**
- `main_has_root_body_annotation`: `HasRootBody` — The annotation (the whole) this one is being added to as a part.
- `relationship`: `IsPartWholeRelationship` — The metadata of the part-whole relationship field being mounted into, describing how the mount affects the whole.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super()._mount_strategy`, `super`, `self._remove_aperture_geometry_from_parent`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity._mount_strategy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity._mount_strategy`

#### `Aperture._remove_aperture_geometry_from_parent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L321-L342`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L321-L342) (22 LOC)

```python
def _remove_aperture_geometry_from_parent(self, parent: HasRootBody)
```

**Explanation:** Remove the geometry of the aperture from the parent body's collision and visual
geometry.

**Parameters:**
- `parent`: `HasRootBody` — The parent from which the aperture geometry is removed.

**Implementation Details:**
- Key calls: `BoundingBoxCollection.from_event(VolumetricBoundingBox, parent.root, new_wall_event).as_shapes`, `BoundingBoxCollection.from_event`, `parent.root.collision.as_bounding_box_collection_in_frame`, `self.root.area.as_bounding_box_collection_in_frame`, `world.update_forward_kinematics`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:315 (Aperture._mount_strategy)`

#### `Aperture.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L345-L367`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L345-L367) (23 LOC)

```python
@classmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None) -> RegionSpecification
```

**Explanation:** Build the default region specification whose `area` geometry matches what
`create_with_new_region_in_world` generates from `scale`.

**Parameters:**
- `name`: `str | None` = `None` — The name of regions created from the specification.
- `scale`: `Scale | None` = `None` — The scale used to generate the region area geometry. Defaults to `Scale()`.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.

**Returns:** `RegionSpecification` — A region specification with a single box area derived from `scale`.

**Implementation Details:**
- Key calls: `RegionSpecification.from_event`, `scale.to_simple_event().as_composite_set`, `scale.to_simple_event`, `Scale`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasRootRegion.get_default_root_kinematic_structure_entity_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootRegion.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`
- Overridden by: `semantic_digital_twin.semantic_annotations.semantic_annotations.EntryWay.get_default_root_kinematic_structure_entity_specification`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1708 (test_default_spec_matches_aperture_region)`, `test/semantic_digital_twin_test/test_specifications.py:1771 (test_annotation_spec_aperture_region)`, `test/semantic_digital_twin_test/test_specifications.py:1807 (_spawn_with_parts)`, `test/semantic_digital_twin_test/test_specifications.py:1896 (test_nested_aperture_cuts_geometry)`, `test/semantic_digital_twin_test/test_specifications.py:1912 (test_nested_list_valued_parts_on_to_many_field)` (+4 more)

### Class `EntryWay`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L371-L404`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L371-L404) | **Bases:** `Aperture` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 12 test

The passage a door covers.

It is coextensive with the closed door leaf and stays in place while the door
swings; mounting it on a `Wall` cuts the doorway out of the wall.

#### `EntryWay.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L380-L404`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L380-L404) (25 LOC)

```python
@classmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None, *, color: Color | None=None) -> RegionSpecification
```

**Explanation:** Classmethod building the default `RegionSpecification` for an `EntryWay` passage: a box of `scale` (defaulting to `Scale()`) dyed translucent white (`opacity=0.2`) via `RegionSpecification.box` so the passage is visible without obscuring the door leaf.

**Contract (Docstring):** Build the default entry way region specification: a box coextensive with the
door leaf, translucent so the passage is visible without occluding the door.

**Parameters:**
- `name`: `str | None` = `None` — The name of regions created from the specification.
- `scale`: `Scale | None` = `None` — The scale of the passage. Defaults to `Scale()`.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.
- `color`: `Color | None` = `None` — The colour of the passage. Defaults to translucent white.

**Returns:** `RegionSpecification` — A region specification with the passage geometry.

**Implementation Details:**
- Key calls: `RegionSpecification.box`, `Scale`, `Color.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.semantic_annotations.semantic_annotations.Aperture.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootRegion.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:488 (Door.get_annotation_specification)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1807 (_spawn_with_parts)`, `test/semantic_digital_twin_test/test_specifications.py:2481 (test_caller_supplied_entry_way_specification_replaces_the_default)`

### Class `Door`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L408-L579`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L408-L579) | **Bases:** `HasHandle`, `HasMovableJoint` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

A door is a physical entity that has covers an opening, has a movable body and a
handle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entry_way` | `EntryWay \| None` | `field(default=None, metadata=IsPartWholeRelationship(mounts_part_on_parent_of_whole=True).as_dict())` | The entry way of the door: the passage the door covers.  It hangs from what the door hangs from, where it covers the leaf as it stands when mounted, so it stays in place while the door swings and leaves the door's geometry intact; mounting the same entry way on a `Wall` cuts the doorway out of it. |

#### `Door._mount_strategy`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L426-L448`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L426-L448) (23 LOC)

```python
def _mount_strategy(self, *, main_has_root_body_annotation: HasRootBody, relationship: IsPartWholeRelationship) -> None
```

**Explanation:** Extends `HasRootBody._mount_strategy`: an `entry_way` that still
hangs from the door's previous parent moves with the door, while one already
mounted elsewhere, such as in a `Wall`, stays.

**Parameters:**
- `main_has_root_body_annotation`: `HasRootBody` — The annotation (the whole) this one is being added to as a part.
- `relationship`: `IsPartWholeRelationship` — The metadata of the part-whole relationship field being mounted into, describing how the mount affects the whole.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._world.move_branch`, `super()._mount_strategy`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity._mount_strategy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity._mount_strategy`

#### `Door.default_scale`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L451-L456`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L451-L456) (6 LOC)

```python
@classproperty
def default_scale(cls) -> Scale
```

**Explanation:** The scale the door's geometry and its entry way are built from when the caller
supplies none.

**Returns:** `Scale` — Returns `Scale(0.03, 1, 2)`.

**Implementation Details:**
- Key calls: `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:523 (Door.get_default_root_kinematic_structure_entity_specification)`

#### `Door.get_annotation_specification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L459-L501`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L459-L501) (43 LOC)

```python
@classmethod
def get_annotation_specification(cls, name: str, root_specification: KinematicStructureEntitySpecification, *, parent_connection_specification: ConnectionSpecification | None=None, annotation_kwargs: dict | None=None, part_specifications: dict | None=None) -> SemanticAnnotationWithRootSpecification[Self]
```

**Explanation:** Classmethod override that automatically bundles a coextensive `EntryWay` part specification (`f'{name}_entry_way'`) sized to `root_specification.scale` into every `Door` annotation specification. Any caller-supplied `'entry_way'` key in `part_specifications` overrides the default before delegating to `super().get_annotation_specification`.

**Contract (Docstring):** Extend the door specification with its entry way, declared as a nested part so a
door always carries the passage it covers.

The entry way is coextensive with the door leaf, so it is sized from the root
specification's own geometry rather than from a separately supplied scale. A
caller-supplied `entry_way` entry replaces the default one.

**Parameters:**
- `name`: `str` — The name of the annotation and its root entity.
- `root_specification`: `KinematicStructureEntitySpecification` — The specification of the door's root body.
- `parent_connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the root to its parent.
- `annotation_kwargs`: `dict | None` = `None` — Inert keyword arguments for the annotation constructor.
- `part_specifications`: `dict | None` = `None` — Nested annotation parts keyed by part-whole relationship field name.

**Returns:** `SemanticAnnotationWithRootSpecification[Self]` — The annotation specification.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().get_annotation_specification`, `super`, `EntryWay.get_annotation_specification`, `EntryWay.get_default_root_kinematic_structure_entity_specification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 11)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_annotation_specification`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:197 (ApartmentEnvironment._build_wardrobe)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:111 (SingleDoorRoom.spawn)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1549 (test_connection_T_child_survives_orm_round_trip)`, `test/semantic_digital_twin_test/test_specifications.py:1753 (test_annotation_spec_active_door)`, `test/semantic_digital_twin_test/test_specifications.py:1805 (_spawn_with_parts)`, `test/semantic_digital_twin_test/test_specifications.py:1835 (test_door_joint_survives_mounting_the_door_as_a_part)`, `test/semantic_digital_twin_test/test_specifications.py:2278 (test_entry_way_matches_custom_door_geometry)` (+6 more)

#### `Door.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L504-L528`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L504-L528) (25 LOC)

```python
@classmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None) -> BodySpecification
```

**Explanation:** Classmethod building a solid box `BodySpecification` for a `Door` leaf, defaulting `scale` to `cls.default_scale`. It enforces that `scale.x` is strictly the smallest dimension (`scale.x < scale.y and scale.x < scale.z`), raising `InvalidPlaneDimensions` otherwise, before delegating to `super().get_default_root_kinematic_structure_entity_specification`.

**Contract (Docstring):** Build the default door body specification.

The door geometry is the base solid box; the `EntryWay` is a nested part
specification and is not part of the door's own geometry.

**Parameters:**
- `name`: `str | None` = `None` — The name of bodies created from the specification.
- `scale`: `Scale | None` = `None` — The scale of the door. `scale.x` must be the smallest dimension. Defaults to `default_scale`.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.

**Returns:** `BodySpecification` — A body specification with the door box geometry.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().get_default_root_kinematic_structure_entity_specification`, `super`, `InvalidPlaneDimensions`
- Raises: `InvalidPlaneDimensions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 14)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootBody.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:113 (SingleDoorRoom.spawn)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1551 (test_connection_T_child_survives_orm_round_trip)`, `test/semantic_digital_twin_test/test_specifications.py:1665 (test_default_spec_matches_door)`, `test/semantic_digital_twin_test/test_specifications.py:1673 (test_default_spec_door_validates_plane)`, `test/semantic_digital_twin_test/test_specifications.py:1755 (test_annotation_spec_active_door)`, `test/semantic_digital_twin_test/test_specifications.py:1807 (_spawn_with_parts)` (+9 more)

#### `Door.calculate_self_T_movable_joint`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L530-L579`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L530-L579) (50 LOC)

```python
def calculate_self_T_movable_joint(self, axis: Vector3) -> HomogeneousTransformationMatrix
```

**Explanation:** Computes the local `HomogeneousTransformationMatrix` of the door's hinge on the edge opposite `self.handle` along the cardinal rotation `axis`. Raises `MissingSemanticAnnotationError` if `self.handle is None` or `InvalidHingeActiveAxis` if `axis` is not aligned with X, Y, or Z; otherwise it inspects `self.handle.root.parent_connection.origin_expression.position` and offsets by `±scale / 2` along the axis-orthogonal dimension.

**Contract (Docstring):** Calculate where the door's hinge sits: on the edge opposite its handle.

**Parameters:**
- `axis`: `Vector3` — The axis the door swings about, in the door frame, along one of the frame's axes in either direction.

**Returns:** `HomogeneousTransformationMatrix` — The pose of the hinge in the door frame.

**Implementation Details:**
- Key calls: `abs`, `axis.to_np().tolist`, `axis.to_np`, `symbolic_math.sign`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `InvalidHingeActiveAxis`, `MissingSemanticAnnotationError`
- Raises: `InvalidHingeActiveAxis`; `MissingSemanticAnnotationError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasMovableJoint.calculate_self_T_movable_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasMovableJoint.calculate_self_T_movable_joint`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:441 (TestFactories.test_door_movable_joint_needs_a_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:456 (TestFactories.test_door_movable_joint_is_on_the_vertical_edge_opposite_the_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:472 (TestFactories.test_door_movable_joint_is_on_the_vertical_edge_opposite_the_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:490 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:489 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)` (+6 more)

### Class `DoubleDoor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L583-L609`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L583-L609) | **Bases:** `SemanticAnnotation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 2 test

A semantic annotation that represents a double door with left and right doors.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `door_0` | `Door` | `field(kw_only=True)` |  |
| `door_1` | `Door` | `field(kw_only=True)` |  |

#### `DoubleDoor.calculate_left_right_door_from_view_point`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L591-L609`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L591-L609) (19 LOC)

```python
def calculate_left_right_door_from_view_point(self, world_T_view_point: HomogeneousTransformationMatrix) -> tuple[Door, Door]
```

**Explanation:** Calculate which door is the left and which is the right door based on a given
view point.

**Parameters:**
- `world_T_view_point`: `HomogeneousTransformationMatrix` — The transformation matrix of the view point.

**Returns:** `tuple[Door, Door]` — A tuple containing the left and right door. the first door is the left door, the second door is the right door.

**Implementation Details:**
- Key calls: `world_T_view_point.inverse`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1027 (TestFactories.test_double_door_view_point)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1034 (TestFactories.test_double_door_view_point)`

### Class `Drawer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L613-L628`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L613-L628) | **Bases:** `Furniture`, `HasCaseAsRootBody`, `HasHandle`, `HasMovableJoint` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 40 prod, 50 test

#### `Drawer._hole_direction_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L615-L616`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L615-L616) (2 LOC)

```python
@classproperty
def _hole_direction_axis(cls) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`):** The unit vector along the direction of the physical hole of the geometry, without
a reference frame.

Used to build this type's default geometry before any instance/root body exists to
serve as a reference frame. Use `hole_direction` instead once an instance
exists.

Class-level property returning `Vector3.Z()`.

**Returns:** `Vector3` — Returns `Vector3.Z()`.

**Implementation Details:**
- Key calls: `Vector3.Z`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`

#### `Drawer.calculate_self_T_movable_joint`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L618-L628`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L618-L628) (11 LOC)

```python
def calculate_self_T_movable_joint(self, axis: Vector3) -> HomogeneousTransformationMatrix
```

**Explanation:** A drawer slides, which moves it the same wherever its rails sit, so they sit at
its origin.

**Parameters:**
- `axis`: `Vector3` — The axis the drawer slides along, in the drawer frame.

**Returns:** `HomogeneousTransformationMatrix` — The identity: the rails' frame is the drawer's frame.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasMovableJoint.calculate_self_T_movable_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasMovableJoint.calculate_self_T_movable_joint`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:441 (TestFactories.test_door_movable_joint_needs_a_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:456 (TestFactories.test_door_movable_joint_is_on_the_vertical_edge_opposite_the_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:472 (TestFactories.test_door_movable_joint_is_on_the_vertical_edge_opposite_the_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:490 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:489 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)` (+6 more)

### Class `Elevator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L632-L690`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L632-L690) | **Bases:** `HasCaseAsRootBody`, `HasDoors`, `HasMovableJoint` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 17 test

An elevator in the world, consists of three walls a floor, double doors for entering and a prismatic drive that moves
the elevator to other floors.

#### `Elevator._hole_direction_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L639-L640`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L639-L640) (2 LOC)

```python
@classproperty
def _hole_direction_axis(cls) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`):** The unit vector along the direction of the physical hole of the geometry, without
a reference frame.

Used to build this type's default geometry before any instance/root body exists to
serve as a reference frame. Use `hole_direction` instead once an instance
exists.

Class-level property returning `Vector3.NEGATIVE_X()`.

**Returns:** `Vector3` — Returns `Vector3.NEGATIVE_X()`.

**Implementation Details:**
- Key calls: `Vector3.NEGATIVE_X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`

#### `Elevator.calculate_self_T_movable_joint`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L642-L652`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L642-L652) (11 LOC)

```python
def calculate_self_T_movable_joint(self, axis: Vector3) -> HomogeneousTransformationMatrix
```

**Explanation:** An elevator's drive slides it, which moves it the same wherever the drive sits,
so it sits at the cabin's origin.

**Parameters:**
- `axis`: `Vector3` — The axis the cabin travels along, in the cabin frame.

**Returns:** `HomogeneousTransformationMatrix` — The identity: the drive's frame is the cabin's frame.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasMovableJoint.calculate_self_T_movable_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasMovableJoint.calculate_self_T_movable_joint`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:441 (TestFactories.test_door_movable_joint_needs_a_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:456 (TestFactories.test_door_movable_joint_is_on_the_vertical_edge_opposite_the_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:472 (TestFactories.test_door_movable_joint_is_on_the_vertical_edge_opposite_the_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:490 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:489 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)` (+6 more)

#### `Elevator.open`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L654-L661`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L654-L661) (8 LOC)

```python
def open(self)
```

**Explanation:** Opens the elevator doors

**Implementation Details:**
- Key calls: `MissingMovableJointError`
- Raises: `MissingMovableJointError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1698 (test_elevator_doors_without_a_movable_joint_cannot_be_operated)`

#### `Elevator.close`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L663-L670`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L663-L670) (8 LOC)

```python
def close(self)
```

**Explanation:** Closes the elevator doors

**Implementation Details:**
- Key calls: `MissingMovableJointError`
- Raises: `MissingMovableJointError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1698 (test_elevator_doors_without_a_movable_joint_cannot_be_operated)`

#### `Elevator.drive_position_for_floor`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L672-L682`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L672-L682) (11 LOC)

```python
def drive_position_for_floor(self, floor: Level) -> float
```

**Explanation:** Returns the target elevator joint position (`float(floor.floor_plane[0].z)`) at which the elevator cabin aligns with `floor` (`Level`). Used cross-package by `coraplex`'s `ElevatorNavigation._elevator_open_at_floor` to command multi-floor elevator travel.

**Contract (Docstring):** The drive position at which the elevator serves the given floor.

The half height accounts for the case body's origin sitting at its ground rather
than at its centre.

**Parameters:**
- `floor`: `Level` — The floor the elevator should serve.

**Returns:** `float` — The position to drive the elevator's joint to.

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:395 (ElevatorNavigation._elevator_open_at_floor)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:690 (Elevator.drive_to_floor)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1265 (test_elevator_navigation)`

#### `Elevator.drive_to_floor`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L684-L690`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L684-L690) (7 LOC)

```python
def drive_to_floor(self, floor: Level)
```

**Explanation:** Drives the elevator to the floor given

**Parameters:**
- `floor`: `Level`

**Implementation Details:**
- Key calls: `self.drive_position_for_floor`, `MissingMovableJointError`
- Raises: `MissingMovableJointError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1202 (ElevatorOperator.on_model_change)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1728 (test_elevator_without_a_movable_joint_cannot_drive)`

### Class `ShelfLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L697-L703`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L697-L703) | **Bases:** `HasSupportingSurface` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 21 prod, 4 test

A horizontal surface used for storing objects, typically found inside cabinets or on
walls.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Table`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L707-L710`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L707-L710) | **Bases:** `Furniture`, `HasSupportingSurface` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 15 prod, 31 test

A semantic annotation that represents a table.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CounterTop`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L714-L719`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L714-L719) | **Bases:** `Furniture`, `HasSupportingSurface`, `HasSink` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 17 prod, 4 test

A semantic annotation that represents a counter top.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `KitchenIsland`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L723-L728`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L723-L728) | **Bases:** `Furniture`, `HasRootBody`, `HasCabinets`, `HasCounterTop`, `HasDoors` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 2 test

A run of kitchen cabinets standing free of the walls, under one counter top.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cabinet`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L732-L735`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L732-L735) | **Bases:** `Furniture`, `HasCaseAsRootBody`, `HasDoors`, `HasDrawers` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 28 prod, 21 test

#### `Cabinet._hole_direction_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L734-L735`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L734-L735) (2 LOC)

```python
@classproperty
def _hole_direction_axis(cls) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`):** The unit vector along the direction of the physical hole of the geometry, without
a reference frame.

Used to build this type's default geometry before any instance/root body exists to
serve as a reference frame. Use `hole_direction` instead once an instance
exists.

Class-level property returning `Vector3.NEGATIVE_X()`.

**Returns:** `Vector3` — Returns `Vector3.NEGATIVE_X()`.

**Implementation Details:**
- Key calls: `Vector3.NEGATIVE_X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`

### Class `Fridge`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L739-L739`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L739-L739) | **Bases:** `Cabinet` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 10 prod, 11 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TumbleDryer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L743-L752`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L743-L752) | **Bases:** `HasCaseAsRootBody`, `HasDoors`, `HasDrawers` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A tumble dryer is a household appliance that dries laundry in a rotating drum.

It typically has a front door to load the drum and a pull-out water tank.

#### `TumbleDryer._hole_direction_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L751-L752`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L751-L752) (2 LOC)

```python
@classproperty
def _hole_direction_axis(cls) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`):** The unit vector along the direction of the physical hole of the geometry, without
a reference frame.

Used to build this type's default geometry before any instance/root body exists to
serve as a reference frame. Use `hole_direction` instead once an instance
exists.

Class-level property returning `Vector3.NEGATIVE_X()`.

**Returns:** `Vector3` — Returns `Vector3.NEGATIVE_X()`.

**Implementation Details:**
- Key calls: `Vector3.NEGATIVE_X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`

### Class `Oven`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L756-L756`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L756-L756) | **Bases:** `HasRootBody`, `HasDoors` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 10 prod, 4 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Dresser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L760-L760`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L760-L760) | **Bases:** `Cabinet` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cupboard`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L764-L764`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L764-L764) | **Bases:** `Cabinet` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Wardrobe`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L768-L768`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L768-L768) | **Bases:** `Cabinet` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 7 prod, 2 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Floor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L772-L840`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L772-L840) | **Bases:** `HasSupportingSurface` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 30 prod, 30 test

A floor that robots and furniture stand on.

#### `Floor.navigable_space`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L777-L795`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L777-L795) (19 LOC)

```python
def navigable_space(self, *, robot: AbstractRobot, margin: float) -> PlanarGraphOfBoundingBoxes
```

**Explanation:** Computes the collision-free `PlanarGraphOfBoundingBoxes` over this `Floor` for a mobile `robot` with extra clearance `margin`. Raises `MissingMobileBaseError` if `robot` is not a `HasMobileBase`, then delegates to `self.planar_free_space` using the robot's full height (`scale.z`) as `max_height` and `robot.mobile_base.base_radius + margin` as `bloat_obstacles`. Used cross-package by `coraplex`'s `PathPlanningNavigateAction._waypoints`.

**Parameters:**
- `robot`: `AbstractRobot` — A robot with a mobile base, standing on this floor.
- `margin`: `float` — How far, beyond its radius, the base is to keep from obstacles.

**Returns:** `PlanarGraphOfBoundingBoxes` — The free space above this floor that the robot's base can stand in, kept clear of every obstacle up to the robot's height by the base's radius and `margin`.

**Implementation Details:**
- Key calls: `self.planar_free_space`, `robot.as_bounding_box_collection_in_frame(robot.root).bounding_box`, `robot.as_bounding_box_collection_in_frame`, `isinstance`, `MissingMobileBaseError`
- Raises: `MissingMobileBaseError` (If the robot has no mobile base.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:279 (PathPlanningNavigateAction._waypoints)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1071 (place_robot_inside_an_obstacle_margin)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:653 (test_a_robot_navigates_only_where_its_base_keeps_its_margin_from_obstacles)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:673 (test_a_robot_without_a_mobile_base_has_no_navigable_space)`

#### `Floor.create_with_new_body_from_polytope_in_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L798-L815`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L798-L815) (18 LOC)

```python
@classmethod
def create_with_new_body_from_polytope_in_world(cls, name: str, world: World, floor_polytope: list[Point3], world_root_T_self: HomogeneousTransformationMatrix | None=None) -> Self
```

**Explanation:** Create a Floor semantic annotation with a new body defined by the given list of
Point3.

**Parameters:**
- `name`: `str` — The name of the floor body.
- `world`: `World`
- `floor_polytope`: `list[Point3]` — A list of 3D points defining the floor poly
- `world_root_T_self`: `HomogeneousTransformationMatrix | None` = `None`

**Returns:** `Self` — Returns `cls.get_annotation_specification(name, BodySpecification.from_3d_points(name, floor_polytope)).spawn(world, parent_T_self=world_root_T_self)`.

**Implementation Details:**
- Key calls: `cls.get_annotation_specification(name, BodySpecification.from_3d_points(name, floor_polytope)).spawn`, `cls.get_annotation_specification`, `BodySpecification.from_3d_points`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:510 (ProcthorRoom.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2619 (KitchenEnvironment._build_environment_rooms)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2608 (KitchenEnvironment._build_environment_rooms)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2595 (KitchenEnvironment._build_environment_rooms)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2584 (KitchenEnvironment._build_environment_rooms)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_hsr_mujoco.py:463 (test_the_floor_the_wheels_stand_on_does_not_hold_the_base_back)`, `test/semantic_digital_twin_test/test_robots/test_tiago_mujoco.py:307 (test_the_floor_the_wheels_stand_on_does_not_hold_the_turning_base_back)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:870 (TestFactories.test_floor_polytope)`

#### `Floor.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L818-L840`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L818-L840) (23 LOC)

```python
@classmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None) -> BodySpecification
```

**Explanation:** Build the default floor body specification, matching the convex-hull polytope
geometry generated by `create_with_new_body_in_world` (which derives
points from the scale bounding box).

**Parameters:**
- `name`: `str | None` = `None` — The name of bodies created from the specification.
- `scale`: `Scale | None` = `None` — The scale defining the floor polytope. Defaults to `Scale()`.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.

**Returns:** `BodySpecification` — A body specification with the floor polytope mesh.

**Implementation Details:**
- Key calls: `BodySpecification.from_3d_points`, `scale.to_bounding_box().get_points`, `scale.to_bounding_box`, `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootBody.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:80 (SingleDoorRoom.spawn)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:178 (BuildingFloor.spawn)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1684 (test_default_spec_matches_floor)`, `test/semantic_digital_twin_test/test_specifications.py:1807 (_spawn_with_parts)`

### Class `Room`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L844-L852`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L844-L852) | **Bases:** `SemanticAnnotation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 11 prod, 0 test

A closed area with a specific purpose.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `floor` | `Floor` | `field(kw_only=True)` | The room's floor. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Kitchen`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L856-L856`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L856-L856) | **Bases:** `Room` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Bedroom`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L860-L860`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L860-L860) | **Bases:** `Room` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Bathroom`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L864-L864`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L864-L864) | **Bases:** `Room` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LivingRoom`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L868-L868`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L868-L868) | **Bases:** `Room` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Level`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L872-L896`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L872-L896) | **Bases:** `HasRootRegion` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 10 prod, 3 test

A level of a building

#### `Level.floor_plane`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L878-L896`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L878-L896) (19 LOC)

```python
@property
def floor_plane(self) -> tuple[Point3, Point3]
```

**Explanation:** The floor plane of a level, expressed as two points

**Returns:** `tuple[Point3, Point3]` — The floor plane of the level

**Implementation Details:**
- Key calls: `Point3`, `self._world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:682 (Elevator.drive_position_for_floor)`

### Class `GroundFloor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L900-L900`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L900-L900) | **Bases:** `Level` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 9 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FirstFloor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L904-L904`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L904-L904) | **Bases:** `Level` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 4 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SecondFloor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L908-L908`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L908-L908) | **Bases:** `Level` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Wall`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L912-L1006`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L912-L1006) | **Bases:** `HasApertures` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 40 prod, 25 test

A wall is a physical entity that separates two spaces and can contain apertures.

Doors are a computed property.

#### `Wall.doors`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L922-L930`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L922-L930) (9 LOC)

```python
@property
def doors(self) -> Iterable[Door]
```

**Explanation:** Property that finds all `Door` semantic annotations in `self._world` whose `entry_way` region overlaps this wall. It filters `world.get_semantic_annotations_by_type(Door)` using the `InsideOf(body=door.entry_way.root, other=self.root, minimum_containment_ratio=0.1)()` predicate.

**Returns:** `Iterable[Door]`

**Implementation Details:**
- Key calls: `self._world.get_semantic_annotations_by_type`, `InsideOf(body=door.entry_way.root, other=self.root, minimum_containment_ratio=0.1)`, `InsideOf`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 14)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:379 (ElevatorNavigation._elevator_open_at_floor)`, `experiments/src/experiments/sage_10k/demos.py:207 (Sage10kGymDemo.main_entrance)`, `experiments/src/experiments/sage_10k/demos.py:765 (Sage10kSouthwesternStoreDemo.main_entrance)`, `experiments/src/experiments/sage_10k/demos.py:894 (Sage10kBrutalistStoreDemo.main_entrance)`, `experiments/src/experiments/sage_10k/demos.py:1006 (Sage10kAmericanBuffetDemo.main_entrance)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:862 (Sage10kRoom.create_in_world)` (+3 more)
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:206 (test_attach_semantic_annotation_attaches_door_and_handle_sub_parts)`, `test/semantic_digital_twin_test/test_sage_10k/test_loader.py:99 (test_different_decomposition_methods)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:488 (test_a_container_holds_a_part_reached_through_a_shapeless_helper)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_apartment_reasoning.py:434 (test_a_container_holds_the_parts_that_open_out_of_it)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_apartment_reasoning.py:439 (test_a_container_holds_the_parts_that_open_out_of_it)` (+9 more)

#### `Wall._create_wall_event`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L933-L951`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L933-L951) (19 LOC)

```python
@classmethod
def _create_wall_event(cls, scale: Scale) -> SimpleEvent
```

**Explanation:** Return the collision shapes for the wall.

A wall event is created based on the scale of the wall, and doors are removed
from the wall event. The resulting bounding box collection is converted to
shapes.

**Parameters:**
- `scale`: `Scale`

**Returns:** `SimpleEvent` — Returns `SimpleEvent.from_data({SpatialVariables.x.value: x_interval, SpatialVariables.y.value: y_interval, SpatialVariables.z.value: z_interval})`.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:976 (Wall.get_default_root_kinematic_structure_entity_specification)`

#### `Wall.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L954-L978`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L954-L978) (25 LOC)

```python
@classmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None) -> BodySpecification
```

**Explanation:** Classmethod creating the default `BodySpecification` for a `Wall` spanning `0..scale.z` in Z via `cls._create_wall_event(scale).as_composite_set()`. Enforces `scale.x < scale.y and scale.x < scale.z` (raising `InvalidPlaneDimensions` otherwise) so X is always the wall thickness axis.

**Contract (Docstring):** Build the default wall body specification, matching the geometry generated by
`create_with_new_body_in_world` (a box whose z runs `0..scale.z`).

**Parameters:**
- `name`: `str | None` = `None` — The name of bodies created from the specification.
- `scale`: `Scale | None` = `None` — The scale of the wall. `scale.x` must be the smallest dimension. Defaults to `Scale()`.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.

**Returns:** `BodySpecification` — A body specification with the wall box geometry.

**Implementation Details:**
- Key calls: `BodySpecification.from_event`, `cls._create_wall_event(scale).as_composite_set`, `cls._create_wall_event`, `InvalidPlaneDimensions`, `Scale`
- Raises: `InvalidPlaneDimensions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootBody.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:98 (SingleDoorRoom.spawn)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1696 (test_default_spec_matches_wall)`, `test/semantic_digital_twin_test/test_specifications.py:1807 (_spawn_with_parts)`, `test/semantic_digital_twin_test/test_specifications.py:1888 (test_nested_aperture_cuts_geometry)`, `test/semantic_digital_twin_test/test_specifications.py:1930 (test_nested_list_valued_parts_on_to_many_field)`, `test/semantic_digital_twin_test/test_specifications.py:2107 (test_complex_spawned_world_is_deepcopyable)`

#### `Wall.bloated_bounding_box_collection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L980-L1006`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L980-L1006) (27 LOC)

```python
def bloated_bounding_box_collection(self, origin: HomogeneousTransformationMatrix, bloat_amount: float, obstacle_height_clearance: float=0.01) -> BoundingBoxCollection[VolumetricBoundingBox, Point3]
```

**Explanation:** Returns a `BoundingBoxCollection` of this wall's bounding boxes relative to `origin`, bloated by `bloat_amount` exclusively along each box's thinner horizontal dimension (`width > depth` bloats X; otherwise Y) and by `obstacle_height_clearance` in Z. Used by `SemanticEnvironmentAnnotation.build_bloated_obstacle_collection` to avoid over-inflating doorways along wall lengths.

**Contract (Docstring):** Bloat this wall's bounding boxes along their thinner dimension only -- the
side that faces the room -- rather than symmetrically in x and y.

**Parameters:**
- `origin`: `HomogeneousTransformationMatrix` — The origin to express the bounding boxes relative to.
- `bloat_amount`: `float` — The amount to bloat by.
- `obstacle_height_clearance`: `float` = `0.01` — The amount to bloat by in z, regardless of `bloat_amount`.

**Returns:** `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The bloated bounding boxes.

**Implementation Details:**
- Key calls: `BoundingBoxCollection`, `bounding_box.bloat`, `self.as_bounding_box_collection_at_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2682 (SemanticEnvironmentAnnotation.build_bloated_obstacle_collection)`

### Class `Container`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1010-L1013`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1010-L1013) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 7 prod, 0 test

An object that holds contents and has an opening they go in and out through.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cookware`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1017-L1020`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1017-L1020) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

An object used to cook with.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Tableware`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1024-L1027`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1024-L1027) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 0 test

An object a table is set with for a meal.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Bottle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1031-L1034`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1031-L1034) | **Bases:** `Container` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 2 test

Abstract class for bottles.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Statue`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1038-L1041`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1038-L1041) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A sculpture small enough to be picked up.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SoapBottle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1045-L1048`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1045-L1048) | **Bases:** `Bottle` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A soap bottle.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WineBottle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1052-L1075`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1052-L1075) | **Bases:** `Bottle` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A wine bottle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity.glass, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The mass density of the glass the bottle is made of. |
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity.glass, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The elasticity of the glass the bottle is made of. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MustardBottle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1079-L1082`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1079-L1082) | **Bases:** `Bottle` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A mustard bottle.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DrinkingContainer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1086-L1086`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1086-L1086) | **Bases:** `Container`, `Tableware` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cup`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1090-L1093`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1090-L1093) | **Bases:** `HasHandle`, `HasRim`, `DrinkingContainer`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 39 test

A cup.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Mug`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1097-L1100`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1097-L1100) | **Bases:** `HasHandle`, `HasRim`, `DrinkingContainer` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 29 test

A mug, held by its handle.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CookingContainer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1104-L1104`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1104-L1104) | **Bases:** `Container`, `Cookware` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Lid`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1108-L1108`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1108-L1108) | **Bases:** `Cookware` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Pan`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1112-L1115`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1112-L1115) | **Bases:** `CookingContainer` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

A pan.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PanLid`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1119-L1122`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1119-L1122) | **Bases:** `Lid` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A pan lid.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Pot`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1126-L1129`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1126-L1129) | **Bases:** `CookingContainer`, `HasHandles` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 9 test

A pot.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PotLid`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1133-L1136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1133-L1136) | **Bases:** `Lid` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A pot lid.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Plate`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1140-L1143`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1140-L1143) | **Bases:** `HasSupportingSurface`, `Tableware` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

A plate.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Rim`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1147-L1154`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1147-L1154) | **Bases:** `HasDrawnGraspsByDefault` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 8 test

The upper edge of an open container's wall, which a gripper pinches from above.

#### `Rim.grasp_strategy`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1153-L1154`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1153-L1154) (2 LOC)

```python
@classproperty
def grasp_strategy(cls) -> GraspStrategy
```

**Explanation:** Class-level property returning `PinchARim()`.

**Returns:** `GraspStrategy` — Where the annotation may be grasped.

**Implementation Details:**
- Key calls: `PinchARim`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_strategy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_strategy`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:318 (test_bowl_grasps_approach_from_above)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:329 (test_bowl_grasp_fingers_close_across_the_rim_wall)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:344 (test_bowl_grasps_close_on_the_middle_of_the_wall)`

### Class `Bowl`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1158-L1162`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1158-L1162) | **Bases:** `HasRim`, `HasSupportingSurface`, `Container`, `Tableware`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 11 prod, 17 test

A bowl, grasped by pinching the wall of its rim: it offers nothing to grip at its
own origin, which is inside it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Food`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1167-L1170`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1167-L1170) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 13 prod, 2 test

A Group class for Food.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TunaCan`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1174-L1177`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1174-L1177) | **Bases:** `Food` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A tuna can.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Bread`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1181-L1202`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1181-L1202) | **Bases:** `Food` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 3 test

Bread.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity.bread_crumb, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The density of the bread's crumb. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CheezeIt`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1206-L1209`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1206-L1209) | **Bases:** `Food`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 2 test

Some type of cracker.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Pringles`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1213-L1216`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1213-L1216) | **Bases:** `Food` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

Pringles chips.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GelatinBox`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1220-L1223`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1220-L1223) | **Bases:** `Food` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 0 test

Gelatin box.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TomatoSoup`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1227-L1230`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1227-L1230) | **Bases:** `Food` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

Tomato soup.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Candy`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1234-L1239`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1234-L1239) | **Bases:** `Food`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A candy.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Noodles`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1243-L1248`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1243-L1248) | **Bases:** `Food`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A container of noodles.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cereal`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1252-L1257`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1252-L1257) | **Bases:** `Food`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 12 test

A container of cereal.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Milk`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1261-L1275`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1261-L1275) | **Bases:** `Food`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 20 prod, 50 test

A container of milk.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity.milk, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The density of the milk, which dominates a full container of it; being liquid, it has no elasticity. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SaltContainer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1279-L1282`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1279-L1282) | **Bases:** `Container`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

A container of salt.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnknownObject`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1286-L1289`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1286-L1289) | **Bases:** `HasRootBody`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 10 prod, 19 test

An object perception found that no more specific semantic annotation describes.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Produce`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1293-L1299`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1293-L1299) | **Bases:** `Food` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

In American English, produce generally refers to fresh fruits and vegetables
intended to be eaten by humans.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Fruit`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1303-L1306`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1303-L1306) | **Bases:** `Produce`, `HasRipeness` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 9 prod, 5 test

Fruit.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FruitPart`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1310-L1313`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1310-L1313) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 8 prod, 5 test

An anatomical part of a fruit, such as its peel or a seed.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Peel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1317-L1321`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1317-L1321) | **Bases:** `FruitPart`, `HasPhysicalThickness` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 9 prod, 22 test

The outer layer of a fruit, its skin or rind (botanically the exocarp, Plant
Ontology PO:0009085).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Flesh`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1325-L1329`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1325-L1329) | **Bases:** `FruitPart` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 10 prod, 15 test

The soft tissue between the peel and the inside of a fruit, which is usually eaten
(botanically mostly the mesocarp, Plant Ontology PO:0009087).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CitrusSegment`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1333-L1338`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1333-L1338) | **Bases:** `Flesh` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 1 prod, 5 test

One of the wedge-shaped portions the flesh of a citrus fruit divides into, each
filled with juice sacs inside a thin membrane (botanically a fruit locule, Plant
Ontology PO:0025270).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Core`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1342-L1346`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1342-L1346) | **Bases:** `FruitPart` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 5 test

The tough centre of a fruit such as an apple that holds its seeds (botanically the
endocarp, Plant Ontology PO:0009086).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Seed`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1350-L1354`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1350-L1354) | **Bases:** `FruitPart` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 10 test

A single seed that lies loose in a fruit's flesh or core (Plant Ontology
PO:0009010).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Stem`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1358-L1361`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1358-L1361) | **Bases:** `FruitPart` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 6 test

The stalk a fruit hung from on its plant.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Pit`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1365-L1369`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1365-L1369) | **Bases:** `FruitPart` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 7 test

The single large, hard seed or stone at the centre of a fruit such as an avocado or
a peach.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SeedChamber`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1373-L1377`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1373-L1377) | **Bases:** `FruitPart` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 4 test

The soft central tissue of a fruit such as a cucumber in which its small seeds are
embedded.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Pith`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1381-L1384`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1381-L1384) | **Bases:** `FruitPart` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 4 test

The pale, firmer centre of a fruit such as a strawberry.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Vegetable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1388-L1391`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1388-L1391) | **Bases:** `Produce` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 0 test

Vegetable.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TomatoPeel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1395-L1411`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1395-L1411) | **Bases:** `Peel` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The peel of a tomato, its exocarp.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=2297000.0, upper=9590000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Tensile strips of tomato skin :cite:`li2012tomato,kunabroniowska2011tomato`; its measured Poisson's ratio of 0.38 to 0.73 lies beyond the scale and is left out. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TomatoFlesh`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1415-L1430`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1415-L1430) | **Bases:** `Flesh` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The flesh of a tomato, its mesocarp.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=726000.0, upper=846000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Tomato mesocarp in compression :cite:`li2012tomato`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TomatoSeedChamber`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1434-L1449`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1434-L1449) | **Bases:** `SeedChamber` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The seed chamber of a tomato, its locular gel.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=48000.0, upper=124000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The locular gel around tomato seeds in compression :cite:`li2012tomato`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Tomato`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1453-L1456`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1453-L1456) | **Bases:** `Fruit`, `HasPeel`, `HasFlesh`, `HasSeedChamber` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A tomato, whose seeds sit in a locular gel, its seed chamber.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Lettuce`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1460-L1475`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1460-L1475) | **Bases:** `Vegetable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 2 test

Lettuce.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=2230000.0, upper=5080000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Tensile strips of leaves of var. Crispa lettuce :cite:`xavier2022lettuce`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Carrot`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1479-L1497`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1479-L1497) | **Bases:** `Vegetable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 2 test

A carrot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=3000000.0, upper=8310000.0), poissons_ratio=Quality.closed_range(lower=0.35, upper=0.4)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Raw carrot root in compression: a Japanese carrot before boiling :cite:`ogawa2015carrot`, and Chantenay and Nairobi along the root :cite:`morrell2019carrot`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ApplePeel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1501-L1530`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1501-L1530) | **Bases:** `Peel` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 3 test

The peel of an apple.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=17790000.0, upper=24000000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Tensile strips of Fuji and Starkrimson apple peel in both directions :cite:`wang2015apple`. |
| `physical_thickness` | `PhysicalThickness \| None` | `field(default_factory=lambda: PhysicalThickness(value=Quality.closed_range(lower=3.33e-05, upper=7.31e-05)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The histological skin thickness of apples across cultivars :cite:`homutova2006apple`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AppleFlesh`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1534-L1550`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1534-L1550) | **Bases:** `Flesh` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 3 test

The flesh of an apple.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=2700000.0, upper=4600000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Apple flesh in quasi-static compression; under impact it measures about 9 MPa :cite:`stropek2022apple`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Apple`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1554-L1584`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1554-L1584) | **Bases:** `Fruit`, `HasPeel`, `HasFlesh`, `HasCore`, `HasSeeds`, `HasStem` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 5 prod, 27 test

An apple.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity(value=Quality.closed_range(lower=929.0, upper=946.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The density of whole fruits of three early apple cultivars :cite:`ozturk2011apple`. |
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=1630000.0, upper=3940000.0), poissons_ratio=Quality.closed_range(lower=0.173, upper=0.221)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The elastic constants of whole Golden Delicious apples from acoustic and puncture tests :cite:`grotte2002golden`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AvocadoPeel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1588-L1604`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1588-L1604) | **Bases:** `Peel` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The peel of an avocado.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `physical_thickness` | `PhysicalThickness \| None` | `field(default_factory=lambda: PhysicalThickness(value=Quality.closed_range(lower=0.0016, upper=0.0016)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The skin of Hass avocados, from a plant-patent comparison of cultivars :cite:`uspp14239avocado`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AvocadoFlesh`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1608-L1624`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1608-L1624) | **Bases:** `Flesh` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The flesh of an avocado.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=160000.0, upper=2290000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Slices of Hass avocado flesh, from 2.29 MPa unripe down to 0.16 MPa after five days of ripening :cite:`farinas2021avocado`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Avocado`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1628-L1631`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1628-L1631) | **Bases:** `Fruit`, `HasPeel`, `HasFlesh`, `HasPit` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 4 test

An avocado.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BananaPeel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1635-L1651`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1635-L1651) | **Bases:** `Peel` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The peel of a banana.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `physical_thickness` | `PhysicalThickness \| None` | `field(default_factory=lambda: PhysicalThickness(value=Quality.closed_range(lower=0.00295, upper=0.00365)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The peel of green Nendran and Dwarf Cavendish bananas, measured with calipers :cite:`kachru1995banana`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BananaFlesh`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1655-L1671`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1655-L1671) | **Bases:** `Flesh` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The flesh of a banana.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=1090000.0, upper=1750000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Cylinders of banana pulp in compression, from day 1 to day 12 after harvest :cite:`ciro2005banana`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Banana`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1675-L1678`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1675-L1678) | **Bases:** `Fruit`, `HasPeel`, `HasFlesh` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 8 test

A banana.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CucumberFlesh`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1682-L1698`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1682-L1698) | **Bases:** `Flesh` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The flesh of a cucumber.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=2844000.0, upper=2844000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Cucumber flesh in compression with skin and seeds removed, 29 kgf/cm² :cite:`kojima1975cucumber`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cucumber`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1702-L1717`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1702-L1717) | **Bases:** `Fruit`, `HasPeel`, `HasFlesh`, `HasSeedChamber` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 4 test

A cucumber, a fruit in the botanical sense.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity(value=Quality.closed_range(lower=980.0, upper=980.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The specific gravity of whole Kurume-H cucumbers :cite:`kojima1975cucumber`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CitrusFruit`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1721-L1734`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1721-L1734) | **Bases:** `Fruit`, `HasPeel` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 1 prod, 0 test

A citrus fruit, such as an orange or a lemon, whose flesh is divided into segments
(botanically a hesperidium, Plant Ontology PO:0030109).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `citrus_segments` | `list[CitrusSegment]` | `field(default_factory=list, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The segments the flesh of the citrus fruit is divided into. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OrangePeel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1738-L1781`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1738-L1781) | **Bases:** `Peel` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The peel of an orange.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity(value=Quality.closed_range(lower=746.0, upper=746.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Orange peel, from its quasi-static compression study :cite:`jentzsch2022citrus`. |
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=19850.0, upper=19850.0), poissons_ratio=Quality.closed_range(lower=-0.09, upper=-0.03)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Orange peel in quasi-static compression with digital image correlation; the Poisson's ratio is the median from 10 to 50 % axial strain :cite:`jentzsch2022citrus`. |
| `physical_thickness` | `PhysicalThickness \| None` | `field(default_factory=lambda: PhysicalThickness(value=Quality.closed_range(lower=0.0054, upper=0.007)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The mean thickness of orange peel, 6.2 mm, within one standard deviation :cite:`jentzsch2022citrus`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Orange`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1785-L1815`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1785-L1815) | **Bases:** `CitrusFruit` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 8 test

An orange.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity(value=Quality.closed_range(lower=999.0, upper=1046.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The density of whole oranges, from large to small grades :cite:`sharifi2007orange`. |
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=584000.0, upper=584000.0), poissons_ratio=Quality.closed_range(lower=0.24, upper=0.24)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The elastic constants of whole oranges in compression, for a drop simulation :cite:`namdari2018orange`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PeachPeel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1819-L1835`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1819-L1835) | **Bases:** `Peel` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The peel of a peach.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=1080000.0, upper=1080000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Tensile strips of Red Haven peach skin; the strips include flesh, so their thickness is no peel thickness :cite:`cermak2011peach`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Peach`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1839-L1856`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1839-L1856) | **Bases:** `Fruit`, `HasPeel`, `HasFlesh`, `HasPit`, `HasStem` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 5 test

A peach.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=890000.0, upper=890000.0), poissons_ratio=Quality.closed_range(lower=0.29, upper=0.29)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The elastic constants of halved peaches in compression, for a drop simulation :cite:`kabas2015peach`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StrawberryFlesh`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1860-L1876`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1860-L1876) | **Bases:** `Flesh` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The flesh of a strawberry, its cortex.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=274000.0, upper=614000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The cortex of strawberries in uniaxial compression from 35 °C down to 1 °C :cite:`an2022strawberry`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StrawberryPith`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1880-L1896`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1880-L1896) | **Bases:** `Pith` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The pith of a strawberry.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=333000.0, upper=695000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The pith of strawberries in uniaxial compression from 35 °C down to 1 °C :cite:`an2022strawberry`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Strawberry`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1900-L1903`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1900-L1903) | **Bases:** `Fruit`, `HasPeel`, `HasFlesh`, `HasPith` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 4 test

A strawberry.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WatermelonPeel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1907-L1935`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1907-L1935) | **Bases:** `Peel` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The rind of a watermelon.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=4937000.0, upper=5357000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The green outer rind of Crimson Sweet and Charleston Gray watermelons :cite:`sadrnia2008watermelon`. |
| `physical_thickness` | `PhysicalThickness \| None` | `field(default_factory=lambda: PhysicalThickness(value=Quality.closed_range(lower=0.01211, upper=0.02028)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The thickness of the whole watermelon rind :cite:`khater2016watermelon`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WatermelonFlesh`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1939-L1954`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1939-L1954) | **Bases:** `Flesh` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 0 test

The flesh of a watermelon.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=396000.0, upper=536000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Red watermelon flesh in compression :cite:`sadrnia2008watermelon`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Watermelon`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1958-L1974`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1958-L1974) | **Bases:** `Fruit`, `HasPeel`, `HasFlesh`, `HasSeeds` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 4 test

A watermelon.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity(value=Quality.closed_range(lower=927.84, upper=973.57)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The density of whole watermelons across storage conditions :cite:`khater2016watermelon`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EggPart`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1978-L1981`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1978-L1981) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A part of an egg, such as its shell or its yolk.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Shell`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1985-L1988`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1985-L1988) | **Bases:** `HasRootBody`, `HasPhysicalThickness` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 3 test

The hard outer covering of an object such as an egg or a nut.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Albumen`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1992-L1995`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1992-L1995) | **Bases:** `EggPart` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 2 test

The white of an egg, the liquid around its yolk.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Yolk`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L1999-L2002`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L1999-L2002) | **Bases:** `EggPart` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 4 test

The yellow centre of an egg.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EggShell`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2006-L2033`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2006-L2033) | **Bases:** `Shell` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

The shell of a hen's egg.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=19000000000.0, upper=19000000000.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Full rings of eggshell in compression, around the egg :cite:`lin1995eggshell`. |
| `physical_thickness` | `PhysicalThickness \| None` | `field(default_factory=lambda: PhysicalThickness(value=Quality.closed_range(lower=0.000403, upper=0.000444)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The shell thickness of eggs of four hen genotypes :cite:`hammershoj2021egg`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Egg`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2037-L2053`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2037-L2053) | **Bases:** `Food`, `HasShell`, `HasAlbumen`, `HasYolk` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

A hen's egg.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity(value=Quality.closed_range(lower=1085.0, upper=1085.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Whole fresh hen's eggs, weighed in air and in water; the density falls as an egg ages and loses mass :cite:`tsarenko2017egg`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Salt`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2057-L2060`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2057-L2060) | **Bases:** `Food` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A pack or container of salt (e.g., salt shaker or salt can).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CoffeeTable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2064-L2067`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2064-L2067) | **Bases:** `Table` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 2 test

A coffee table.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DiningTable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2071-L2074`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2071-L2074) | **Bases:** `Table`, `HasLegs` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 4 test

A dining table.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SideTable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2078-L2083`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2078-L2083) | **Bases:** `Table` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 8 prod, 4 test

A side table.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Desk`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2087-L2090`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2087-L2090) | **Bases:** `Table`, `HasLegs` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

A desk.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Chair`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2094-L2097`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2094-L2097) | **Bases:** `Furniture`, `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

Abstract class for chairs.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OfficeChair`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2101-L2104`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2101-L2104) | **Bases:** `Chair` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

An office chair.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Armchair`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2108-L2111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2108-L2111) | **Bases:** `Chair` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

An armchair.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TrashCan`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2115-L2122`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2115-L2122) | **Bases:** `HasCaseAsRootBody`, `Furniture` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 0 test

Abstract class for Trash Can.

#### `TrashCan._hole_direction_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2121-L2122`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2121-L2122) (2 LOC)

```python
@classproperty
def _hole_direction_axis(cls) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`):** The unit vector along the direction of the physical hole of the geometry, without
a reference frame.

Used to build this type's default geometry before any instance/root body exists to
serve as a reference frame. Use `hole_direction` instead once an instance
exists.

Class-level property returning `Vector3.Z()`.

**Returns:** `Vector3` — Returns `Vector3.Z()`.

**Implementation Details:**
- Key calls: `Vector3.Z`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody._hole_direction_axis`

### Class `Shelf`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2126-L2132`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2126-L2132) | **Bases:** `Cabinet`, `HasShelfLayers` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 3 test

A shelving unit whose storage surfaces are modelled as explicit shelf layers.

Each layer is a separate `ShelfLayer` annotation, so objects can be placed on
and reasoned about per layer.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Bed`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2136-L2139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2136-L2139) | **Bases:** `Furniture` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A bed.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Sofa`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2143-L2146`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2143-L2146) | **Bases:** `Furniture`, `HasSupportingSurface` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 11 prod, 2 test

A sofa.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Sink`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2150-L2153`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2150-L2153) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 12 prod, 2 test

A sink.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Kettle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2157-L2157`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2157-L2157) | **Bases:** `CookingContainer` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Decor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2161-L2161`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2161-L2161) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WallDecor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2165-L2168`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2165-L2168) | **Bases:** `Decor` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Wall decorations.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cloth`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2172-L2175`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2172-L2175) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A piece of fabric, such as a towel or a rag.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Poster`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2179-L2182`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2179-L2182) | **Bases:** `WallDecor` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A poster.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WallPanel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2186-L2189`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2186-L2189) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 15 prod, 0 test

A wall panel.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Potato`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2193-L2224`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2193-L2224) | **Bases:** `Vegetable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

A potato.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity(value=Quality.closed_range(lower=1080.0, upper=1095.0)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The specific gravity targeted for processing potato cultivars, so table potatoes can be lighter :cite:`wang2017potato`. |
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity(youngs_modulus=Quality.closed_range(lower=2170000.0, upper=5180000.0), poissons_ratio=Quality.closed_range(lower=0.406, upper=0.441)), kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | Cylinders of potato flesh in axial compression :cite:`solomon2006potato`, and a Poisson's ratio back-calculated with a finite element model :cite:`celik2026potato`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GarbageBin`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2228-L2231`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2228-L2231) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A garbage bin.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Drone`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2235-L2235`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2235-L2235) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ProcthorBox`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2239-L2239`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2239-L2239) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Houseplant`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2243-L2246`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2243-L2246) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A houseplant.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SprayBottle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2250-L2253`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2250-L2253) | **Bases:** `Bottle` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A spray bottle.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Vase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2257-L2260`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2257-L2260) | **Bases:** `Container` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A vase.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Book`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2264-L2282`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2264-L2282) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A book.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity.paper, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The mass density of the paper the book is made of. |
| `book_front` | `BookFront \| None` | `None` | The front cover of the book. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BookFront`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2286-L2286`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2286-L2286) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SaltPepperShaker`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2290-L2293`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2290-L2293) | **Bases:** `SaltContainer` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A salt and pepper shaker.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cutlery`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2297-L2350`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2297-L2350) | **Bases:** `HasHandle`, `Tableware` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 0 test

A piece of cutlery, lying flat, grasped from above and across its length.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity.steel, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The mass density of the steel the cutlery is made of. |
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity.steel, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The elasticity of the steel the cutlery is made of. |

#### `Cutlery.default_grasp_candidates`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2322-L2346`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2322-L2346) (25 LOC)

```python
def default_grasp_candidates(self) -> list[GraspCandidate]
```

**Explanation:** Generates a single top-down `GraspCandidate` (`x=Vector3.NEGATIVE_Z()`) oriented to close the gripper fingers across the shorter horizontal axis of a flat-lying cutlery item. Raises `NoGraspGeometry` if `self.root` lacks collision geometry, then compares X and Y intervals of the root's bounding box to choose `Vector3.NEGATIVE_Y()` or `Vector3.X()` as the finger axis.

**Returns:** `list[GraspCandidate]` — The grasp from above that closes across the piece, which lies flat.

**Implementation Details:**
- Key calls: `GraspCandidate`, `Pose`, `RotationMatrix.from_vectors`, `Vector3.NEGATIVE_Z`, `Vector3.NEGATIVE_Y`, `Vector3.X`, `self.root.collision.as_bounding_box_collection_in_frame(self.root).bounding_box`, `self.root.collision.as_bounding_box_collection_in_frame`, `self.root.has_collision`, `NoGraspGeometry`
- Raises: `NoGraspGeometry` (If the root body has no collision geometry to tell which way the piece lies.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates`

#### `Cutlery.grasp_strategy`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2349-L2350`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2349-L2350) (2 LOC)

```python
@classproperty
def grasp_strategy(cls) -> GraspStrategy
```

**Explanation:** Class-level property returning `GraspAcrossTheLength()`.

**Returns:** `GraspStrategy` — Where the annotation may be grasped.

**Implementation Details:**
- Key calls: `GraspAcrossTheLength`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_strategy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_strategy`

### Class `Fork`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2354-L2357`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2354-L2357) | **Bases:** `Cutlery` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A fork.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Knife`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2361-L2364`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2361-L2364) | **Bases:** `Cutlery` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A butter knife.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Spoon`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2368-L2371`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2368-L2371) | **Bases:** `Cutlery`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 26 test

A spoon.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Pencil`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2375-L2378`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2375-L2378) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A pencil.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Pen`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2382-L2385`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2382-L2385) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A pen.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ShapeSortingPiece`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2389-L2434`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2389-L2434) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 8 test

A loose piece of a shape-sorting toy, which drops through the hole of its
own outline.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grasp_height` | `float` | `field(kw_only=True)` | How far above its bottom face the piece is gripped.  Gripped low, the piece hangs as little as possible below the fingers when it is let go of over its hole; how low depends on how far the closing fingers reach past the point they are brought to. |

#### `ShapeSortingPiece.default_grasp_candidates`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2404-L2434`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2404-L2434) (31 LOC)

```python
def default_grasp_candidates(self) -> list[GraspCandidate]
```

**Explanation:** Generates a single top-down `GraspCandidate` (`x=Vector3.NEGATIVE_Z()`, `y=Vector3.X()`) along the piece's vertical axis at height `bottom_face + self.grasp_height` above the collision bounding box's `min_z`. Raises `NoGraspGeometry` if `self.root` has no collision geometry.

**Returns:** `list[GraspCandidate]` — The grasp from above, on the piece's vertical axis at `grasp_height`, closing along the piece's own x.

**Implementation Details:**
- Key calls: `GraspCandidate`, `Pose`, `Point3`, `RotationMatrix.from_vectors`, `Vector3.NEGATIVE_Z`, `Vector3.X`, `self.root.collision.as_bounding_box_collection_in_frame(self.root).bounding_box`, `self.root.collision.as_bounding_box_collection_in_frame`, `self.root.has_collision`, `NoGraspGeometry`
- Raises: `NoGraspGeometry` (If the root body has no collision geometry to find the bottom face in.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates`

### Class `Baseball`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2438-L2441`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2438-L2441) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

A baseball.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BottleCap`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2445-L2459`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2445-L2459) | **Bases:** `HasMovableJoint` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 6 test

A cap that closes a bottle, typically mounted on a screw joint.

#### `BottleCap.calculate_self_T_movable_joint`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2450-L2459`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2450-L2459) (10 LOC)

```python
def calculate_self_T_movable_joint(self, axis: Vector3) -> HomogeneousTransformationMatrix
```

**Explanation:** A cap screws about its own centre line, so its thread sits at its origin.

**Parameters:**
- `axis`: `Vector3` — The thread axis, in the cap frame.

**Returns:** `HomogeneousTransformationMatrix` — The identity: the thread's frame is the cap's frame.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasMovableJoint.calculate_self_T_movable_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasMovableJoint.calculate_self_T_movable_joint`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:441 (TestFactories.test_door_movable_joint_needs_a_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:456 (TestFactories.test_door_movable_joint_is_on_the_vertical_edge_opposite_the_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:472 (TestFactories.test_door_movable_joint_is_on_the_vertical_edge_opposite_the_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:490 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:489 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)` (+6 more)

### Class `BoltHead`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2491-L2503`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2491-L2503) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 1 prod, 6 test

The head of a threaded bolt, offering top-down grasps along its axis.

#### `BoltHead.default_grasp_candidates`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2496-L2503`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2496-L2503) (8 LOC)

```python
def default_grasp_candidates(self) -> list[GraspCandidate]
```

**Explanation:** Differs from
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates`
by returning top-down grasps at the head's origin, evenly rotated about local
`+X`.

**Returns:** `list[GraspCandidate]` — The grasps offered while no model is given: the object at its own origin, approached from evenly spaced yaws about its z-axis, which needs no knowledge of its shape.

**Implementation Details:**
- Key calls: `_axial_top_down_grasp_candidates`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:175 (test_bolt_head_default_grasp_candidates_follow_grasp_candidate_count)`

### Class `BoltShaft`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2507-L2510`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2507-L2510) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 1 prod, 4 test

The threaded shaft of a bolt.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Bolt`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2514-L2554`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2514-L2554) | **Bases:** `IsGraspable`, `HasParts` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 8 test

A threaded bolt composed of a `BoltHead` and a `BoltShaft`, grasped at
its head when present.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `head` | `BoltHead \| None` | `field(default=None, kw_only=True, metadata=IsPartWholeRelationship().as_dict())` | The head of the bolt. |
| `shaft` | `BoltShaft \| None` | `field(default=None, kw_only=True, metadata=IsPartWholeRelationship().as_dict())` | The threaded shaft of the bolt. |

#### `Bolt.grasped_part`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2538-L2545`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2538-L2545) (8 LOC)

```python
def grasped_part(self) -> IsGraspable
```

**Explanation:** Implementation defined in source.

**Returns:** `IsGraspable` — The bolt head; without a head, the part the bolt is grasped at otherwise.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().grasped_part`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasped_part) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasped_part`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:562 (test_the_grasped_part_of_an_object_with_a_handle_is_its_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:573 (test_an_object_without_its_handle_is_grasped_as_it_offers_otherwise)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1038 (test_a_bowl_is_grasped_at_its_rim)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1045 (test_a_bowl_without_a_rim_is_grasped_as_a_whole)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:155 (test_bolt_grasp_candidates_delegate_to_bolt_head)` (+1 more)

#### `Bolt.default_grasp_candidates`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2547-L2554`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2547-L2554) (8 LOC)

```python
def default_grasp_candidates(self) -> list[GraspCandidate]
```

**Explanation:** Differs from
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates`
by returning top-down grasps at the bolt's origin when no `head` is set,
evenly rotated about local `+X`.

**Returns:** `list[GraspCandidate]` — The grasps offered while no model is given: the object at its own origin, approached from evenly spaced yaws about its z-axis, which needs no knowledge of its shape.

**Implementation Details:**
- Key calls: `_axial_top_down_grasp_candidates`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates`

### Class `Agent`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2558-L2565`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2558-L2565) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 0 test

Represents an entity in the world that can act, move, or be controlled.

Agents are dynamic bodies with semantic meaning — they may have intent, behavior, or
be controlled by external or internal logic. Examples include robots, humans, or
other autonomous actors.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Human`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2569-L2578`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2569-L2578) | **Bases:** `Agent`, `IsPerceivable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 6 test

Represents a human agent in the environment.

A Person is an Agent that is not robotically actuated and does not provide kinematic
chains, end_effectors, or robot-specific components.

This class exists primarily for semantic distinction, so that algorithms can treat
human agents differently from robots if needed.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Parcel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2582-L2595`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2582-L2595) | **Bases:** `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 0 test

A parcel, as handled in a warehouse.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity.cardboard, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The mass density of the cardboard the parcel is made of. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SemanticEnvironmentAnnotation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2599-L2687`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2599-L2687) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 14 prod, 6 test

Represents a semantic annotation of the environment.

#### `SemanticEnvironmentAnnotation.obstacle_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2604-L2624`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2604-L2624) (21 LOC)

```python
def obstacle_entities(self, *, search_space: BoundingBoxCollection[VolumetricBoundingBox, Point3], excluded_bodies: Iterable[Body]=()) -> list[Body]
```

**Explanation:** Collect the obstacle bodies to consider within `search_space`.

Filters out robot bodies so a robot does not treat itself as an obstacle, and
bodies without meaningful collision geometry.

**Parameters:**
- `search_space`: `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The search space; its reference frame is used to look up the owning world.
- `excluded_bodies`: `Iterable[Body]` = `()` — Bodies that are no obstacles either, such as an object to be reached into.

**Returns:** `list[Body]` — The obstacle bodies to consider.

**Implementation Details:**
- Key calls: `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2658 (SemanticEnvironmentAnnotation.build_bloated_obstacle_collection)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:380 (GraphOfConvexPolygons.from_world)`

#### `SemanticEnvironmentAnnotation.build_bloated_obstacle_collection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2626-L2687`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2626-L2687) (62 LOC)

```python
def build_bloated_obstacle_collection(self, *, search_space: BoundingBoxCollection[VolumetricBoundingBox, Point3], semantic_wall_annotation: Wall | None=None, bloat_obstacles: float=0.0, bloat_walls: float=0.0, obstacle_height_clearance: float=0.01, excluded_bodies: Iterable[Body]=()) -> BoundingBoxCollection[VolumetricBoundingBox, Point3]
```

**Explanation:** Aggregates all obstacle bodies within `search_space` (via `self.obstacle_entities`) into a `BoundingBoxCollection` in `search_space.reference_frame`, expanding each box by `(bloat_obstacles, bloat_obstacles, obstacle_height_clearance)`. When `semantic_wall_annotation` is provided, it merges the wall's directionally bloated boxes from `semantic_wall_annotation.bloated_bounding_box_collection(origin, bloat_walls, obstacle_height_clearance)`.

**Contract (Docstring):** Collect and bloat this annotation's obstacle bounding boxes.

Applies independent bloat amounts to obstacles and walls.

**Parameters:**
- `search_space`: `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The search space; its reference frame is used as the origin.
- `semantic_wall_annotation`: `Wall | None` = `None` — An optional wall annotation, bloated by its own rule (see `Wall.bloated_bounding_box_collection`).
- `bloat_obstacles`: `float` = `0.0` — Amount to expand each obstacle bounding box symmetrically in x and y.
- `bloat_walls`: `float` = `0.0` — Amount to expand wall bounding boxes in their thinner dimension.
- `obstacle_height_clearance`: `float` = `0.01` — Amount to expand every obstacle bounding box in z, regardless of `bloat_obstacles`/`bloat_walls`.
- `excluded_bodies`: `Iterable[Body]` = `()` — Bodies that are no obstacles, see `obstacle_entities`.

**Returns:** `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — A collection of the bloated obstacle and wall bounding boxes.

**Implementation Details:**
- Key calls: `bloated_obstacles.merge`, `semantic_wall_annotation.bloated_bounding_box_collection`, `BoundingBoxCollection`, `bounding_box.bloat`, `BoundingBoxCollection.merge_all`, `entity.collision.as_bounding_box_collection_at_origin`, `self.obstacle_entities`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:647 (VolumetricGraphOfBoundingBoxes.free_space_from_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:848 (PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:196 (test_build_bloated_obstacle_collection_includes_bloated_walls)`

### Class `RoomWithWallsAndDoors`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2691-L2709`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2691-L2709) | **Bases:** `Room` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 7 prod, 0 test

A room with a type description (e.g., Ktichen) and walls and doors.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `room_type` | `str \| None` | `field(kw_only=True, default=None)` | Description of the type of the room in natural language. |
| `walls` | `list[Wall]` | `field(kw_only=True, default_factory=list)` | The walls enclosing this room. |
| `doors` | `list[Door]` | `field(kw_only=True, default_factory=list)` | The doors of the room. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DoorWithType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2713-L2718`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2713-L2718) | **Bases:** `Door` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 10 prod, 8 test

A Door that has a type description, e.g. "main entrance".

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type_description` | `str \| None` | `field(kw_only=True, default=None)` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Leg`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2722-L2725`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2722-L2725) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 2 test

A leg that supports a piece of furniture.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cooktop`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2729-L2732`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2729-L2732) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 11 prod, 4 test

A cooktop surface for cooking.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Tool`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2736-L2778`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2736-L2778) | **Bases:** `IsGraspable`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 8 prod, 2 test

A tool that is held by a robot's end effector to act on other bodies.

#### `Tool._end_effector_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2741-L2747`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2741-L2747) (7 LOC)

```python
def _end_effector_name(self) -> PrefixedName
```

**Explanation:** Implementation defined in source.

**Returns:** `PrefixedName` — The name of the body that acts as the tool's tip, derived from the tool's root name.

**Implementation Details:**
- Key calls: `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2753 (Tool._find_end_effector_body)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2800 (ToolWithHandle._create_end_effector_body)`

#### `Tool._find_end_effector_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2749-L2760`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2749-L2760) (12 LOC)

```python
def _find_end_effector_body(self) -> Body | None
```

**Explanation:** Searches `self.root._world.bodies` for a body matching `self._end_effector_name()` (by full `PrefixedName` or bare `.name`), returning `None` if the tool is detached from a world or no dedicated tip body exists.

**Returns:** `Body | None`

**Implementation Details:**
- Key calls: `self._end_effector_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2767 (Tool.get_tool_frame)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2794 (ToolWithHandle.__post_init__)`

#### `Tool.get_tool_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2762-L2770`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2762-L2770) (9 LOC)

```python
def get_tool_frame(self) -> Body
```

**Explanation:** Returns the `Body` acting as the tool's operational tip frame by looking up `_find_end_effector_body()`, falling back to `self.root` when no separate tip body is present. Used cross-package by `coraplex`'s `ToolMotionAction._tool_path_steps`.

**Returns:** `Body` — The body acting as the tool's tip, or the tool's root if no dedicated tip body exists.

**Implementation Details:**
- Key calls: `self._find_end_effector_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:185 (ToolMotionAction._tool_path_steps)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2948 (Screwdriver.tool_alignment)`
- Test references: `test/coraplex_test/test_tool_based_actions.py:147 (test_mixing_action_expands_to_aligned_motion)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:322 (test_screwdriver_tool_alignment_uses_tip_body_and_target_frame)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:350 (test_screwdriver_tool_alignment_falls_back_to_root_without_tip_body)`

#### `Tool.tool_alignment`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2773-L2778`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2773-L2778) (6 LOC)

```python
@abstractmethod
def tool_alignment(self, target: Body | Pose) -> list[AlignmentPair]
```

**Explanation:** Abstract method implemented by concrete `Tool` subclasses to return the list of `AlignmentPair` normal constraints that must remain aligned while the tool acts on `target` (`Body | Pose`). Invoked cross-package by `coraplex`'s `ToolMotionAction._alignment_pairs`.

**Parameters:**
- `target`: `Body | Pose` — The body or pose the tool acts on.

**Returns:** `list[AlignmentPair]` — The normal pairs that must stay aligned while the tool acts on the target.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Overridden by: `semantic_digital_twin.semantic_annotations.semantic_annotations.Whisk.tool_alignment`, `semantic_digital_twin.semantic_annotations.semantic_annotations.CuttingKnife.tool_alignment`, `semantic_digital_twin.semantic_annotations.semantic_annotations.PouringCup.tool_alignment`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Sponge.tool_alignment`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Screwdriver.tool_alignment`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:162 (ToolMotionAction._alignment_pairs)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:325 (test_screwdriver_tool_alignment_uses_tip_body_and_target_frame)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:351 (test_screwdriver_tool_alignment_falls_back_to_root_without_tip_body)`

### Class `ToolWithHandle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2782-L2814`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2782-L2814) | **Bases:** `Tool`, `HasHandle`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

A tool held by its handle, acting through a tip body located ahead of its root.

If the tip body does not exist yet, it is created and rigidly connected to the
tool's root.

#### `ToolWithHandle.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2790-L2796`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2790-L2796) (7 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-init hook that invokes `super().__post_init__()` and, when `self.root._world` is set and no end-effector body yet exists via `_find_end_effector_body()`, automatically creates and attaches one via `self._create_end_effector_body()`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._create_end_effector_body`, `self._find_end_effector_body`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.SemanticAnnotation.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.SemanticAnnotation.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `ToolWithHandle._create_end_effector_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2798-L2814`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2798-L2814) (17 LOC)

```python
def _create_end_effector_body(self)
```

**Explanation:** Creates a dedicated tip `Body` named `self._end_effector_name()` and attaches it `0.1` m along `+X` from `self.root` using a `FixedConnection` inside `world.modify_world()`.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_kinematic_structure_entity`, `world.add_connection`, `FixedConnection`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Body`, `self._end_effector_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2796 (ToolWithHandle.__post_init__)`

### Class `Whisk`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2818-L2829`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2818-L2829) | **Bases:** `ToolWithHandle` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 10 test

A whisk for mixing the contents of containers.

#### `Whisk.tool_alignment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2823-L2829`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2823-L2829) (7 LOC)

```python
def tool_alignment(self, target: Body | Pose) -> list[AlignmentPair]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `target`: `Body | Pose` — The body or pose the tool acts on.

**Returns:** `list[AlignmentPair]` — The normal pairs that must stay aligned while the tool acts on the target.

**Implementation Details:**
- Key calls: `AlignmentPair`, `Vector3`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.semantic_annotations.Tool.tool_alignment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.semantic_annotations.semantic_annotations.Tool.tool_alignment`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:325 (test_screwdriver_tool_alignment_uses_tip_body_and_target_frame)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:351 (test_screwdriver_tool_alignment_falls_back_to_root_without_tip_body)`

### Class `CuttingKnife`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2833-L2868`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2833-L2868) | **Bases:** `ToolWithHandle` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 4 test

A knife for cutting food objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity.steel, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The mass density of the steel the knife is made of. |
| `material_elasticity` | `MaterialElasticity \| None` | `field(default_factory=lambda: MaterialElasticity.steel, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The elasticity of the steel the knife is made of. |

#### `CuttingKnife.tool_alignment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2858-L2868`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2858-L2868) (11 LOC)

```python
def tool_alignment(self, target: Body | Pose) -> list[AlignmentPair]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `target`: `Body | Pose` — The body or pose the tool acts on.

**Returns:** `list[AlignmentPair]` — The normal pairs that must stay aligned while the tool acts on the target.

**Implementation Details:**
- Key calls: `AlignmentPair`, `Vector3`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.semantic_annotations.Tool.tool_alignment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.semantic_annotations.semantic_annotations.Tool.tool_alignment`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:325 (test_screwdriver_tool_alignment_uses_tip_body_and_target_frame)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:351 (test_screwdriver_tool_alignment_falls_back_to_root_without_tip_body)`

### Class `PouringCup`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2872-L2883`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2872-L2883) | **Bases:** `Tool`, `Container` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 6 test

A cup for pouring liquids into containers.

#### `PouringCup.tool_alignment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2877-L2883`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2877-L2883) (7 LOC)

```python
def tool_alignment(self, target: Body | Pose) -> list[AlignmentPair]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `target`: `Body | Pose` — The body or pose the tool acts on.

**Returns:** `list[AlignmentPair]` — The normal pairs that must stay aligned while the tool acts on the target.

**Implementation Details:**
- Key calls: `AlignmentPair`, `Vector3`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.semantic_annotations.Tool.tool_alignment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.semantic_annotations.semantic_annotations.Tool.tool_alignment`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:325 (test_screwdriver_tool_alignment_uses_tip_body_and_target_frame)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:351 (test_screwdriver_tool_alignment_falls_back_to_root_without_tip_body)`

### Class `Sponge`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2887-L2932`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2887-L2932) | **Bases:** `Tool` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 8 test

A sponge for wiping surfaces.

> **Note:** The sponge is grasped so its local Z axis points away from the gripper,
    which is why its alignments use negative Z normals unlike the other tools.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default_factory=lambda: MassDensity.polyurethane_foam, kw_only=True, hash=False, metadata=IsQualityRelationship().as_dict())` | The mass density of the polyurethane foam the sponge is made of. |

#### `Sponge.tool_alignment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2905-L2918`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2905-L2918) (14 LOC)

```python
def tool_alignment(self, target: Body | Pose) -> list[AlignmentPair]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `target`: `Body | Pose` — The body or pose the tool acts on.

**Returns:** `list[AlignmentPair]` — The normal pairs that must stay aligned while the tool acts on the target.

**Implementation Details:**
- Key calls: `AlignmentPair`, `Vector3`, `self._pose_surface_normal`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.semantic_annotations.Tool.tool_alignment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.semantic_annotations.semantic_annotations.Tool.tool_alignment`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:325 (test_screwdriver_tool_alignment_uses_tip_body_and_target_frame)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:351 (test_screwdriver_tool_alignment_falls_back_to_root_without_tip_body)`

#### `Sponge._pose_surface_normal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2920-L2932`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2920-L2932) (13 LOC)

```python
def _pose_surface_normal(self, pose: Pose) -> Vector3
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `pose`: `Pose` — The pose whose surface normal is computed.

**Returns:** `Vector3` — The pose's local Z axis expressed in the pose's reference frame.

**Implementation Details:**
- Key calls: `Vector3.from_iterable`, `np.array`, `pose.rotation_matrix.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2916 (Sponge.tool_alignment)`

### Class `Screwdriver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2936-L2980`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2936-L2980) | **Bases:** `Tool` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 6 test

A handheld screwdriver tool for driving threaded fasteners.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grasp_height` | `float` | `0.025` | Height in metres along local +Z where a gripper grasps the handle. |

#### `Screwdriver.tool_alignment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2947-L2955`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2947-L2955) (9 LOC)

```python
@called_positionally
def tool_alignment(self, target: Body | Pose) -> list[AlignmentPair]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `target`: `Body | Pose` — The body or pose the tool acts on.

**Returns:** `list[AlignmentPair]` — The normal pairs that must stay aligned while the tool acts on the target.

**Implementation Details:**
- Key calls: `AlignmentPair`, `Vector3`, `isinstance`, `self.get_tool_frame`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.semantic_annotations.Tool.tool_alignment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.semantic_annotations.semantic_annotations.Tool.tool_alignment`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:325 (test_screwdriver_tool_alignment_uses_tip_body_and_target_frame)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:351 (test_screwdriver_tool_alignment_falls_back_to_root_without_tip_body)`

#### `Screwdriver.default_grasp_candidates`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2957-L2980`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2957-L2980) (24 LOC)

```python
def default_grasp_candidates(self) -> list[GraspCandidate]
```

**Explanation:** Differs from
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates`
by returning top-down handle grasps at `grasp_height` along local +Z,
evenly rotated about the handle axis.

**Returns:** `list[GraspCandidate]` — The grasps offered while no model is given: the object at its own origin, approached from evenly spaced yaws about its z-axis, which needs no knowledge of its shape.

**Implementation Details:**
- Key calls: `GraspCandidate`, `Pose`, `Point3`, `RotationMatrix.from_rpy`, `float`, `np.linspace`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:252 (test_screwdriver_default_grasp_candidates_rotate_about_axis_at_grasp_height)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:286 (test_screwdriver_default_grasp_candidates_follow_grasp_candidate_count)`

### Class `Microwave`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2984-L2988`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2984-L2988) | **Bases:** `IsStorageSpace`, `HasDoors` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 5 test

A microwave oven, a kitchen appliance with a door that heats food placed inside it
using microwave radiation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Hood`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2992-L2995`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2992-L2995) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 3 test

A range hood mounted above a cooktop that vents cooking fumes.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Toaster`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L2999-L3002`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L2999-L3002) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 3 test

A countertop appliance for toasting slices of bread.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CoffeeMachine`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L3006-L3011`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py#L3006-L3011) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 8 prod, 5 test

A countertop appliance that brews coffee.

*No methods defined directly on this class (pure data/enum/marker class).*
