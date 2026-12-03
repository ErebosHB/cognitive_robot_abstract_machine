[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.annotation_conversion`

- **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py) (601 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 16 classes, 0 top-level functions, 36 total functions/methods (32 active, 2 test-only, 2 unreferenced)

## Overview

Implements the extensible annotation converter hierarchy (`Annotation2AnnotationConverter` and `Annotation2ODConverter`) used during ROS 2 query result generation (`GenerateQueryResult`). Translates `PoseAnnotation`, `PositionAnnotation`, stamped poses/positions, `SemanticColor`, `Classification`, `BoundingBox3D`, `Shape`/`Cuboid`/`Cylinder`/`Sphere`, and `LocationAnnotation` into `robokudo_msgs` `ObjectDesignator` fields.

> **Module docstring:** This module provides conversion methods from Annotations to other types, such as ROS
Message types.

It's mainly used to in the result generation to fill the query result from the available
annotations, hence it requires a target ObjectDesignator to act on.

## Contents

- **Classes:** [`Annotation2AnnotationConverter`](#class-annotation2annotationconverter) (2 methods), [`Annotation2ODConverter`](#class-annotation2odconverter) (2 methods), [`PoseAnnotationToStampedPoseAnnotationConverter`](#class-poseannotationtostampedposeannotationconverter) (2 methods), [`PositionAnnotationToStampedPoseAnnotationConverter`](#class-positionannotationtostampedposeannotationconverter) (2 methods), [`SemanticColor2ODConverter`](#class-semanticcolor2odconverter) (2 methods), [`Classification2ODConverter`](#class-classification2odconverter) (2 methods), [`StampedPose2ODConverter`](#class-stampedpose2odconverter) (2 methods), [`Pose2ODConverter`](#class-pose2odconverter) (3 methods), [`Position2ODConverter`](#class-position2odconverter) (2 methods), [`StampedPosition2ODConverter`](#class-stampedposition2odconverter) (2 methods), [`BoundingBox3DForShapeSizeConverter`](#class-boundingbox3dforshapesizeconverter) (2 methods), [`Shape2ODConverter`](#class-shape2odconverter) (2 methods), [`Cuboid2ODConverter`](#class-cuboid2odconverter) (3 methods), [`Cylinder2ODConverter`](#class-cylinder2odconverter) (3 methods), [`Sphere2ODConverter`](#class-sphere2odconverter) (3 methods), [`Location2ODConverter`](#class-location2odconverter) (2 methods)

## Classes

### Class `Annotation2AnnotationConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L47-L80`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L47-L80) | **Bases:** `ABC`, `Generic[T]` | **Class references:** 2 prod, 0 test

An abstract converter class for converting annotations to other annotations.

#### `Annotation2AnnotationConverter.can_convert`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L53-L66`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L53-L66) (14 LOC)

```python
@abstractmethod
def can_convert(self, *, annotation: Annotation, target_annotation_type: type) -> bool
```

**Explanation:** Checks whether the converter can convert the given annotation to the given
target annotation type.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.
- `target_annotation_type`: `type` — The target annotation type to convert `annotation` to.

**Returns:** `bool` — Whether the converter can convert `annotation` to `target_annotation_type`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `robokudo.utils.annotation_conversion.PoseAnnotationToStampedPoseAnnotationConverter.can_convert`, `robokudo.utils.annotation_conversion.PositionAnnotationToStampedPoseAnnotationConverter.can_convert`

#### `Annotation2AnnotationConverter.convert`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L69-L80`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L69-L80) (12 LOC)

```python
@abstractmethod
def convert(self, *, annotation: T, cas: CAS | None=None) -> Annotation
```

**Explanation:** Converts the given annotation to the given target annotation type.

Use `self.can_convert` to check whether the converter is able to convert the
given annotation to the desired type.

**Parameters:**
- `annotation`: `T` — The annotation to convert.
- `cas`: `CAS | None` = `None` — The CAS to use for conversion.

