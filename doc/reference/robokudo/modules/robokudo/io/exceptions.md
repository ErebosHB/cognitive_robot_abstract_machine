[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.exceptions`

- **Source:** [`robokudo/src/robokudo/io/exceptions.py`](../../../../../../robokudo/src/robokudo/io/exceptions.py) (530 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 22 classes, 0 top-level functions, 42 total functions/methods (42 active, 0 test-only, 0 unreferenced)

## Overview

Defines 22 I/O-layer `RoboKudoError` dataclass exceptions covering compressed-depth decoding, unsupported rotations and camera distortion models, TF frame ambiguities, ray-tracing robot/camera resolution, MongoDB view/codec mismatches, shared-world replay conflicts (`ReplayWorldShared`), and file-playback source validation.

> **Module docstring:** Errors raised by RoboKudo camera interfaces.

## Contents

- **Classes:** [`UnsupportedDepthCompression`](#class-unsupporteddepthcompression) (2 methods), [`CompressedDepthDecodingFailed`](#class-compresseddepthdecodingfailed) (2 methods), [`UnsupportedDepthEncoding`](#class-unsupporteddepthencoding) (2 methods), [`InvalidStereoCameraConfiguration`](#class-invalidstereocameraconfiguration) (0 methods), [`UnsupportedImageRotation`](#class-unsupportedimagerotation) (2 methods), [`CameraDistortionModelMissing`](#class-cameradistortionmodelmissing) (2 methods), [`UnsupportedCameraDistortionModel`](#class-unsupportedcameradistortionmodel) (2 methods), [`CameraFrameIsReferenceFrame`](#class-cameraframeisreferenceframe) (2 methods), [`FrameNamesSeveralBodies`](#class-framenamesseveralbodies) (2 methods), [`RobotAnnotationMissing`](#class-robotannotationmissing) (2 methods), [`RobotAnnotationAmbiguous`](#class-robotannotationambiguous) (2 methods), [`CameraAnnotationMissing`](#class-cameraannotationmissing) (2 methods), [`CameraAnnotationAmbiguous`](#class-cameraannotationambiguous) (2 methods), [`CameraPoseOverrideUnavailable`](#class-cameraposeoverrideunavailable) (2 methods), [`RecordedViewMissing`](#class-recordedviewmissing) (2 methods), [`ReplayWorldShared`](#class-replayworldshared) (2 methods), [`CASViewCodecMissing`](#class-casviewcodecmissing) (2 methods), [`UnknownViewSerializer`](#class-unknownviewserializer) (2 methods), [`ViewStorageFailed`](#class-viewstoragefailed) (2 methods), [`RecordedViewNameMismatch`](#class-recordedviewnamemismatch) (2 methods), [`InvalidFileSequence`](#class-invalidfilesequence) (2 methods), [`InvalidFileSource`](#class-invalidfilesource) (2 methods)

## Classes

### Class `UnsupportedDepthCompression`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L19-L33`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L19-L33) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A depth message declares a transport other than compressed depth.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `compression` | `str` | *(required)* | Transport description supplied by the message. |

#### `UnsupportedDepthCompression.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L29-L30`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L29-L30) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedDepthCompression.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L32-L33`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L32-L33) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CompressedDepthDecodingFailed`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L37-L48`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L37-L48) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A compressed-depth image payload cannot be decoded.

#### `CompressedDepthDecodingFailed.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L42-L43`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L42-L43) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CompressedDepthDecodingFailed.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L45-L48`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L45-L48) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedDepthEncoding`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L52-L69`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L52-L69) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A compressed depth message declares an unsupported sample representation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `encoding` | `str` | *(required)* | Depth representation declared by the message. |

#### `UnsupportedDepthEncoding.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L62-L63`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L62-L63) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedDepthEncoding.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L65-L69`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L65-L69) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidStereoCameraConfiguration`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L74-L77`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L74-L77) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 2 test

Base for stereo settings that contradict the camera input contract.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnsupportedImageRotation`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L82-L103`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L82-L103) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

