[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.perception_beliefs`

- **Source:** [`robokudo/src/robokudo/perception_beliefs.py`](../../../../../robokudo/src/robokudo/perception_beliefs.py) (453 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Implements the bridge between RoboKudo detections and `semantic_digital_twin` world entities: `PerceptionBelief` converts camera-frame `ObjectHypothesis` detections into world-frame semantic bodies (preferring fitted `Shape` geometry over 3D bounding boxes) and applies `add_to_world`/`update_object_in_world`, while `ObjectMatcher` solves one-to-one belief-to-world association via SciPy's `linear_sum_assignment`.

> **Module docstring:** What perception believes about the objects a pipeline pass found, and which perceivable
objects of the semantic digital twin those beliefs are about.

A belief matched to an object of the world moves it; any other belief becomes a new body
with the most specific semantic annotation its classification names.

## Contents

- **Classes:** [`PerceptionBelief`](#class-perceptionbelief) (9 methods), [`ObjectMatcher`](#class-objectmatcher) (5 methods)

## Classes

### Class `PerceptionBelief`

**Source:** [`robokudo/src/robokudo/perception_beliefs.py:L45-L288`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L45-L288) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 6 prod, 8 test

An object a finished pipeline pass found, as the semantic annotation perception
believes it is, located in the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `hypothesis` | `ObjectHypothesis` | *(required)* | The hypothesis the object was found as. |
| `annotation` | `IsPerceivable` | *(required)* | The semantic annotation the object is believed to be, an `UnknownObject` if its classification is not confident enough, rooted at a body of no world yet that shows and collides with the shape the object was seen with. |
| `pose` | `HomogeneousTransformationMatrix` | *(required)* | The pose of the geometry the object was seen with, relative to the world frame of the pass; the pose the body of `annotation` is placed at. |
| `scale` | `geometry.Scale` | *(required)* | The lengths of the geometry the object was seen with along the axes of its pose. |

#### `PerceptionBelief.minimum_box_point_count`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L75-L79`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L75-L79) (5 LOC)

```python
@classproperty
def minimum_box_point_count(cls) -> int
```

**Explanation:** The fewest points a box in three dimensions can be fitted to.

**Returns:** `int` — Returns `4`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:161 (PerceptionBelief._compute_belief_bounding_box)`
- Test references: `test/robokudo_test/test_perception_beliefs.py:565 (TestObjectsWithoutABoundingBox.test_object_with_too_few_points_for_a_box_gets_no_body_and_a_warning)`

#### `PerceptionBelief.from_hypothesis`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L82-L132`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L82-L132) (51 LOC)

```python
@classmethod
def from_hypothesis(cls, *, hypothesis: ObjectHypothesis, world_T_camera: HomogeneousTransformationMatrix, minimum_class_confidence: float) -> PerceptionBelief | None
```

**Explanation:** Constructs a world-frame `PerceptionBelief` from a camera-frame `ObjectHypothesis` for synchronization into `semantic_digital_twin`. Selects the latest fitted `Shape` annotation geometry or falls back to `_compute_belief_bounding_box` (returning `None` with a warning if neither exists), resets the shape's local origin to identity, applies the dominant semantic color (`_compute_dominant_belief_color`) if available, wraps visual/collision `ShapeCollection` in a `Body`, instantiates the resolved `semantic_class` above `minimum_class_confidence`, and computes the world pose as `world_T_camera @ seen_geometry.origin`.

**Parameters:**
- `hypothesis`: `ObjectHypothesis` — The hypothesis a finished pass found.
- `world_T_camera`: `HomogeneousTransformationMatrix` — The pose of the camera of that pass in the world.
- `minimum_class_confidence`: `float` — How confident a classification has to be for the object to be believed of the class it names.

**Returns:** `PerceptionBelief | None` — The belief about `hypothesis`, seen with the latest shape fitted to it or else the box `_compute_belief_bounding_box` computes; None, with a warning logged, if it has neither.

**Implementation Details:**
- Key calls: `cls`, `semantic_class`, `Body`, `visual.copy_without_reference_frame`, `hypothesis.determine_semantic_class`, `ShapeCollection`, `cls._compute_dominant_belief_color`, `replace`, `HomogeneousTransformationMatrix`, `logging.getLogger(PACKAGE_NAME).warning` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/world_updating.py:75 (WorldUpdatingAnnotator.update)`

#### `PerceptionBelief._compute_belief_bounding_box`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L135-L174`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L135-L174) (40 LOC)

```python
@classmethod
def _compute_belief_bounding_box(cls, *, hypothesis: ObjectHypothesis) -> geometry.Box | None
```