**Returns:** `Annotation` — The converted annotation.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Overridden by: `robokudo.utils.annotation_conversion.PoseAnnotationToStampedPoseAnnotationConverter.convert`, `robokudo.utils.annotation_conversion.PositionAnnotationToStampedPoseAnnotationConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`

### Class `Annotation2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L83-L116`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L83-L116) | **Bases:** `ABC`, `Generic[T]` | **Class references:** 12 prod, 0 test

An abstract converter class for converting annotations to object designators.

#### `Annotation2ODConverter.can_convert`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L89-L97`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L89-L97) (9 LOC)

```python
@abstractmethod
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation:** Checks whether the converter can convert the given annotation to an object
designator.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `robokudo.utils.annotation_conversion.SemanticColor2ODConverter.can_convert`, `robokudo.utils.annotation_conversion.Classification2ODConverter.can_convert`, `robokudo.utils.annotation_conversion.StampedPose2ODConverter.can_convert`, `robokudo.utils.annotation_conversion.Pose2ODConverter.can_convert`, `robokudo.utils.annotation_conversion.Position2ODConverter.can_convert`, `robokudo.utils.annotation_conversion.StampedPosition2ODConverter.can_convert`, `robokudo.utils.annotation_conversion.BoundingBox3DForShapeSizeConverter.can_convert`, `robokudo.utils.annotation_conversion.Shape2ODConverter.can_convert` (+4 more)

#### `Annotation2ODConverter.convert`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L100-L116`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L100-L116) (17 LOC)

```python
@abstractmethod
def convert(self, *, annotation: T, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation:** Converts the data of the given annotation to data in the given object
designator.

Modifies the object designator in-place.         Use `self.can_convert` to check
whether the converter is able to convert the given annotation to an object
designator.

**Parameters:**
- `annotation`: `T` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Overridden by: `robokudo.utils.annotation_conversion.SemanticColor2ODConverter.convert`, `robokudo.utils.annotation_conversion.Classification2ODConverter.convert`, `robokudo.utils.annotation_conversion.StampedPose2ODConverter.convert`, `robokudo.utils.annotation_conversion.Pose2ODConverter.convert`, `robokudo.utils.annotation_conversion.Position2ODConverter.convert`, `robokudo.utils.annotation_conversion.StampedPosition2ODConverter.convert`, `robokudo.utils.annotation_conversion.BoundingBox3DForShapeSizeConverter.convert`, `robokudo.utils.annotation_conversion.Shape2ODConverter.convert` (+4 more)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`

### Class `PoseAnnotationToStampedPoseAnnotationConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L124-L148`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L124-L148) | **Bases:** `Annotation2AnnotationConverter[PoseAnnotation]` | **Class references:** 1 prod, 3 test

Extended `Annotation2AnnotationConverter` that converts a `PoseAnnotation` to a
`StampedPoseAnnotation`.

#### `PoseAnnotationToStampedPoseAnnotationConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L132-L138`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L132-L138) (7 LOC)

```python
def can_convert(self, *, annotation: Annotation, target_annotation_type: type) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2AnnotationConverter.can_convert`):** Checks whether the converter can convert the given annotation to the given
target annotation type.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.
- `target_annotation_type`: `type` — The target annotation type to convert `annotation` to.

**Returns:** `bool` — Whether the converter can convert `annotation` to `target_annotation_type`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2AnnotationConverter.can_convert`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:117 (TestUtilsAnnotationConversion.test_pose_annotation_to_stamped_pose_annotation_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:121 (TestUtilsAnnotationConversion.test_pose_annotation_to_stamped_pose_annotation_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:125 (TestUtilsAnnotationConversion.test_pose_annotation_to_stamped_pose_annotation_can_convert)`

#### `PoseAnnotationToStampedPoseAnnotationConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L140-L148`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L140-L148) (9 LOC)