A requested image rotation is outside the supported orientations.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rotation` | `str \| None` | *(required)* | Unsupported rotation supplied to the camera interface. |

#### `UnsupportedImageRotation.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L92-L96`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L92-L96) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Identify the unsupported rotation.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedImageRotation.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L98-L103`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L98-L103) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** List the supported rotation choices.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CameraDistortionModelMissing`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L108-L133`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L108-L133) | **Bases:** `InvalidCameraObservation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Nonzero distortion coefficients have no declared distortion model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | `field(init=False)` | Description of the missing model and its coefficients. |
| `coefficients` | `tuple[float, ...]` | *(required)* | Distortion coefficients supplied without a model. |

#### `CameraDistortionModelMissing.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L123-L127`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L123-L127) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Describe the coefficients that require a distortion model.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.reason`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.DataclassException.__post_init__`

#### `CameraDistortionModelMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L129-L133`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L129-L133) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Identify the missing calibration metadata.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.exceptions.InvalidCameraObservation.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedCameraDistortionModel`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L137-L167`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L137-L167) | **Bases:** `InvalidCameraObservation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Camera calibration declares a distortion model the adapter cannot interpret.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | `field(init=False)` | Description of the unsupported model. |
| `distortion_model` | `str` | *(required)* | Unrecognized distortion model supplied by the camera. |

#### `UnsupportedCameraDistortionModel.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L152-L156`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L152-L156) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Describe the unrecognized calibration model.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.reason`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.DataclassException.__post_init__`

#### `UnsupportedCameraDistortionModel.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L158-L167`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L158-L167) (10 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** List the models supported at the camera-info boundary.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.exceptions.InvalidCameraObservation.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CameraFrameIsReferenceFrame`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L174-L201`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L174-L201) | **Bases:** `InvalidCameraObservation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A camera pose is measured against the frame of the camera itself.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | `field(init=False)` | Description of the frame measured against itself. |
| `frame` | `str` | *(required)* | The name of the camera frame and of the frame its pose is measured against. |

#### `CameraFrameIsReferenceFrame.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L189-L195`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L189-L195) (7 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Name the camera frame the pose is measured against.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.reason`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.DataclassException.__post_init__`

#### `CameraFrameIsReferenceFrame.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L197-L201`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L197-L201) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Point to the frames of the world to measure the camera pose against.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.exceptions.InvalidCameraObservation.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `FrameNamesSeveralBodies`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L205-L235`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L205-L235) | **Bases:** `InvalidCameraObservation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A frame of a camera pose names more than one body of the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | `field(init=False)` | Description of the ambiguous frame. |
| `frame` | `str` | *(required)* | The name of the frame. |
| `body_names` | `tuple[str, ...]` | *(required)* | The names of the bodies the frame names. |

#### `FrameNamesSeveralBodies.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L225-L229`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L225-L229) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Name the ambiguous frame and the bodies it names.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.reason`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.DataclassException.__post_init__`

#### `FrameNamesSeveralBodies.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L231-L235`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L231-L235) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Ask for unique or full body names.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.exceptions.InvalidCameraObservation.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RobotAnnotationMissing`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L242-L266`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L242-L266) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Raised when no semantic robot matches the runtime-world selection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot_name` | `str \| None` | `None` | Requested robot name, or `None` when no name was configured. |

#### `RobotAnnotationMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L252-L260`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L252-L260) (9 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Describe the missing robot selection.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RobotAnnotationMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L262-L266`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L262-L266) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Describe how to make a runtime robot selectable.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RobotAnnotationAmbiguous`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L270-L290`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L270-L290) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when runtime-world robot selection has multiple valid results.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot_names` | `tuple[str, ...]` | *(required)* | Names of robot annotations that satisfy the selection. |

#### `RobotAnnotationAmbiguous.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L280-L284`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L280-L284) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Describe the ambiguous robot selection.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RobotAnnotationAmbiguous.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L286-L290`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L286-L290) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Describe how to select one runtime robot.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CameraAnnotationMissing`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L297-L313`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L297-L313) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

Raised when no semantic camera matches the configured selection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `camera_name` | `str \| None` | `None` | Requested camera name, or `None` when no name was configured. |