**Explanation:** Computes a camera-frame `geometry.Box` fallback for an `ObjectHypothesis` that lacks a fitted geometric `Shape` annotation. Prefers the latest `BoundingBox3DAnnotation` (converting its translation, quaternion, and `(x, y, z)` lengths directly into a `geometry.Box`); if absent, verifies `hypothesis.points` has at least `minimum_box_point_count` points and computes a robust Open3D oriented bounding box (`get_oriented_bounding_box(robust=True)`), returning `None` if neither source is available.

**Parameters:**
- `hypothesis`: `ObjectHypothesis` — The hypothesis.

**Returns:** `geometry.Box | None` — The box `hypothesis` was seen in, with its origin relative to the camera: its latest 3D bounding box, or else the box enclosing its points; None if it has neither a 3D bounding box nor `minimum_box_point_count` points.

**Implementation Details:**
- Key calls: `geometry.Box`, `HomogeneousTransformationMatrix`, `geometry.Scale`, `np.eye`, `hypothesis.points.get_oriented_bounding_box`, `len`, `HomogeneousTransformationMatrix.from_xyz_quaternion`, `hypothesis.latest_annotation_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:104 (PerceptionBelief.from_hypothesis)`

#### `PerceptionBelief._compute_dominant_belief_color`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L177-L198`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L177-L198) (22 LOC)

```python
@staticmethod
def _compute_dominant_belief_color(*, hypothesis: ObjectHypothesis) -> geometry.Color | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `hypothesis`: `ObjectHypothesis` — The hypothesis.

**Returns:** `geometry.Color | None` — The color covering the largest part of `hypothesis`, or None if no color was annotated.

**Implementation Details:**
- Key calls: `geometry.Color.from_rgba`, `dominant_color.color.upper`, `max`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:115 (PerceptionBelief.from_hypothesis)`

#### `PerceptionBelief.center`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L201-L205`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L201-L205) (5 LOC)

```python
@property
def center(self) -> Point3
```

**Explanation:** The position of the center of the object, relative to the root of the world.

**Returns:** `Point3` — Returns `(self.pose.reference_frame.global_transform @ self.pose).position`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:264 (PerceptionBelief._move)`

#### `PerceptionBelief.add_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L209-L224`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L209-L224) (16 LOC)

```python
def add_to_world(self, *, world: World) -> None
```

**Explanation:** Add `annotation` and its body to `world`, the body at the box the object
was seen in, below the world frame of its pass.

**Parameters:**
- `world`: `World` — The world the belief is about.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_connection`, `Connection6DoF.create_with_dofs`, `world.add_semantic_annotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/world_updating.py:87 (WorldUpdatingAnnotator.update)`
- Test references: `test/robokudo_test/test_perception_beliefs.py:1089 (TestConcurrentChanges.test_no_other_thread_changes_the_world_between_matching_and_adding_an_object)`

#### `PerceptionBelief.update_object_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L226-L248`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L226-L248) (23 LOC)

```python
def update_object_in_world(self, *, object_in_world: IsPerceivable, world: World) -> None
```

**Explanation:** Move `object_in_world` to where the object was seen, keeping its orientation
and shape. An `UnknownObject` takes the class of `annotation`; any
other semantic annotation keeps its class.

**Parameters:**
- `object_in_world`: `IsPerceivable` — The object of `world` the belief was matched to.
- `world`: `World` — The world `object_in_world` belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logging.getLogger(PACKAGE_NAME).info`, `logging.getLogger`, `type`, `isinstance`, `self._replace_unknown_object`, `self._move`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/world_updating.py:89 (WorldUpdatingAnnotator.update)`
- Test references: `test/robokudo_test/test_perception_beliefs.py:1115 (TestConcurrentChanges.test_no_other_thread_changes_the_world_between_matching_and_updating_an_object)`

#### `PerceptionBelief._move`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L250-L268`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L250-L268) (19 LOC)

```python
def _move(self, *, body: Body, world: World) -> None
```

**Explanation:** Move `body` so that its center lies where the object was seen, keeping its
orientation. A body that cannot move relative to its parent stays where it is.

**Parameters:**
- `body`: `Body` — The body of the object the belief was matched to.
- `world`: `World` — The world `body` belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `ObjectMatcher.visual_center`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:237 (PerceptionBelief.update_object_in_world)`

#### `PerceptionBelief._replace_unknown_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L270-L288`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L270-L288) (19 LOC)

```python
def _replace_unknown_object(self, *, unknown_object: UnknownObject, world: World) -> None
```

**Explanation:** Replace `unknown_object` by an annotation of the class of `annotation`
rooted at its body, unless `annotation` is an `UnknownObject`.

**Parameters:**
- `unknown_object`: `UnknownObject` — The object of `world` the belief was matched to.
- `world`: `World` — The world `unknown_object` belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `world.remove_semantic_annotation`, `world.add_semantic_annotation`, `type(self.annotation)`, `type`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:239 (PerceptionBelief.update_object_in_world)`