```python
def convert(self, *, annotation: PoseAnnotation, cas: CAS | None=None) -> StampedPoseAnnotation
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2AnnotationConverter.convert`):** Converts the given annotation to the given target annotation type.

Use `self.can_convert` to check whether the converter is able to convert the
given annotation to the desired type.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `PoseAnnotation` — The annotation to convert.
- `cas`: `CAS | None` = `None` — The CAS to use for conversion.

**Returns:** `StampedPoseAnnotation` — The converted annotation.

**Implementation Details:**
- Key calls: `StampedPoseAnnotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2AnnotationConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:137 (TestUtilsAnnotationConversion.test_pose_annotation_to_stamped_pose_annotation_convert)`

### Class `PositionAnnotationToStampedPoseAnnotationConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L151-L174`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L151-L174) | **Bases:** `Annotation2AnnotationConverter[PositionAnnotation]` | **Class references:** 0 prod, 3 test

Extended `Annotation2AnnotationConverter` that converts a `Positionnnotation` to a
`StampedPoseAnnotation`.

#### `PositionAnnotationToStampedPoseAnnotationConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L159-L165`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L159-L165) (7 LOC)

```python
def can_convert(self, *, annotation: Annotation, target_annotation_type: type) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2AnnotationConverter.can_convert`):** Checks whether the converter can convert the given annotation to the given
target annotation type.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.
- `target_annotation_type`: `type` — The target annotation type to convert `annotation` to.

**Returns:** `bool` — Whether the converter can convert `annotation` to `target_annotation_type`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2AnnotationConverter.can_convert`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:151 (TestUtilsAnnotationConversion.test_position_annotation_to_stamped_pose_annotation_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:155 (TestUtilsAnnotationConversion.test_position_annotation_to_stamped_pose_annotation_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:159 (TestUtilsAnnotationConversion.test_position_annotation_to_stamped_pose_annotation_can_convert)`

#### `PositionAnnotationToStampedPoseAnnotationConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L167-L174`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L167-L174) (8 LOC)

```python
def convert(self, *, annotation: PositionAnnotation, cas: CAS | None=None) -> StampedPoseAnnotation
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2AnnotationConverter.convert`):** Converts the given annotation to the given target annotation type.

Use `self.can_convert` to check whether the converter is able to convert the
given annotation to the desired type.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `PositionAnnotation` — The annotation to convert.
- `cas`: `CAS | None` = `None` — The CAS to use for conversion.

**Returns:** `StampedPoseAnnotation` — The converted annotation.

**Implementation Details:**
- Key calls: `StampedPoseAnnotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2AnnotationConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:170 (TestUtilsAnnotationConversion.test_position_annotation_to_stamped_pose_annotation_convert)`

### Class `SemanticColor2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L182-L198`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L182-L198) | **Bases:** `Annotation2ODConverter[SemanticColor]` | **Class references:** 2 prod, 3 test

Extended `Annotation2AnnotationConverter` that converts a `SemanticColor` annotation
to `ObjectDesignator` data.

#### `SemanticColor2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L188-L189`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L188-L189) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:177 (TestUtilsAnnotationConversion.test_semantic_color_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:178 (TestUtilsAnnotationConversion.test_semantic_color_2_od_converter_can_convert)`

#### `SemanticColor2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L191-L198`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L191-L198) (8 LOC)

```python
def convert(self, *, annotation: SemanticColor, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`):** Converts the data of the given annotation to data in the given object
designator.

Modifies the object designator in-place.         Use `self.can_convert` to check
whether the converter is able to convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `SemanticColor` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `object_designator.color.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:189 (TestUtilsAnnotationConversion.test_semantic_color_2_od_converter_convert)`

### Class `Classification2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L201-L217`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L201-L217) | **Bases:** `Annotation2ODConverter[Classification]` | **Class references:** 2 prod, 3 test

Extended `Annotation2AnnotationConverter` that converts a `Classification`
annotation to `ObjectDesignator` data.

