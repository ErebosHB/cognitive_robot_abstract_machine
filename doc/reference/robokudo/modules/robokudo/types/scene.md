[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.types.scene`

- **Source:** [`robokudo/src/robokudo/types/scene.py`](../../../../../../robokudo/src/robokudo/types/scene.py) (203 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 8 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines the scene-analysis hypothesis hierarchy rooted at `AnalyzableAnnotation` (holding nested `annotations`, 3D `points`/`point_indices`, `object_knowledge`, and `ImageROI`): `ObjectHypothesis` (with `class_label` and `determine_semantic_class`), `HumanHypothesis`, `RegionHypothesis`, `ParthoodHypothesis` (`ParthoodComponentHypothesis`, `ParthoodFeatureHypothesis`), and `OccupiedAnnotation`.

> **Module docstring:** Types for the elements of a scene that RoboKudo analyzes: object, human, region and part
hypotheses and occupancy annotations, each with its point cloud, image region and nested
annotations.

## Contents

- **Classes:** [`AnalyzableAnnotation`](#class-analyzableannotation) (1 methods), [`ObjectHypothesis`](#class-objecthypothesis) (2 methods), [`HumanHypothesis`](#class-humanhypothesis) (1 methods), [`RegionHypothesis`](#class-regionhypothesis) (0 methods), [`ParthoodHypothesis`](#class-parthoodhypothesis) (0 methods), [`ParthoodComponentHypothesis`](#class-parthoodcomponenthypothesis) (0 methods), [`ParthoodFeatureHypothesis`](#class-parthoodfeaturehypothesis) (0 methods), [`OccupiedAnnotation`](#class-occupiedannotation) (0 methods)

## Classes

### Class `AnalyzableAnnotation`

**Source:** [`robokudo/src/robokudo/types/scene.py:L31-L77`](../../../../../../robokudo/src/robokudo/types/scene.py#L31-L77) | **Bases:** `IdentifiableAnnotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

An Annotation that describes an entity observed in the scene, that shall be analyzed further.
This is considered as a super class for everything that could potentially be necessary to look at.
Examples for this are: Detected objects, Detected humans, but also subparts of detected objects.
The latter includes specific features of an object or subcomponents that need their individual analysis.

Analyzables can get their own Annotations, might have 3D/6D points and their own ROI.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotations` | `list` | `field(default_factory=list)` | List of associated annotations. |
| `points` | `o3d.geometry.PointCloud` | `None` | Point cloud data. |
| `point_indices` | `list` | `field(default_factory=list)` | Indices into point cloud. |
| `object_knowledge` | `Body \| None` | `None` | A reference to an SDT Body, if present. |
| `roi` | `ImageROI` | `field(default_factory=ImageROI)` | Image region of interest. |

#### `AnalyzableAnnotation.latest_annotation_of_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/scene.py:L66-L77`](../../../../../../robokudo/src/robokudo/types/scene.py#L66-L77) (12 LOC)

```python
def latest_annotation_of_type(self, *, annotation_type: type[AnnotationType]) -> AnnotationType | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotation_type`: `type[AnnotationType]` — The type of the annotation.

**Returns:** `AnnotationType | None` — The annotation of `annotation_type` added last to `annotations`, or None if there is none.

**Implementation Details:**
- Key calls: `reversed`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 6)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:98 (PerceptionBelief.from_hypothesis)`, `robokudo/src/robokudo/perception_beliefs.py:145 (PerceptionBelief._compute_belief_bounding_box)`, `robokudo/src/robokudo/types/scene.py:95 (ObjectHypothesis.class_label)`, `robokudo/src/robokudo/types/scene.py:109 (ObjectHypothesis.determine_semantic_class)`
- Test references: `test/robokudo_test/test_perception_beliefs.py:987 (TestPerceivableObjectsOfTheWorld.test_perceivable_body_moves_to_where_it_was_seen_and_keeps_its_orientation)`, `test/robokudo_test/test_perception_beliefs.py:1010 (TestPerceivableObjectsOfTheWorld.test_perceivable_body_moves_in_a_pass_that_also_adds_an_object)`, `test/robokudo_test/test_perception_beliefs.py:1016 (TestPerceivableObjectsOfTheWorld.test_perceivable_body_moves_in_a_pass_that_also_adds_an_object)`, `test/robokudo_test/test_process.py:539 (TestJoiningAWorldWithARobot.test_perceived_object_reaches_the_shared_world_where_the_robot_saw_it)`, `test/robokudo_test/test_types_scene.py:33 (TestLatestAnnotationOfType.test_returns_the_annotation_added_last)` (+1 more)

### Class `ObjectHypothesis`

**Source:** [`robokudo/src/robokudo/types/scene.py:L81-L118`](../../../../../../robokudo/src/robokudo/types/scene.py#L81-L118) | **Bases:** `AnalyzableAnnotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

Hypothesis about an object in the scene.

Basic object hypothesis without additional specialization. Inherits all capabilities
from AnalyzableAnnotation.

#### `ObjectHypothesis.class_label`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/scene.py:L90-L98`](../../../../../../robokudo/src/robokudo/types/scene.py#L90-L98) (9 LOC)

```python
@property
def class_label(self) -> str | None
```

**Explanation:** The class name of the latest classification of this hypothesis, or None if it
was not classified.

**Returns:** `str | None`

**Implementation Details:**
- Key calls: `self.latest_annotation_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 4, tests: 13)
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:109 (PerceptionBelief.from_hypothesis)`, `robokudo/src/robokudo/perception_beliefs.py:128 (PerceptionBelief.from_hypothesis)`, `robokudo/src/robokudo/types/scene.py:111 (ObjectHypothesis.determine_semantic_class)`, `robokudo/src/robokudo/types/scene.py:115 (ObjectHypothesis.determine_semantic_class)`
- Test references: `test/robokudo_test/test_perception_beliefs.py:274 (TestNewObjects.test_unclassified_object_becomes_an_unknown_object_at_its_world_pose)`, `test/robokudo_test/test_perception_beliefs.py:337 (TestNewObjects.test_semantic_annotation_keeps_the_label_the_object_was_classified_with)`, `test/robokudo_test/test_perception_beliefs.py:352 (TestNewObjects.test_object_whose_label_names_no_semantic_annotation_keeps_the_label)`, `test/robokudo_test/test_perception_beliefs.py:367 (TestNewObjects.test_object_classified_without_confidence_becomes_an_unknown_object)`, `test/robokudo_test/test_perception_beliefs.py:454 (TestNewObjects.test_each_object_of_a_pass_becomes_an_object_of_its_own)` (+8 more)

#### `ObjectHypothesis.determine_semantic_class`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/scene.py:L100-L118`](../../../../../../robokudo/src/robokudo/types/scene.py#L100-L118) (19 LOC)

```python
def determine_semantic_class(self, *, minimum_class_confidence: float) -> type[IsPerceivable]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `minimum_class_confidence`: `float` — How confident a classification has to be.

**Returns:** `type[IsPerceivable]` — The semantic annotation `class_label` names, if the latest classification is at least `minimum_class_confidence` confident; else `UnknownObject`.

**Implementation Details:**
- Key calls: `annotation_class_by_label`, `self.latest_annotation_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Overridden by: `robokudo.types.scene.HumanHypothesis.determine_semantic_class`
- Intra-package callers: `robokudo/src/robokudo/perception_beliefs.py:119 (PerceptionBelief.from_hypothesis)`
- Test references: `test/robokudo_test/test_types_scene.py:91 (TestDetermineSemanticClass.test_is_the_semantic_annotation_a_confident_class_label_names)`, `test/robokudo_test/test_types_scene.py:103 (TestDetermineSemanticClass.test_is_an_unknown_object_below_the_minimum_confidence)`, `test/robokudo_test/test_types_scene.py:115 (TestDetermineSemanticClass.test_is_an_unknown_object_for_a_label_naming_no_semantic_annotation)`, `test/robokudo_test/test_types_scene.py:121 (TestDetermineSemanticClass.test_is_an_unknown_object_without_a_classification)`

### Class `HumanHypothesis`

**Source:** [`robokudo/src/robokudo/types/scene.py:L122-L148`](../../../../../../robokudo/src/robokudo/types/scene.py#L122-L148) | **Bases:** `ObjectHypothesis` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 17 test

Hypothesis about a human in the scene.

Its `points` and `roi` cover the largest region of the person detected
so far, such as the union of a face and a full body detection. Detected features
such as body parts or activities are annotated individually.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal` | `Any` | `None` | Goal associated with the human. |
| `result` | `Any` | `None` | Result of human-related processing. |

#### `HumanHypothesis.determine_semantic_class`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/types/scene.py:L141-L148`](../../../../../../robokudo/src/robokudo/types/scene.py#L141-L148) (8 LOC)

```python
def determine_semantic_class(self, *, minimum_class_confidence: float) -> type[IsPerceivable]
```

**Explanation:** Unlike `ObjectHypothesis.determine_semantic_class`, `Human`
whatever the classification says.

**Parameters:**
- `minimum_class_confidence`: `float` — How confident a classification has to be.

**Returns:** `type[IsPerceivable]` — The semantic annotation `class_label` names, if the latest classification is at least `minimum_class_confidence` confident; else `UnknownObject`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.types.scene.ObjectHypothesis.determine_semantic_class) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `robokudo.types.scene.ObjectHypothesis.determine_semantic_class`
- Test references: `test/robokudo_test/test_types_scene.py:127 (TestDetermineSemanticClass.test_is_human_for_an_unclassified_human)`, `test/robokudo_test/test_types_scene.py:137 (TestDetermineSemanticClass.test_is_human_for_a_human_whatever_its_class_label)`

### Class `RegionHypothesis`

**Source:** [`robokudo/src/robokudo/types/scene.py:L152-L160`](../../../../../../robokudo/src/robokudo/types/scene.py#L152-L160) | **Bases:** `AnalyzableAnnotation`, `Nameable` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Hypothesis about a region in the scene.

A part of the 3D space to analyze that is not necessarily one object, such as the
region above a sofa for free seat estimation or a sink checked for water.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ParthoodHypothesis`

**Source:** [`robokudo/src/robokudo/types/scene.py:L164-L171`](../../../../../../robokudo/src/robokudo/types/scene.py#L164-L171) | **Bases:** `AnalyzableAnnotation`, `Nameable` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Hypothesis about a part of an object: a feature, such as a logo, or a component,
such as the control unit of an electrical device.

An inaccurate object pose can place the part on the wrong region, for example on the
front face when the pose is off by 180 degrees around the up axis.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ParthoodComponentHypothesis`

**Source:** [`robokudo/src/robokudo/types/scene.py:L175-L179`](../../../../../../robokudo/src/robokudo/types/scene.py#L175-L179) | **Bases:** `ParthoodHypothesis` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Hypothesis about a component of an object, such as the control unit of an electrical
device.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ParthoodFeatureHypothesis`

**Source:** [`robokudo/src/robokudo/types/scene.py:L183-L189`](../../../../../../robokudo/src/robokudo/types/scene.py#L183-L189) | **Bases:** `ParthoodHypothesis` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Hypothesis about a surface or visual feature of an object, such as a logo, text, a
decorative element or a surface pattern.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OccupiedAnnotation`

**Source:** [`robokudo/src/robokudo/types/scene.py:L193-L203`](../../../../../../robokudo/src/robokudo/types/scene.py#L193-L203) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Annotation indicating region occupancy.

This annotation can be used to indicate that a region is occupied.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `occupied` | `bool` | `False` | Indicator for whether the region is occupied or not. |

*No methods defined directly on this class (pure data/enum/marker class).*