### Class `ObjectMatcher`

**Source:** [`robokudo/src/robokudo/perception_beliefs.py:L295-L453`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L295-L453) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

Decides which perceivable object of the world each belief of a pass is about.

A belief can only be about an object whose center lies within
`maximum_match_distance` of its own and whose size is similar. Of all
assignments of beliefs to such objects, the one taking the most beliefs wins, and
among those the one with the shortest total distance, where an object of another
class counts as `class_mismatch_penalty` farther away.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `maximum_match_distance` | `float` | `0.2` | How far, in meters, the center of a belief may lie from the center of an object for the belief to be about that object. |
| `maximum_match_size_ratio` | `float` | `2.0` | How many times longer the longest edge of a belief may be than that of an object, or the other way round, for the belief to be about that object. |
| `class_mismatch_penalty` | `float` | `0.2` | How much farther, in meters, an object of another class than a belief counts as than it is. |

#### `ObjectMatcher.match`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L324-L385`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L324-L385) (62 LOC)

```python
def match(self, *, beliefs: list[PerceptionBelief], world: World) -> dict[PerceptionBelief, IsPerceivable]
```

**Explanation:** Solves a one-to-one assignment between current-pass `PerceptionBelief` instances and existing perceivable objects (`IsPerceivable`) in `world` using SciPy's Hungarian algorithm (`linear_sum_assignment`). Computes pairwise Euclidean distances between belief centers and `visual_center(body)` of world objects, filters admissible pairs by `maximum_match_distance` and `_agree_in_size`, adds `class_mismatch_penalty` where `_differ_in_class` holds, and assigns a dominant `inadmissible_cost` to rejected pairs so the optimizer maximizes admissible matches first before minimizing total cost, returning only admissible matched pairs.

**Parameters:**
- `beliefs`: `list[PerceptionBelief]` — The beliefs of a pass.
- `world`: `World` — The world whose perceivable objects the beliefs can be about.

**Returns:** `dict[PerceptionBelief, IsPerceivable]` — The object each matched belief is about. No object is taken by more than one belief.

**Implementation Details:**
- Key calls: `zip`, `linear_sum_assignment`, `np.where`, `min`, `np.array`, `self._differ_in_class`, `self._agree_in_size`, `float`, `belief.center.euclidean_distance`, `self.visual_center` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/world_updating.py:83 (WorldUpdatingAnnotator.update)`

#### `ObjectMatcher.visual_center`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L388-L400`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L388-L400) (13 LOC)

```python
@staticmethod
def visual_center(*, body: Body) -> Point3
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body` — The body of an object.

**Returns:** `Point3` — The position of the center of the visual shapes of `body`, or of `body` itself if it has none, relative to the root of the world.

**Implementation Details:**
- Key calls: `body.visual.as_bounding_box_collection_in_frame(body).bounding_box`, `body.visual.as_bounding_box_collection_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:264 (PerceptionBelief._move)`, `robokudo/src/robokudo/perception_beliefs.py:338 (ObjectMatcher.match)`

#### `ObjectMatcher._perceivable_objects`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L403-L414`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L403-L414) (12 LOC)

```python
@staticmethod
def _perceivable_objects(*, world: World) -> list[IsPerceivable]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world.

**Returns:** `list[IsPerceivable]` — The perceivable objects of `world` a belief can be about, one per body.

**Implementation Details:**
- Key calls: `list`, `perceivable_objects.values`, `world.get_semantic_annotations_by_type`, `isinstance`, `perceivable_objects.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:333 (ObjectMatcher.match)`

#### `ObjectMatcher._agree_in_size`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L416-L431`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L416-L431) (16 LOC)

```python
def _agree_in_size(self, *, belief: PerceptionBelief, body: Body) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `belief`: `PerceptionBelief` — The belief.
- `body`: `Body` — The body of an object.

**Returns:** `bool` — Whether the longest edges of the box `belief` was seen in and the visual shapes of `body` are similar; True if `body` has no visual shapes.

**Implementation Details:**
- Key calls: `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:350 (ObjectMatcher.match)`

#### `ObjectMatcher._differ_in_class`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/perception_beliefs.py:L434-L453`](../../../../../robokudo/src/robokudo/perception_beliefs.py#L434-L453) (20 LOC)

```python
@staticmethod
def _differ_in_class(*, belief: PerceptionBelief, object_in_world: IsPerceivable) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `belief`: `PerceptionBelief` — The belief.
- `object_in_world`: `IsPerceivable` — The object.

**Returns:** `bool` — Whether the object of `belief` was classified as something `object_in_world` is not: another class label if either is an `UnknownObject`, else another semantic annotation.

**Implementation Details:**
- Key calls: `isinstance`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:361 (ObjectMatcher.match)`