#### `Classification2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L207-L208`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L207-L208) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:196 (TestUtilsAnnotationConversion.test_classification_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:197 (TestUtilsAnnotationConversion.test_classification_2_od_converter_can_convert)`

#### `Classification2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L210-L217`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L210-L217) (8 LOC)

```python
def convert(self, *, annotation: Classification, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`):** Converts the data of the given annotation to data in the given object
designator.

Modifies the object designator in-place.         Use `self.can_convert` to check
whether the converter is able to convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Classification` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:208 (TestUtilsAnnotationConversion.test_classification_2_od_converter_convert)`

### Class `StampedPose2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L246-L276`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L246-L276) | **Bases:** `Annotation2ODConverter[StampedPoseAnnotation]` | **Class references:** 3 prod, 3 test

Extended `Annotation2AnnotationConverter` that converts a `StampedPoseAnnotation` to
`ObjectDesignator` data.

#### `StampedPose2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L252-L253`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L252-L253) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:214 (TestUtilsAnnotationConversion.test_stamped_pose_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:215 (TestUtilsAnnotationConversion.test_stamped_pose_2_od_converter_can_convert)`

#### `StampedPose2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L255-L276`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L255-L276) (22 LOC)

```python
def convert(self, *, annotation: StampedPoseAnnotation, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`):** Converts the data of the given annotation to data in the given object
designator.

Modifies the object designator in-place.         Use `self.can_convert` to check
whether the converter is able to convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `StampedPoseAnnotation` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `object_designator.pose_source.append`, `object_designator.pose.append`, `PoseStamped`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:230 (TestUtilsAnnotationConversion.test_stamped_pose_2_od_converter_convert)`

### Class `Pose2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L279-L338`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L279-L338) | **Bases:** `Annotation2ODConverter[PoseAnnotation]` | **Class references:** 2 prod, 4 test

Extended `StampedPose2ODConverter` that converts a `PoseAnnotation` to
`ObjectDesignator` data.

#### `Pose2ODConverter.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L285-L287`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L285-L287) (3 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes `Pose2ODConverter` by composing two downstream converters: `PoseAnnotationToStampedPoseAnnotationConverter` (to promote unstamped poses into `StampedPoseAnnotation`) and `StampedPose2ODConverter` (to serialize stamped poses onto ROS `ObjectDesignator` messages).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.pose_converter`, `self.stamped_pose_converter`
- Key calls: `StampedPose2ODConverter`, `PoseAnnotationToStampedPoseAnnotationConverter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`

#### `Pose2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L289-L290`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L289-L290) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:248 (TestUtilsAnnotationConversion.test_pose_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:249 (TestUtilsAnnotationConversion.test_pose_2_od_converter_can_convert)`

#### `Pose2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L292-L338`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L292-L338) (47 LOC)

```python
def convert(self, *, annotation: PoseAnnotation, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation:** Converts a `PoseAnnotation` into a ROS `PoseStamped` appended onto `object_designator`. Inspects `cas.require_camera_observation()`: if `world_T_camera` is available, transforms the pose from camera coordinates to world coordinates via `transform_pose_from_camera_to_world` and labels `spa.frame` with `world_T_camera.reference_frame.name`; otherwise retains camera coordinates and sets `spa.frame` to `camera.root.name`. Populates the ROS `Time` stamp from `observation.timestamp_nanoseconds` and delegates final serialization to `self.stamped_pose_converter.convert`.

**Contract (Docstring):** Converts the data of the given annotation to data in the given object
designator.

Use `self.can_convert` to check whether the converter is able to convert the
given annotation to an object designator. Conversion requires a valid camera to
world transform in the given CAS.

**Parameters:**
- `annotation`: `PoseAnnotation` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.stamped_pose_converter.convert`, `str`, `observation.world_T_camera_or_raise`, `Time`, `int`, `self.pose_converter.convert`, `transform_pose_from_camera_to_world`, `cas.require_camera_observation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:264 (TestUtilsAnnotationConversion.test_pose_2_od_converter_convert_in_camera)`, `test/robokudo_test/test_utils_annotation_conversion.py:302 (TestUtilsAnnotationConversion.test_pose_2_od_converter_convert_in_world)`

