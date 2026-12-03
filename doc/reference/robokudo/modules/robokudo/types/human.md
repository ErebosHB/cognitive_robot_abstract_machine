[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.types.human`

- **Source:** [`robokudo/src/robokudo/types/human.py`](../../../../../../robokudo/src/robokudo/types/human.py) (171 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 8 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines human perception annotation types: `FaceAnnotation`, `MimicAnnotation`, `AttributeAnnotation`, `ActivityAnnotation`, `BodyKeypoint`, `BodyKeypointCloud`, `KeypointKind`, and `KeypointAnnotation` (consumed by `HumanAndPoseAnnotator`).

> **Module docstring:** Human-related annotation types for Robokudo.

This module provides types for representing various aspects of human detection
and analysis in computer vision applications. It includes:

* Face detection results
* Facial expressions and mimics
* Human attributes
* Activity recognition
* Body keypoint detection

The types support both 2D and 3D representations where applicable.

## Contents

- **Classes:** [`FaceAnnotation`](#class-faceannotation) (0 methods), [`MimicAnnotation`](#class-mimicannotation) (0 methods), [`AttributeAnnotation`](#class-attributeannotation) (0 methods), [`ActivityAnnotation`](#class-activityannotation) (0 methods), [`BodyKeypoint`](#class-bodykeypoint) (0 methods), [`BodyKeypointCloud`](#class-bodykeypointcloud) (0 methods), [`KeypointKind`](#class-keypointkind) (0 methods), [`KeypointAnnotation`](#class-keypointannotation) (0 methods)

## Classes

### Class `FaceAnnotation`

**Source:** [`robokudo/src/robokudo/types/human.py:L27-L40`](../../../../../../robokudo/src/robokudo/types/human.py#L27-L40) | **Bases:** `ImageROI`, `Points3D`, `Pose` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Face detection result combining 2D, 3D and pose information.

Provides:
* 2D region of interest in image
* 3D point cloud of face
* 6-DOF pose of face

> **Note:**
   Does not contain identity information. Use Classification annotations
   on the parent HumanAnnotation for identity.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MimicAnnotation`

**Source:** [`robokudo/src/robokudo/types/human.py:L44-L53`](../../../../../../robokudo/src/robokudo/types/human.py#L44-L53) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Facial expression or mimic detection result.

Represents detected facial expressions or mimics.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `str` | `str('')` | Type of expression/mimic detected |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AttributeAnnotation`

**Source:** [`robokudo/src/robokudo/types/human.py:L57-L71`](../../../../../../robokudo/src/robokudo/types/human.py#L57-L71) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Generic human attribute annotation.

Used for various human attributes such as:
* Age
* Height
* Clothing
* Gender
* Other physical or visual characteristics

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `str` | `str('')` | Type of attribute |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ActivityAnnotation`

**Source:** [`robokudo/src/robokudo/types/human.py:L75-L96`](../../../../../../robokudo/src/robokudo/types/human.py#L75-L96) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Human activity detection result.

Represents detected human activities and their context.
Can be subclassed for specific activity types.

Examples:
* Pointing
* Waving
* Walking
* Sitting

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `str` | `str('')` | Type of activity detected |
| `interaction_with` | `Any` | `None` | Target of interaction if applicable |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BodyKeypoint`

**Source:** [`robokudo/src/robokudo/types/human.py:L100-L118`](../../../../../../robokudo/src/robokudo/types/human.py#L100-L118) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 6 test

The position of one body part, such as the nose or the left knee, in an image.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `float` | *(required)* | Horizontal position in color image pixels. |
| `y` | `float` | *(required)* | Vertical position in color image pixels. |
| `confidence` | `float` | *(required)* | Confidence of the detector that the body part is at this position. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BodyKeypointCloud`

**Source:** [`robokudo/src/robokudo/types/human.py:L122-L135`](../../../../../../robokudo/src/robokudo/types/human.py#L122-L135) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

The depth measurements around a body keypoint.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `keypoint` | `BodyKeypoint` | *(required)* | The body keypoint the cloud is built around. |
| `points` | `o3d.geometry.PointCloud` | *(required)* | The colored points measured around the keypoint, empty if none were built for it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `KeypointKind`

**Source:** [`robokudo/src/robokudo/types/human.py:L138-L151`](../../../../../../robokudo/src/robokudo/types/human.py#L138-L151) | **Bases:** `StrEnum` | **Class references:** 4 prod, 9 test

What each keypoint of a `KeypointAnnotation` is given as.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `KeypointAnnotation`

**Source:** [`robokudo/src/robokudo/types/human.py:L155-L171`](../../../../../../robokudo/src/robokudo/types/human.py#L155-L171) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 7 test

The body keypoints of one human, indexed by
`robokudo.annotators.human_and_pose.PoseKeypoint`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `keypoints` | `list[BodyKeypoint] \| list[BodyKeypointCloud]` | `field(default_factory=list)` | The keypoints, given as `kind` says. |
| `kind` | `KeypointKind` | `field(kw_only=True)` | What each of the `keypoints` is given as. |

*No methods defined directly on this class (pure data/enum/marker class).*