#### `CameraAnnotationMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L307-L310`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L307-L310) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CameraAnnotationMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L312-L313`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L312-L313) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CameraAnnotationAmbiguous`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L317-L331`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L317-L331) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Raised when camera selection has more than one valid result.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `camera_names` | `tuple[str, ...]` | *(required)* | Names of camera annotations that satisfy the selection. |

#### `CameraAnnotationAmbiguous.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L327-L328`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L327-L328) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CameraAnnotationAmbiguous.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L330-L331`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L330-L331) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CameraPoseOverrideUnavailable`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L335-L365`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L335-L365) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the selected camera attachment cannot accept a pose override.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `camera_name` | `str` | *(required)* | Name of the semantic camera whose pose cannot be changed. |
| `connection_type` | `str \| None` | *(required)* | Camera-root connection type, or `None` when the camera is the world root. |

#### `CameraPoseOverrideUnavailable.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L350-L359`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L350-L359) (10 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Describe why the configured pose cannot be applied.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CameraPoseOverrideUnavailable.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L361-L365`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L361-L365) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Describe the attachment required for configurable camera placement.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RecordedViewMissing`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L370-L389`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L370-L389) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A recorded CAS references a view absent from storage.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `view_name` | `str` | *(required)* | Name of the missing CAS view. |
| `view_id` | `object` | *(required)* | Identifier referenced by the recorded CAS. |

#### `RecordedViewMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L385-L386`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L385-L386) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RecordedViewMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L388-L389`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L388-L389) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ReplayWorldShared`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L393-L405`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L393-L405) | **Bases:** `RoboKudoError`, `RuntimeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A recording is replayed into a world other processes share.

#### `ReplayWorldShared.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L398-L402`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L398-L402) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ReplayWorldShared.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L404-L405`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L404-L405) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CASViewCodecMissing`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L409-L428`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L409-L428) | **Bases:** `RoboKudoError`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A CAS view has no registered codec.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `view_name` | `str` | *(required)* | Name of the view to encode. |
| `value_type` | `type` | *(required)* | Type of the view value. |

#### `CASViewCodecMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L424-L425`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L424-L425) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CASViewCodecMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L427-L428`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L427-L428) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownViewSerializer`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L432-L446`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L432-L446) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A recorded serializer identifier has no registered decoder.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | *(required)* | Recorded serializer identifier. |

#### `UnknownViewSerializer.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L442-L443`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L442-L443) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownViewSerializer.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L445-L446`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L445-L446) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ViewStorageFailed`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L450-L464`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L450-L464) | **Bases:** `RoboKudoError`, `RuntimeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Storage did not acknowledge a CAS view write.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `view_name` | `str` | *(required)* | Name of the view being stored. |

#### `ViewStorageFailed.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L460-L461`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L460-L461) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ViewStorageFailed.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L463-L464`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L463-L464) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RecordedViewNameMismatch`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L468-L487`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L468-L487) | **Bases:** `RoboKudoError`, `RuntimeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A stored view has a different name than its reference.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_name` | `str` | *(required)* | View name referenced by the CAS. |
| `recorded_name` | `str` | *(required)* | Name decoded from the stored view. |

#### `RecordedViewNameMismatch.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L483-L484`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L483-L484) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RecordedViewNameMismatch.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L486-L487`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L486-L487) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidFileSequence`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L491-L512`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L491-L512) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

File playback keys do not match its data.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sequence_length` | `int` | *(required)* | Number of requested playback entries. |
| `data_length` | `int` | *(required)* | Number of available data entries. |

#### `InvalidFileSequence.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L506-L509`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L506-L509) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidFileSequence.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L511-L512`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L511-L512) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidFileSource`

**Source:** [`robokudo/src/robokudo/io/exceptions.py:L516-L530`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L516-L530) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 2 test

The configured file source cannot be read.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | *(required)* | Problem with the configured source. |

#### `InvalidFileSource.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L526-L527`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L526-L527) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidFileSource.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/exceptions.py:L529-L530`](../../../../../../robokudo/src/robokudo/io/exceptions.py#L529-L530) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