### Class `Position2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L341-L406`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L341-L406) | **Bases:** `Annotation2ODConverter[PositionAnnotation]` | **Class references:** 2 prod, 3 test

Extended `Annotation2AnnotationConverter` that converts a `PositionAnnotation` to
`ObjectDesignator` data.

#### `Position2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L347-L348`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L347-L348) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:335 (TestUtilsAnnotationConversion.test_position_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:336 (TestUtilsAnnotationConversion.test_position_2_od_converter_can_convert)`

#### `Position2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L350-L406`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L350-L406) (57 LOC)

```python
def convert(self, *, annotation: PositionAnnotation, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation:** Converts an orientation-free `PositionAnnotation` in camera coordinates into a world-frame `PoseStamped` entry on `object_designator`. Synthesizes a temporary `PoseAnnotation` with `annotation.translation` and an identity quaternion `[0, 0, 0, 1]`, transforms it to world coordinates via `transform_pose_from_camera_to_world`, stamps the resulting `PoseStamped` using `cas.require_camera_observation().timestamp_nanoseconds` and `world_T_camera.reference_frame.name`, and appends both the pose and `annotation.source` to `object_designator`.

**Contract (Docstring):** Converts the data of the given annotation to data in the given object
designator.

Use `self.can_convert` to check whether the converter is able to convert the
given annotation to an object designator. Conversion requires a valid camera to
world transform in the given CAS.

**Parameters:**
- `annotation`: `PositionAnnotation` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `object_designator.pose_source.append`, `object_designator.pose.append`, `str`, `observation.world_T_camera_or_raise`, `Time`, `int`, `cas.require_camera_observation`, `PoseStamped`, `transform_pose_from_camera_to_world`, `pos.rotation.insert` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:353 (TestUtilsAnnotationConversion.test_position_2_od_converter_convert)`

### Class `StampedPosition2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L409-L468`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L409-L468) | **Bases:** `Annotation2ODConverter[StampedPositionAnnotation]` | **Class references:** 2 prod, 3 test

Extended `Annotation2AnnotationConverter` that converts a
`StampedPositionAnnotation` to `ObjectDesignator` data.

#### `StampedPosition2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L415-L416`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L415-L416) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:374 (TestUtilsAnnotationConversion.test_stamped_position_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:375 (TestUtilsAnnotationConversion.test_stamped_position_2_od_converter_can_convert)`

#### `StampedPosition2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L418-L468`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L418-L468) (51 LOC)

```python
def convert(self, *, annotation: StampedPositionAnnotation, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation:** Converts a `StampedPositionAnnotation` into a world-frame `PoseStamped` entry on `object_designator` while preserving the annotation's original stamp metadata. Wraps `annotation.translation` with an identity quaternion `[0, 0, 0, 1]` inside a temporary `PoseAnnotation`, transforms it into world coordinates via `transform_pose_from_camera_to_world`, copies `annotation.frame` and `annotation.timestamp` verbatim onto `ps.header`, and appends both the pose and `annotation.source` to `object_designator`.

**Contract (Docstring):** Converts the data of the given annotation to data in the given object
designator.

Use `self.can_convert` to check whether the converter is able to convert the
given annotation to an object designator. Conversion requires a valid camera to
world transform in the given CAS.

**Parameters:**
- `annotation`: `StampedPositionAnnotation` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `object_designator.pose_source.append`, `object_designator.pose.append`, `PoseStamped`, `transform_pose_from_camera_to_world`, `pos.rotation.insert`, `pos.translation.insert`, `PoseAnnotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:394 (TestUtilsAnnotationConversion.test_stamped_position_2_od_converter_convert)`

### Class `BoundingBox3DForShapeSizeConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L471-L497`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L471-L497) | **Bases:** `Annotation2ODConverter[BoundingBox3D]` | **Class references:** 2 prod, 3 test

Extended `Annotation2AnnotationConverter` that converts a
`robokudo.types.cv.BoundingBox3D` to `ObjectDesignator` data.

#### `BoundingBox3DForShapeSizeConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L477-L478`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L477-L478) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:417 (TestUtilsAnnotationConversion.test_bounding_box_3d_for_shape_size_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:418 (TestUtilsAnnotationConversion.test_bounding_box_3d_for_shape_size_converter_can_convert)`

