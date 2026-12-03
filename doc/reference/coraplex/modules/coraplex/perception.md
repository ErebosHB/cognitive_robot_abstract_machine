[Master Index](../../../README.md) / [Package Guide (`coraplex`)](../../README.md)

# Module `coraplex.perception`

- **Source:** [`coraplex/src/coraplex/perception.py`](../../../../../coraplex/src/coraplex/perception.py) (536 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 6 classes, 0 top-level functions, 18 total functions/methods (18 active, 0 test-only, 0 unreferenced)

## Overview

Implements the perception abstraction layer for `coraplex` plans: JSON-serializable `PerceptionQuery`, pose-updating `Detection` (with 180-degree z-up / x-toward-robot canonicalization and optional orientation preservation), `PerceptionInterface` implementations (`WorldPerception` using visibility ray checks and `RoboKudoPerception` over the ROS 2 `robokudo/query` action server), and the `PerceptionTask` statechart node that executes one-tick perception queries inside compiled plans.

> **Module docstring:** Perception for robot plans: the queries a plan asks, the detections answering them, and
the interfaces and statechart task that perceive through the world or RoboKudo.

## Contents

- **Classes:** [`PerceptionQuery`](#class-perceptionquery) (3 methods), [`Detection`](#class-detection) (3 methods), [`PerceptionInterface`](#class-perceptioninterface) (3 methods), [`WorldPerception`](#class-worldperception) (1 methods), [`RoboKudoPerception`](#class-robokudoperception) (3 methods), [`PerceptionTask`](#class-perceptiontask) (5 methods)

## Classes

### Class `PerceptionQuery`

**Source:** [`coraplex/src/coraplex/perception.py:L62-L143`](../../../../../coraplex/src/coraplex/perception.py#L62-L143) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 33 test

What to look for and where.

Travels to whichever process answers it, so the world and the robot are carried by
reference and resolved against the world on the receiving side.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation` | `type[SemanticAnnotation]` | *(required)* | The semantic annotation for which to perceive. |
| `region` | `VolumetricBoundingBox` | *(required)* | The region in which the object should be detected. |
| `robot` | `AbstractRobot` | *(required)* | ' Robot annotation of the robot that should perceive the object. |
| `world` | `World` | *(required)* | The world in which the object should be detected. |
| `trust_detected_orientation` | `bool` | `True` | Whether to also apply the perception source's detected orientation.  When False, only the detected position is applied to the world; the object's existing orientation is kept. See `Detection.apply_to`. |

#### `PerceptionQuery.from_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/perception.py:L98-L124`](../../../../../coraplex/src/coraplex/perception.py#L98-L124) (27 LOC)

```python
def from_world(self) -> list[Body]
```

**Explanation:** Answers a `PerceptionQuery` directly from the semantic digital twin world model without external sensors. It deduplicates all bodies belonging to `self.world.get_semantic_annotations_by_type(self.semantic_annotation)`, filters them to bodies whose `global_transform.position` lies inside `self.region`, and further filters to those passing `VisibleTo(entity=body, camera=self.robot.get_default_camera())()`.

**Contract (Docstring):** Answer this query from the world model alone.

**Returns:** `list[Body]` — The bodies of the queried annotation that lie inside the region and are visible to the robot's camera. A body several matching annotations describe is one object, so it is reported once.

**Implementation Details:**
- Key calls: `VisibleTo(entity=body, camera=robot_camera)`, `VisibleTo`, `self.robot.get_default_camera`, `self.region.contains`, `dict.fromkeys`, `self.world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `coraplex/src/coraplex/perception.py:339 (WorldPerception.look_for)`
- Test references: `test/coraplex_test/test_perception.py:335 (test_a_body_carrying_several_annotations_is_reported_once)`, `test/coraplex_test/test_perception.py:355 (test_world_perception_follows_the_robots_head)`, `test/coraplex_test/test_perception.py:361 (test_world_perception_follows_the_robots_head)`

#### `PerceptionQuery.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/perception.py:L126-L132`](../../../../../coraplex/src/coraplex/perception.py#L126-L132) (7 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `to_json`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `PerceptionQuery._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/perception.py:L135-L143`](../../../../../coraplex/src/coraplex/perception.py#L135-L143) (9 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`, `tracker.get`, `data.get`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `Detection`

**Source:** [`coraplex/src/coraplex/perception.py:L150-L257`](../../../../../coraplex/src/coraplex/perception.py#L150-L257) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 17 test

One object reported by a perception source.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation` | `type[SemanticAnnotation]` | *(required)* | The annotation the perception source identified the object as. |
| `pose` | `Pose` | *(required)* | Where the perception source saw the object. |

#### `Detection.apply_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/perception.py:L165-L207`](../../../../../coraplex/src/coraplex/perception.py#L165-L207) (43 LOC)

```python
def apply_to(self, *, world: World, trust_orientation: bool=True) -> list[IsPerceivable]
```

**Explanation:** Updates `world` with this detection's perceived pose by resolving the unique target body via `self.resolve_annotations(world=world)` (raising `PerceivedObjectNotInWorld` or `AmbiguousDetection` on failure). It transforms `self.pose` into `world.root`, applies `_frame_with_z_up_and_x_towards` to correct upside-down or inverted-x estimates relative to the robot, and writes either the full pose (`trust_orientation=True`) or only the translated position preserving the body's prior `rotation_matrix` (`trust_orientation=False`) to `body.parent_connection.origin`.

**Contract (Docstring):** Write this detection into `world`, moving the perceived body to where it was
seen.

**Parameters:**
- `world`: `World` — The world holding the annotations this detection refers to.
- `trust_orientation`: `bool` = `True` — Whether to also apply the detected orientation. When False, only the detected position is applied and the body keeps its existing orientation; useful while a perception source's orientation estimate is not yet reliable enough for grasp planning.

**Returns:** `list[IsPerceivable]` — The annotations that were updated.

**Implementation Details:**
- Key calls: `world.transform`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `self._frame_with_z_up_and_x_towards`, `world.get_semantic_annotations_by_type`, `self.resolve_annotations`
- Raises: `AmbiguousDetection` (If the annotation describes more than one body.); `PerceivedObjectNotInWorld` (If the world holds no such annotation.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 13)
- Intra-package callers: `coraplex/src/coraplex/perception.py:532 (PerceptionTask._answer_query)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:332 (setup_multi_robot_apartment)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:444 (physically_simulated_block_context)`, `test/coraplex_test/test_perception.py:133 (test_detection_moves_the_annotated_body_to_the_perceived_pose)`, `test/coraplex_test/test_perception.py:155 (test_detection_of_an_object_the_world_does_not_hold_is_rejected)`, `test/coraplex_test/test_perception.py:171 (test_detection_matching_several_bodies_is_rejected)` (+8 more)

#### `Detection._frame_with_z_up_and_x_towards`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/perception.py:L210-L232`](../../../../../coraplex/src/coraplex/perception.py#L210-L232) (23 LOC)

```python
@staticmethod
def _frame_with_z_up_and_x_towards(*, root_T_frame: HomogeneousTransformationMatrix, root_P_target: Point3) -> HomogeneousTransformationMatrix
```

**Explanation:** Return `root_T_frame` rotated by 180° around its own axes so that its z axis
points along the world z axis and its x axis points towards `root_P_target` as
closely as those rotations allow.

The position is left untouched, and every axis stays on the axis it started on.

**Parameters:**
- `root_T_frame`: `HomogeneousTransformationMatrix` — `HomogeneousTransformationMatrix` which will be rotated
- `root_P_target`: `Point3` — `Point3` towards which root_T_frame x axis will point

**Returns:** `HomogeneousTransformationMatrix` — rotated transformation matrix

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_xyz_rpy`, `root_T_frame.rotation_matrix.x_vector().dot`, `root_T_frame.rotation_matrix.x_vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/perception.py:188 (Detection.apply_to)`

#### `Detection.resolve_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/perception.py:L234-L257`](../../../../../coraplex/src/coraplex/perception.py#L234-L257) (24 LOC)

```python
def resolve_annotations(self, *, world: World) -> list[IsPerceivable]
```

**Explanation:** Find the annotations in `world` that this detection identified.

Several annotations may describe the same body, which is not ambiguous; only an
annotation describing more than one body is.

**Parameters:**
- `world`: `World` — The world to search.

**Returns:** `list[IsPerceivable]` — The matching annotations, all sharing one root body.

**Implementation Details:**
- Key calls: `len`, `AmbiguousDetection`, `PerceivedObjectNotInWorld`, `world.get_semantic_annotations_by_type`
- Raises: `AmbiguousDetection` (If the matching annotations sit on different bodies.); `PerceivedObjectNotInWorld` (If the world holds no instance of the annotation.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/perception.py:181 (Detection.apply_to)`

### Class `PerceptionInterface`

**Source:** [`coraplex/src/coraplex/perception.py:L263-L315`](../../../../../coraplex/src/coraplex/perception.py#L263-L315) | **Bases:** `ABC` | **Class references:** 4 prod, 4 test

A source of detections.

#### `PerceptionInterface.look_for`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/perception.py:L269-L275`](../../../../../coraplex/src/coraplex/perception.py#L269-L275) (7 LOC)

```python
@abstractmethod
def look_for(self, *, query: PerceptionQuery) -> list[Detection]
```

**Explanation:** Report every object this source sees for a perception query.

**Parameters:**
- `query`: `PerceptionQuery` — What to look for and where.

**Returns:** `list[Detection]` — One detection per object seen, empty when the source saw nothing.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.perception.WorldPerception.look_for`, `coraplex.perception.RoboKudoPerception.look_for`
- Intra-package callers: `coraplex/src/coraplex/perception.py:292 (PerceptionInterface.detect)`

#### `PerceptionInterface.detect`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/perception.py:L277-L300`](../../../../../coraplex/src/coraplex/perception.py#L277-L300) (24 LOC)

```python
def detect(self, *, query: PerceptionQuery, accept_first_if_multiple: bool=False) -> Detection | None
```

**Explanation:** Answer a perception query with the one object it asked about.

**Parameters:**
- `query`: `PerceptionQuery` — What to look for and where.
- `accept_first_if_multiple`: `bool` = `False` — Whether several candidates may be resolved by taking the first one. When False, several candidates raise `coraplex.exceptions.UnidentifiedDetections` instead of being chosen between.

**Returns:** `Detection | None` — The object this source saw, None when it saw nothing.

**Implementation Details:**
- Key calls: `len`, `UnidentifiedDetections`, `self.look_for`
- Raises: `UnidentifiedDetections` (If several candidates were seen and none of them may be picked.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 15)
- Intra-package callers: `coraplex/src/coraplex/perception.py:527 (PerceptionTask._answer_query)`
- Test references: `test/coraplex_test/test_perception.py:310 (test_world_perception_reports_the_pose_the_world_holds)`, `test/coraplex_test/test_perception.py:337 (test_a_body_carrying_several_annotations_is_reported_once)`, `test/coraplex_test/test_perception.py:375 (test_world_perception_reports_nothing_outside_the_queried_region)`, `test/coraplex_test/test_perception.py:410 (test_ambiguity_is_reported_with_the_number_of_candidates)`, `test/coraplex_test/test_perception.py:435 (test_accepting_the_first_candidate_answers_with_one_detection)` (+10 more)

#### `PerceptionInterface.from_source`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/perception.py:L303-L315`](../../../../../coraplex/src/coraplex/perception.py#L303-L315) (13 LOC)

```python
@staticmethod
def from_source(*, source: PerceptionSource, ros_node: Node | None=None) -> PerceptionInterface
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `source`: `PerceptionSource` — The kind of source that answers the queries.
- `ros_node`: `Node | None` = `None` — Node a RoboKudo pipeline is reached through.

**Returns:** `PerceptionInterface` — The source to answer queries with.

**Implementation Details:**
- Key calls: `WorldPerception`, `RoboKudoPerception`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/perception.py:506 (PerceptionTask.set_up)`
- Test references: `test/coraplex_test/test_perception.py:112 (test_each_kind_of_perception_source_answers_through_its_own_interface)`

### Class `WorldPerception`

**Source:** [`coraplex/src/coraplex/perception.py:L319-L341`](../../../../../coraplex/src/coraplex/perception.py#L319-L341) | **Bases:** `PerceptionInterface` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 5 test

Source that reads the objects straight out of the world model.

Reports what a perfect sensor would see: every body of the queried annotation that
lies inside the region and is visible to the robot's camera, at the pose the world
already holds.

#### `WorldPerception.look_for`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/perception.py:L328-L341`](../../../../../coraplex/src/coraplex/perception.py#L328-L341) (14 LOC)

```python
def look_for(self, *, query: PerceptionQuery) -> list[Detection]
```

**Explanation (Inherited from `coraplex.perception.PerceptionInterface.look_for`):** Report every object this source sees for a perception query.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `query`: `PerceptionQuery` — What to look for and where.

**Returns:** `list[Detection]` — One detection per object seen, empty when the source saw nothing.

**Implementation Details:**
- Key calls: `Detection`, `query.from_world`, `query.world.get_semantic_annotations_by_type`, `annotation_by_body.setdefault`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.perception.PerceptionInterface.look_for) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.perception.PerceptionInterface.look_for`

### Class `RoboKudoPerception`

**Source:** [`coraplex/src/coraplex/perception.py:L345-L439`](../../../../../coraplex/src/coraplex/perception.py#L345-L439) | **Bases:** `PerceptionInterface` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 13 test

Source that asks a running RoboKudo pipeline over its query action.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_node` | `Node` | *(required)* | Node the action client is created on. |
| `action_name` | `str` | `ROBOKUDO_QUERY_ACTION_NAME` | Action RoboKudo answers queries on. |
| `server_timeout` | `timedelta` | `field(default=timedelta(seconds=10))` | How long to wait for the action server before giving up. |

#### `RoboKudoPerception.look_for`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/perception.py:L365-L385`](../../../../../coraplex/src/coraplex/perception.py#L365-L385) (21 LOC)

```python
def look_for(self, *, query: PerceptionQuery) -> list[Detection]
```

**Explanation (Inherited from `coraplex.perception.PerceptionInterface.look_for`):** Report every object this source sees for a perception query.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `query`: `PerceptionQuery` — What to look for and where.

**Returns:** `list[Detection]` — One detection per object seen, empty when the source saw nothing.

**Implementation Details:**
- Key calls: `self._to_detection`, `self._can_be_requested_object`, `client.send_goal`, `Query.Goal`, `ObjectDesignator`, `query.semantic_annotation.__name__.lower`, `client.wait_for_server`, `self.server_timeout.total_seconds`, `PerceptionSourceUnavailable`, `ActionClient`
- Raises: `PerceptionSourceUnavailable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.perception.PerceptionInterface.look_for) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.perception.PerceptionInterface.look_for`

#### `RoboKudoPerception._can_be_requested_object`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/perception.py:L388-L407`](../../../../../coraplex/src/coraplex/perception.py#L388-L407) (20 LOC)

```python
@staticmethod
def _can_be_requested_object(*, designator: ObjectDesignator, query: PerceptionQuery) -> bool
```

**Explanation:** Whether a reported designator could be the object the query asked for.

A pipeline that only localizes reports no class label, and every object it found
is then a candidate. One that classifies lets the objects that were not asked
for be discarded here.

**Parameters:**
- `designator`: `ObjectDesignator` — The designator the pipeline reported.
- `query`: `PerceptionQuery` — The query it was answering.

**Returns:** `bool` — True if the designator is a candidate for the requested object.

**Implementation Details:**
- Key calls: `designator.type.strip().lower`, `designator.type.strip`, `query.semantic_annotation.__name__.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/perception.py:384 (RoboKudoPerception.look_for)`

#### `RoboKudoPerception._to_detection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/perception.py:L409-L439`](../../../../../coraplex/src/coraplex/perception.py#L409-L439) (31 LOC)

```python
def _to_detection(self, *, designator: ObjectDesignator, query: PerceptionQuery) -> Detection
```

**Explanation:** Converts a `robokudo_msgs.msg.ObjectDesignator` returned by the RoboKudo ROS 2 action server into a `coraplex.perception.Detection`. It takes the first `PoseStamped` in `designator.pose`, looks up `pose_stamped.header.frame_id` in `query.world` via `get_kinematic_structure_entity_by_name`, and builds a `Pose` paired with `query.semantic_annotation`.

**Contract (Docstring):** Convert one RoboKudo object designator into a detection.

The detection is identified as the queried annotation: a pipeline that classifies
has already been narrowed to it by `_can_be_requested_object`, and one that
only localizes answered where the queried object is.

**Parameters:**
- `designator`: `ObjectDesignator` — The designator RoboKudo reported.
- `query`: `PerceptionQuery` — The query it was answering, supplying the annotation and the frame.

**Returns:** `Detection` — The detection carrying the queried annotation and the reported pose.

**Implementation Details:**
- Key calls: `Detection`, `Pose.from_xyz_quaternion`, `world.get_kinematic_structure_entity_by_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/perception.py:381 (RoboKudoPerception.look_for)`

### Class `PerceptionTask`

**Source:** [`coraplex/src/coraplex/perception.py:L446-L536`](../../../../../coraplex/src/coraplex/perception.py#L446-L536) | **Bases:** `CoraplexTickedNode`, `EndedByOwner`, `FailsOnObservingFalse` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 27 test

Statechart node that answers a perception query and writes what it saw into the
world.

The node moves nothing, so it adds no motion constraints and its owner decides when
it succeeded, like a task of a motion. The query is answered on the node's first tick,
so the whole detection takes one tick however long the source needs to reply, and the
node then observes `TRUE` so the surrounding sequence continues. A source that saw
nothing makes it observe `FALSE`, which fails it, so a surrounding
`cramph.composites.TryInOrder` can go and look somewhere else.

> **Warning:** That tick blocks until the source replies, which on the real robot holds
    up the control loop for as long as the pipeline takes to answer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `PerceptionQuery` | *(required)* | What to look for and where. |
| `answered_by` | `PerceptionSource` | *(required)* | Which kind of source answers the query.  Carried by the node rather than read from the context, because on the real robot the chart is answered in the controller's process, whose context does not say how the plan is executed. |
| `perception_source` | `PerceptionInterface \| None` | `field(init=False, default=None)` | The source answering the query, resolved during `set_up`. |
| `_observation` | `ObservationStateValue \| None` | `field(init=False, default=None, repr=False)` | The observation this node keeps once the query has been answered, None before that. |
| `accept_first_if_multiple` | `bool` | `False` | Whether several candidates may be resolved by taking the first one.  When False, several candidates raise `coraplex.exceptions.UnidentifiedDetections` instead of being chosen between. |

#### `PerceptionTask.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/perception.py:L497-L498`](../../../../../coraplex/src/coraplex/perception.py#L497-L498) (2 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (RosContextExtension,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `PerceptionTask.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/perception.py:L500-L511`](../../../../../coraplex/src/coraplex/perception.py#L500-L511) (12 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Extends `cramph.node.StatechartNode.set_up` by choosing the
`perception_source` that answers for `answered_by`.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.perception_source`
- Key calls: `PerceptionInterface.from_source`, `self.context.require_extension`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`

#### `PerceptionTask.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/perception.py:L513-L514`](../../../../../coraplex/src/coraplex/perception.py#L513-L514) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._observation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `cramph.node.StatechartNode.on_start`
- Test references: `test/coraplex_test/test_perception.py:806 (run_perception_task)`, `test/coraplex_test/test_perception.py:888 (test_a_source_that_sees_nothing_leaves_the_task_observing_false)`

#### `PerceptionTask.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/perception.py:L516-L519`](../../../../../coraplex/src/coraplex/perception.py#L516-L519) (4 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue | None` — An optional observation state overwrite

**Implementation Details:**
- Mutates state: `self._observation`
- Key calls: `self._answer_query`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `cramph.node.StatechartNode.on_tick`
- Test references: `test/coraplex_test/test_perception.py:807 (run_perception_task)`, `test/coraplex_test/test_perception.py:890 (test_a_source_that_sees_nothing_leaves_the_task_observing_false)`, `test/coraplex_test/test_perception.py:951 (test_perception_task_answers_its_query_only_once)`

#### `PerceptionTask._answer_query`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/perception.py:L521-L536`](../../../../../coraplex/src/coraplex/perception.py#L521-L536) (16 LOC)

```python
def _answer_query(self) -> ObservationStateValue
```

**Explanation:** Answer the query and write what was seen into the world.

**Returns:** `ObservationStateValue` — True once the object was seen, False when the source saw nothing.

**Implementation Details:**
- Key calls: `detection.apply_to`, `self.perception_source.detect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/perception.py:518 (PerceptionTask.on_tick)`
