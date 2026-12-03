[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.exceptions`

- **Source:** [`robokudo/src/robokudo/exceptions.py`](../../../../../robokudo/src/robokudo/exceptions.py) (720 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 37 classes, 0 top-level functions, 66 total functions/methods (66 active, 0 test-only, 0 unreferenced)

## Overview

Defines the centralized RoboKudo `DataclassException` hierarchy rooted at `RoboKudoError`, spanning camera/CAS metadata errors, `CVBridgeWorkaround` conversion errors, `AnalysisPreconditionError` subclasses (CAS checks, point-cloud/plane preconditions), process/engine lifecycle errors (`RoboKudoAlreadyRunningError`, `EngineRootIsNotAPipelineError`), and `WorldDescriptorError` subclasses.

> **Module docstring:** RoboKudo-specific exception types.

## Contents

- **Classes:** [`RoboKudoError`](#class-robokudoerror) (0 methods), [`ColorToDepthRatioMissing`](#class-colortodepthratiomissing) (2 methods), [`UnknownMode`](#class-unknownmode) (2 methods), [`InvalidROSFrameId`](#class-invalidrosframeid) (2 methods), [`InvalidCameraObservation`](#class-invalidcameraobservation) (2 methods), [`CameraObservationMissing`](#class-cameraobservationmissing) (2 methods), [`CameraPoseMissing`](#class-cameraposemissing) (2 methods), [`CameraDataMissing`](#class-cameradatamissing) (2 methods), [`CVBridgeImageConversionError`](#class-cvbridgeimageconversionerror) (2 methods), [`CVBridgeImageShapeError`](#class-cvbridgeimageshapeerror) (2 methods), [`CVBridgeROSImageShapeError`](#class-cvbridgerosimageshapeerror) (2 methods), [`CVBridgeROSImageStepError`](#class-cvbridgerosimagesteperror) (2 methods), [`CVBridgeROSImagePayloadError`](#class-cvbridgerosimagepayloaderror) (2 methods), [`CVBridgeUnsupportedImageData`](#class-cvbridgeunsupportedimagedata) (2 methods), [`CVBridgeUnsupportedEncoding`](#class-cvbridgeunsupportedencoding) (2 methods), [`CVBridgeUnsupportedTargetEncoding`](#class-cvbridgeunsupportedtargetencoding) (2 methods), [`AnalysisPreconditionError`](#class-analysispreconditionerror) (0 methods), [`CASCheckConfigurationError`](#class-cascheckconfigurationerror) (2 methods), [`CASCheckFailed`](#class-cascheckfailed) (2 methods), [`PointCloudThresholdRelation`](#class-pointcloudthresholdrelation) (0 methods), [`PointCloudThresholdError`](#class-pointcloudthresholderror) (2 methods), [`PlaneModelMissing`](#class-planemodelmissing) (2 methods), [`PointCloudCameraModelMissing`](#class-pointcloudcameramodelmissing) (2 methods), [`PointCloudTooSmallForClustering`](#class-pointcloudtoosmallforclustering) (2 methods), [`EmptyPointCloud`](#class-emptypointcloud) (2 methods), [`ImageContourMissing`](#class-imagecontourmissing) (2 methods), [`RoboKudoAlreadyRunningError`](#class-robokudoalreadyrunningerror) (2 methods), [`EngineRootIsNotAPipelineError`](#class-enginerootisnotapipelineerror) (2 methods), [`UnknownWorldFrameError`](#class-unknownworldframeerror) (2 methods), [`WorldDescriptorError`](#class-worlddescriptorerror) (0 methods), [`WorldDescriptorLoadError`](#class-worlddescriptorloaderror) (2 methods), [`WorldDescriptorBootstrapError`](#class-worlddescriptorbootstraperror) (2 methods), [`ObjectGeometryMissing`](#class-objectgeometrymissing) (2 methods), [`RegionParentMissing`](#class-regionparentmissing) (2 methods), [`BoundingBoxDepthMissing`](#class-boundingboxdepthmissing) (2 methods), [`DetectionModelNotConfigured`](#class-detectionmodelnotconfigured) (2 methods), [`ParentPipelineMissing`](#class-parentpipelinemissing) (2 methods)

## Classes

### Class `RoboKudoError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L16-L19`](../../../../../robokudo/src/robokudo/exceptions.py#L16-L19) | **Bases:** `DataclassException`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 0 test

Base class for RoboKudo-specific errors.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ColorToDepthRatioMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L23-L42`](../../../../../robokudo/src/robokudo/exceptions.py#L23-L42) | **Bases:** `RoboKudoError`, `RuntimeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 8 test

Raised when an operation needs the color-to-depth ratio, but the CAS holds none.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `operation` | `str` | `'continue'` | The operation that needs the color-to-depth ratio. |

#### `ColorToDepthRatioMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L33-L36`](../../../../../robokudo/src/robokudo/exceptions.py#L33-L36) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ColorToDepthRatioMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L38-L42`](../../../../../robokudo/src/robokudo/exceptions.py#L38-L42) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownMode`

**Source:** [`robokudo/src/robokudo/exceptions.py:L46-L58`](../../../../../robokudo/src/robokudo/exceptions.py#L46-L58) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Raised when a configured mode value is not supported.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mode` | `Any` | *(required)* |  |
| `context` | `str` | `'RoboKudo component'` |  |

#### `UnknownMode.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L54-L55`](../../../../../robokudo/src/robokudo/exceptions.py#L54-L55) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownMode.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L57-L58`](../../../../../robokudo/src/robokudo/exceptions.py#L57-L58) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidROSFrameId`

**Source:** [`robokudo/src/robokudo/exceptions.py:L65-L79`](../../../../../robokudo/src/robokudo/exceptions.py#L65-L79) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when a ROS frame identifier is empty after normalization.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `frame_id` | `str` | *(required)* | Supplied ROS frame identifier. |

#### `InvalidROSFrameId.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L75-L76`](../../../../../robokudo/src/robokudo/exceptions.py#L75-L76) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidROSFrameId.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L78-L79`](../../../../../robokudo/src/robokudo/exceptions.py#L78-L79) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidCameraObservation`

**Source:** [`robokudo/src/robokudo/exceptions.py:L86-L100`](../../../../../robokudo/src/robokudo/exceptions.py#L86-L100) | **Bases:** `RoboKudoError`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 33 prod, 18 test

Raised when camera metadata contains incompatible values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | *(required)* | Reason the persisted observation is invalid. |

#### `InvalidCameraObservation.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L96-L97`](../../../../../robokudo/src/robokudo/exceptions.py#L96-L97) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidCameraObservation.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L99-L100`](../../../../../robokudo/src/robokudo/exceptions.py#L99-L100) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `robokudo.io.exceptions.CameraDistortionModelMissing.suggest_correction`, `robokudo.io.exceptions.UnsupportedCameraDistortionModel.suggest_correction`, `robokudo.io.exceptions.CameraFrameIsReferenceFrame.suggest_correction`, `robokudo.io.exceptions.FrameNamesSeveralBodies.suggest_correction`

### Class `CameraObservationMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L104-L119`](../../../../../robokudo/src/robokudo/exceptions.py#L104-L119) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 4 test

Raised when processing requires camera metadata for the current frame.

#### `CameraObservationMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L109-L113`](../../../../../robokudo/src/robokudo/exceptions.py#L109-L113) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Describe the missing frame metadata.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CameraObservationMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L115-L119`](../../../../../robokudo/src/robokudo/exceptions.py#L115-L119) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Describe how to provide frame metadata.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CameraPoseMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L123-L138`](../../../../../robokudo/src/robokudo/exceptions.py#L123-L138) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 5 test

Raised when camera metadata has no sampled world pose.

#### `CameraPoseMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L128-L132`](../../../../../robokudo/src/robokudo/exceptions.py#L128-L132) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Describe the missing sampled pose.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CameraPoseMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L134-L138`](../../../../../robokudo/src/robokudo/exceptions.py#L134-L138) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Describe how to provide the sampled pose.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CameraDataMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L142-L154`](../../../../../robokudo/src/robokudo/exceptions.py#L142-L154) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

Raised when a camera callback requires a message that was not provided.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data_name` | `str` | *(required)* |  |
| `context` | `str` | *(required)* |  |

#### `CameraDataMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L150-L151`](../../../../../robokudo/src/robokudo/exceptions.py#L150-L151) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CameraDataMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L153-L154`](../../../../../robokudo/src/robokudo/exceptions.py#L153-L154) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CVBridgeImageConversionError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L158-L185`](../../../../../robokudo/src/robokudo/exceptions.py#L158-L185) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when image conversion through the cv_bridge workaround fails.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source_encoding` | `str` | *(required)* | Source ROS image encoding. |
| `target_encoding` | `str` | *(required)* | Requested target image encoding. |
| `reason` | `str` | *(required)* | Reason why the image conversion cannot be performed. |

#### `CVBridgeImageConversionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L178-L182`](../../../../../robokudo/src/robokudo/exceptions.py#L178-L182) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CVBridgeImageConversionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L184-L185`](../../../../../robokudo/src/robokudo/exceptions.py#L184-L185) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CVBridgeImageShapeError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L189-L211`](../../../../../robokudo/src/robokudo/exceptions.py#L189-L211) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 4 test

Raised when an image array shape cannot represent a ROS image.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shape` | `tuple[int, ...]` | *(required)* | Image array shape. |
| `dimensions` | `int` | *(required)* | Number of image array dimensions. |

#### `CVBridgeImageShapeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L204-L208`](../../../../../robokudo/src/robokudo/exceptions.py#L204-L208) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CVBridgeImageShapeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L210-L211`](../../../../../robokudo/src/robokudo/exceptions.py#L210-L211) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CVBridgeROSImageShapeError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L215-L234`](../../../../../robokudo/src/robokudo/exceptions.py#L215-L234) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a ROS image message has invalid dimensions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `height` | `int` | *(required)* | ROS image height. |
| `width` | `int` | *(required)* | ROS image width. |

#### `CVBridgeROSImageShapeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L230-L231`](../../../../../robokudo/src/robokudo/exceptions.py#L230-L231) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CVBridgeROSImageShapeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L233-L234`](../../../../../robokudo/src/robokudo/exceptions.py#L233-L234) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CVBridgeROSImageStepError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L238-L260`](../../../../../robokudo/src/robokudo/exceptions.py#L238-L260) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a ROS image row step cannot contain one pixel row.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `row_bytes` | `int` | *(required)* | Configured ROS image row size in bytes. |
| `pixel_row_bytes` | `int` | *(required)* | Minimum row size required by width, channels, and dtype. |

#### `CVBridgeROSImageStepError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L253-L257`](../../../../../robokudo/src/robokudo/exceptions.py#L253-L257) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CVBridgeROSImageStepError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L259-L260`](../../../../../robokudo/src/robokudo/exceptions.py#L259-L260) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CVBridgeROSImagePayloadError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L264-L286`](../../../../../robokudo/src/robokudo/exceptions.py#L264-L286) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a ROS image payload is too small for its metadata.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `actual_bytes` | `int` | *(required)* | Number of bytes available in the ROS image payload. |
| `required_bytes` | `int` | *(required)* | Minimum number of bytes required by height and row step. |

#### `CVBridgeROSImagePayloadError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L279-L283`](../../../../../robokudo/src/robokudo/exceptions.py#L279-L283) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CVBridgeROSImagePayloadError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L285-L286`](../../../../../robokudo/src/robokudo/exceptions.py#L285-L286) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CVBridgeUnsupportedImageData`

**Source:** [`robokudo/src/robokudo/exceptions.py:L290-L314`](../../../../../robokudo/src/robokudo/exceptions.py#L290-L314) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when image data cannot be mapped to a ROS image encoding.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dtype` | `str` | *(required)* | Image array data type. |
| `channel_count` | `int` | *(required)* | Number of image channels. |

#### `CVBridgeUnsupportedImageData.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L305-L309`](../../../../../robokudo/src/robokudo/exceptions.py#L305-L309) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CVBridgeUnsupportedImageData.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L311-L314`](../../../../../robokudo/src/robokudo/exceptions.py#L311-L314) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CVBridgeUnsupportedEncoding`

**Source:** [`robokudo/src/robokudo/exceptions.py:L318-L332`](../../../../../robokudo/src/robokudo/exceptions.py#L318-L332) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 4 test

Raised when the cv_bridge workaround receives an unknown encoding.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `encoding` | `str` | *(required)* | Unsupported ROS image encoding. |

#### `CVBridgeUnsupportedEncoding.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L328-L329`](../../../../../robokudo/src/robokudo/exceptions.py#L328-L329) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CVBridgeUnsupportedEncoding.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L331-L332`](../../../../../robokudo/src/robokudo/exceptions.py#L331-L332) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CVBridgeUnsupportedTargetEncoding`

**Source:** [`robokudo/src/robokudo/exceptions.py:L336-L350`](../../../../../robokudo/src/robokudo/exceptions.py#L336-L350) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when the cv_bridge workaround cannot produce an encoding.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_encoding` | `str` | *(required)* | Requested target image encoding. |

#### `CVBridgeUnsupportedTargetEncoding.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L346-L347`](../../../../../robokudo/src/robokudo/exceptions.py#L346-L347) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CVBridgeUnsupportedTargetEncoding.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L349-L350`](../../../../../robokudo/src/robokudo/exceptions.py#L349-L350) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AnalysisPreconditionError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L354-L357`](../../../../../robokudo/src/robokudo/exceptions.py#L354-L357) | **Bases:** `RoboKudoError`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

Base class for unmet analysis preconditions.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CASCheckConfigurationError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L361-L375`](../../../../../robokudo/src/robokudo/exceptions.py#L361-L375) | **Bases:** `AnalysisPreconditionError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a CAS check annotator is not configured correctly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `component_name` | `str` | *(required)* |  |

#### `CASCheckConfigurationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L368-L372`](../../../../../robokudo/src/robokudo/exceptions.py#L368-L372) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CASCheckConfigurationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L374-L375`](../../../../../robokudo/src/robokudo/exceptions.py#L374-L375) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CASCheckFailed`

**Source:** [`robokudo/src/robokudo/exceptions.py:L379-L390`](../../../../../robokudo/src/robokudo/exceptions.py#L379-L390) | **Bases:** `AnalysisPreconditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a configured CAS check condition fails.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | *(required)* |  |

#### `CASCheckFailed.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L386-L387`](../../../../../robokudo/src/robokudo/exceptions.py#L386-L387) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CASCheckFailed.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L389-L390`](../../../../../robokudo/src/robokudo/exceptions.py#L389-L390) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PointCloudThresholdRelation`

**Source:** [`robokudo/src/robokudo/exceptions.py:L393-L399`](../../../../../robokudo/src/robokudo/exceptions.py#L393-L399) | **Bases:** `StrEnum` | **Class references:** 4 prod, 2 test

Relative position of a point cloud size to a configured threshold.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PointCloudThresholdError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L403-L422`](../../../../../robokudo/src/robokudo/exceptions.py#L403-L422) | **Bases:** `AnalysisPreconditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Raised when point cloud size violates a configured threshold.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `point_count` | `int` | *(required)* |  |
| `threshold` | `int` | *(required)* |  |
| `relation` | `PointCloudThresholdRelation` | *(required)* |  |

#### `PointCloudThresholdError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L412-L416`](../../../../../robokudo/src/robokudo/exceptions.py#L412-L416) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PointCloudThresholdError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L418-L422`](../../../../../robokudo/src/robokudo/exceptions.py#L418-L422) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PlaneModelMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L426-L439`](../../../../../robokudo/src/robokudo/exceptions.py#L426-L439) | **Bases:** `AnalysisPreconditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an algorithm requires a plane model in the CAS.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `str` | *(required)* |  |

#### `PlaneModelMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L433-L434`](../../../../../robokudo/src/robokudo/exceptions.py#L433-L434) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PlaneModelMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L436-L439`](../../../../../robokudo/src/robokudo/exceptions.py#L436-L439) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PointCloudCameraModelMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L443-L452`](../../../../../robokudo/src/robokudo/exceptions.py#L443-L452) | **Bases:** `AnalysisPreconditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Raised when the CAS lacks the projection model for its point cloud.

#### `PointCloudCameraModelMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L448-L449`](../../../../../robokudo/src/robokudo/exceptions.py#L448-L449) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PointCloudCameraModelMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L451-L452`](../../../../../robokudo/src/robokudo/exceptions.py#L451-L452) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PointCloudTooSmallForClustering`

**Source:** [`robokudo/src/robokudo/exceptions.py:L456-L472`](../../../../../robokudo/src/robokudo/exceptions.py#L456-L472) | **Bases:** `AnalysisPreconditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when too few points are available for point-cloud clustering.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `point_count` | `int` | *(required)* |  |
| `minimum_point_count` | `int` | *(required)* |  |
| `context` | `str` | `'point cloud clustering'` |  |

#### `PointCloudTooSmallForClustering.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L465-L469`](../../../../../robokudo/src/robokudo/exceptions.py#L465-L469) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PointCloudTooSmallForClustering.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L471-L472`](../../../../../robokudo/src/robokudo/exceptions.py#L471-L472) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyPointCloud`

**Source:** [`robokudo/src/robokudo/exceptions.py:L476-L487`](../../../../../robokudo/src/robokudo/exceptions.py#L476-L487) | **Bases:** `AnalysisPreconditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an algorithm requires a non-empty point cloud.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `str` | *(required)* |  |

#### `EmptyPointCloud.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L483-L484`](../../../../../robokudo/src/robokudo/exceptions.py#L483-L484) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyPointCloud.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L486-L487`](../../../../../robokudo/src/robokudo/exceptions.py#L486-L487) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ImageContourMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L491-L504`](../../../../../robokudo/src/robokudo/exceptions.py#L491-L504) | **Bases:** `AnalysisPreconditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when an algorithm requires an image contour but none was found.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `str` | *(required)* |  |

#### `ImageContourMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L498-L501`](../../../../../robokudo/src/robokudo/exceptions.py#L498-L501) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ImageContourMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L503-L504`](../../../../../robokudo/src/robokudo/exceptions.py#L503-L504) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RoboKudoAlreadyRunningError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L508-L520`](../../../../../robokudo/src/robokudo/exceptions.py#L508-L520) | **Bases:** `RoboKudoError`, `RuntimeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a RoboKudo starts in a process another RoboKudo already runs in.

Both would share the one blackboard of the process, so each would read the
perception world of the other.

#### `RoboKudoAlreadyRunningError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L516-L517`](../../../../../robokudo/src/robokudo/exceptions.py#L516-L517) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RoboKudoAlreadyRunningError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L519-L520`](../../../../../robokudo/src/robokudo/exceptions.py#L519-L520) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EngineRootIsNotAPipelineError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L524-L548`](../../../../../robokudo/src/robokudo/exceptions.py#L524-L548) | **Bases:** `RoboKudoError`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when RoboKudo starts an analysis engine whose tree is not rooted at a
pipeline.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `analysis_engine_name` | `str` | *(required)* | The name of the analysis engine. |
| `root_type` | `type` | *(required)* | The type of the root of the tree the analysis engine builds. |

#### `EngineRootIsNotAPipelineError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L540-L545`](../../../../../robokudo/src/robokudo/exceptions.py#L540-L545) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EngineRootIsNotAPipelineError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L547-L548`](../../../../../robokudo/src/robokudo/exceptions.py#L547-L548) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownWorldFrameError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L552-L574`](../../../../../robokudo/src/robokudo/exceptions.py#L552-L574) | **Bases:** `RoboKudoError`, `LookupError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 7 test

Raised when a camera pose is measured against a frame a world with bodies does not
hold.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_frame` | `str` | *(required)* | The name of the frame the camera pose was measured against. |

#### `UnknownWorldFrameError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L563-L568`](../../../../../robokudo/src/robokudo/exceptions.py#L563-L568) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownWorldFrameError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L570-L574`](../../../../../robokudo/src/robokudo/exceptions.py#L570-L574) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldDescriptorError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L578-L581`](../../../../../robokudo/src/robokudo/exceptions.py#L578-L581) | **Bases:** `RoboKudoError`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Base class for world descriptor related errors.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldDescriptorLoadError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L585-L602`](../../../../../robokudo/src/robokudo/exceptions.py#L585-L602) | **Bases:** `WorldDescriptorError`, `RuntimeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when loading a world descriptor fails.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_package` | `str` | *(required)* |  |
| `module_name` | `str` | *(required)* |  |

#### `WorldDescriptorLoadError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L593-L596`](../../../../../robokudo/src/robokudo/exceptions.py#L593-L596) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldDescriptorLoadError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L598-L602`](../../../../../robokudo/src/robokudo/exceptions.py#L598-L602) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldDescriptorBootstrapError`

**Source:** [`robokudo/src/robokudo/exceptions.py:L606-L620`](../../../../../robokudo/src/robokudo/exceptions.py#L606-L620) | **Bases:** `WorldDescriptorError`, `RuntimeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Raised when merging or removing world descriptor content fails.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `operation` | `str` | *(required)* |  |

#### `WorldDescriptorBootstrapError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L613-L614`](../../../../../robokudo/src/robokudo/exceptions.py#L613-L614) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldDescriptorBootstrapError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L616-L620`](../../../../../robokudo/src/robokudo/exceptions.py#L616-L620) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ObjectGeometryMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L627-L641`](../../../../../robokudo/src/robokudo/exceptions.py#L627-L641) | **Bases:** `WorldDescriptorError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A world object declares no supported geometry.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_name` | `str` | *(required)* | Name of the object without geometry. |

#### `ObjectGeometryMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L637-L638`](../../../../../robokudo/src/robokudo/exceptions.py#L637-L638) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ObjectGeometryMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L640-L641`](../../../../../robokudo/src/robokudo/exceptions.py#L640-L641) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RegionParentMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L645-L664`](../../../../../robokudo/src/robokudo/exceptions.py#L645-L664) | **Bases:** `WorldDescriptorError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A world region references a missing parent body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `region_name` | `str` | *(required)* | Name of the region being attached. |
| `parent_name` | `str` | *(required)* | Requested parent body name. |

#### `RegionParentMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L660-L661`](../../../../../robokudo/src/robokudo/exceptions.py#L660-L661) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RegionParentMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L663-L664`](../../../../../robokudo/src/robokudo/exceptions.py#L663-L664) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `BoundingBoxDepthMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L669-L678`](../../../../../robokudo/src/robokudo/exceptions.py#L669-L678) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A bounding box has a corner on the camera plane.

#### `BoundingBoxDepthMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L674-L675`](../../../../../robokudo/src/robokudo/exceptions.py#L674-L675) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `BoundingBoxDepthMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L677-L678`](../../../../../robokudo/src/robokudo/exceptions.py#L677-L678) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DetectionModelNotConfigured`

**Source:** [`robokudo/src/robokudo/exceptions.py:L682-L702`](../../../../../robokudo/src/robokudo/exceptions.py#L682-L702) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an annotator is given no model to load.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotator_name` | `str` | *(required)* | Name of the annotator that has no model configured. |

#### `DetectionModelNotConfigured.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L692-L696`](../../../../../robokudo/src/robokudo/exceptions.py#L692-L696) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DetectionModelNotConfigured.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L698-L702`](../../../../../robokudo/src/robokudo/exceptions.py#L698-L702) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ParentPipelineMissing`

**Source:** [`robokudo/src/robokudo/exceptions.py:L706-L720`](../../../../../robokudo/src/robokudo/exceptions.py#L706-L720) | **Bases:** `RoboKudoError`, `RuntimeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a behaviour that operates on its pipeline is not part of one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `behaviour_name` | `str` | *(required)* | Name of the behaviour without a parent pipeline. |

#### `ParentPipelineMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L716-L717`](../../../../../robokudo/src/robokudo/exceptions.py#L716-L717) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ParentPipelineMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/exceptions.py:L719-L720`](../../../../../robokudo/src/robokudo/exceptions.py#L719-L720) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