#### `BoundingBox3DForShapeSizeConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L480-L497`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L480-L497) (18 LOC)

```python
def convert(self, *, annotation: BoundingBox3D, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`):** Converts the data of the given annotation to data in the given object
designator.

Modifies the object designator in-place.         Use `self.can_convert` to check
whether the converter is able to convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `BoundingBox3D` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `object_designator.shape_size.append`, `float`, `ShapeSize`, `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:431 (TestUtilsAnnotationConversion.test_bounding_box_3d_for_shape_size_converter_convert)`

### Class `Shape2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L500-L512`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L500-L512) | **Bases:** `Annotation2ODConverter[Shape]` | **Class references:** 5 prod, 3 test

Extended `Annotation2AnnotationConverter` that converts a `Shape` annotation to
`ObjectDesignator` data.

#### `Shape2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L506-L507`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L506-L507) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:445 (TestUtilsAnnotationConversion.test_shape_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:446 (TestUtilsAnnotationConversion.test_shape_2_od_converter_can_convert)`

#### `Shape2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L509-L512`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L509-L512) (4 LOC)

```python
def convert(self, *, annotation: Shape, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`):** Converts the data of the given annotation to data in the given object
designator.

Modifies the object designator in-place.         Use `self.can_convert` to check
whether the converter is able to convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Shape` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `object_designator.shape.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:456 (TestUtilsAnnotationConversion.test_shape_2_od_converter_convert)`

### Class `Cuboid2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L515-L532`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L515-L532) | **Bases:** `Annotation2ODConverter[Cuboid]` | **Class references:** 2 prod, 3 test

Extended `Shape2ODConverter` that converts a `Cuboid` annotation to
`ObjectDesignator` data.

#### `Cuboid2ODConverter.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L521-L522`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L521-L522) (2 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes `Cuboid2ODConverter` by instantiating an internal `Shape2ODConverter` delegate that handles common `Shape` to `ObjectDesignator` serialization.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.shape_converter`
- Key calls: `Shape2ODConverter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`

#### `Cuboid2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L524-L525`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L524-L525) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:463 (TestUtilsAnnotationConversion.test_cuboid_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:464 (TestUtilsAnnotationConversion.test_cuboid_2_od_converter_can_convert)`

#### `Cuboid2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L527-L532`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L527-L532) (6 LOC)

```python
def convert(self, *, annotation: Cuboid, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`):** Converts the data of the given annotation to data in the given object
designator.

Modifies the object designator in-place.         Use `self.can_convert` to check
whether the converter is able to convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Cuboid` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.shape_converter.convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:474 (TestUtilsAnnotationConversion.test_cuboid_2_od_converter_convert)`

### Class `Cylinder2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L535-L552`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L535-L552) | **Bases:** `Annotation2ODConverter[Cylinder]` | **Class references:** 2 prod, 3 test

Extended `Shape2ODConverter` that converts a `Cylinder` annotation to
`ObjectDesignator` data.

#### `Cylinder2ODConverter.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L541-L542`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L541-L542) (2 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes `Cylinder2ODConverter` by instantiating an internal `Shape2ODConverter` delegate that handles common `Shape` to `ObjectDesignator` serialization.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.shape_converter`
- Key calls: `Shape2ODConverter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`

#### `Cylinder2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L544-L545`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L544-L545) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:486 (TestUtilsAnnotationConversion.test_cylinder_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:487 (TestUtilsAnnotationConversion.test_cylinder_2_od_converter_can_convert)`

#### `Cylinder2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L547-L552`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L547-L552) (6 LOC)

```python
def convert(self, *, annotation: Cylinder, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`):** Converts the data of the given annotation to data in the given object
designator.

Modifies the object designator in-place.         Use `self.can_convert` to check
whether the converter is able to convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Cylinder` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.shape_converter.convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:497 (TestUtilsAnnotationConversion.test_cylinder_2_od_converter_convert)`

### Class `Sphere2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L555-L579`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L555-L579) | **Bases:** `Annotation2ODConverter[Sphere]` | **Class references:** 2 prod, 3 test

Extended `Shape2ODConverter` that converts a `Sphere` annotation to
`ObjectDesignator` data.

#### `Sphere2ODConverter.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L561-L562`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L561-L562) (2 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes `Sphere2ODConverter` by instantiating an internal `Shape2ODConverter` delegate that handles common `Shape` to `ObjectDesignator` serialization.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.shape_converter`
- Key calls: `Shape2ODConverter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`

#### `Sphere2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L564-L565`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L564-L565) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:481 (TestUtilsAnnotationConversion.test_sphere_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:482 (TestUtilsAnnotationConversion.test_sphere_2_od_converter_can_convert)`

#### `Sphere2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L567-L579`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L567-L579) (13 LOC)

```python
def convert(self, *, annotation: Sphere, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`):** Converts the data of the given annotation to data in the given object
designator.

Modifies the object designator in-place.         Use `self.can_convert` to check
whether the converter is able to convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Sphere` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.shape_converter.convert`, `object_designator.shape_size.append`, `logger.info`, `ShapeSize`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:510 (TestUtilsAnnotationConversion.test_sphere_2_od_converter_convert)`

### Class `Location2ODConverter`

**Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L582-L601`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L582-L601) | **Bases:** `Annotation2ODConverter[LocationAnnotation]` | **Class references:** 2 prod, 4 test

Extended `Shape2ODConverter` that converts a `LocationAnnotation` to
`ObjectDesignator` data.

#### `Location2ODConverter.can_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L588-L589`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L588-L589) (2 LOC)

```python
def can_convert(self, *, annotation: Annotation) -> bool
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`):** Checks whether the converter can convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `Annotation` — The annotation to check for conversion.

**Returns:** `bool` — Whether the converter can convert `annotation` to `ObjectDesignator`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.can_convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:404 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:520 (TestUtilsAnnotationConversion.test_location_2_od_converter_can_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:521 (TestUtilsAnnotationConversion.test_location_2_od_converter_can_convert)`

#### `Location2ODConverter.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotation_conversion.py:L591-L601`](../../../../../../robokudo/src/robokudo/utils/annotation_conversion.py#L591-L601) (11 LOC)

```python
def convert(self, *, annotation: LocationAnnotation, cas: CAS, object_designator: ObjectDesignator) -> None
```

**Explanation (Inherited from `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`):** Converts the data of the given annotation to data in the given object
designator.

Modifies the object designator in-place.         Use `self.can_convert` to check
whether the converter is able to convert the given annotation to an object
designator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `annotation`: `LocationAnnotation` — The annotation to convert.
- `cas`: `CAS` — The CAS to use for conversion.
- `object_designator`: `ObjectDesignator` — The object designator to fill with the data of `annotation`

**Returns:** `None`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 2)
- Overrides: `robokudo.utils.annotation_conversion.Annotation2ODConverter.convert`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:410 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/annotation_conversion.py:320 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:336 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:530 (Cuboid2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:550 (Cylinder2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:577 (Sphere2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:531 (TestUtilsAnnotationConversion.test_location_2_od_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:543 (TestUtilsAnnotationConversion.test_location_2_od_converter_convert_with_legacy_name_fallback)`
