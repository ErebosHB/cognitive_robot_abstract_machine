[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.exceptions`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py) (138 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 6 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Defines validation exception dataclasses subclassing `InvalidStereoCameraConfiguration` for ROS stereo camera setups: `InvalidStereoHistoryDepth`, `InvalidStereoSynchronizationQueueSize`, `InvalidStereoMaximumDepth`, `InvalidStereoCalibrationTolerance`, `StereoOpticalFrameMissing`, and `StereoPoseSourcesConflict`.

> **Module docstring:** Invalid settings for ROS stereo camera acquisition.

## Contents

- **Classes:** [`InvalidStereoHistoryDepth`](#class-invalidstereohistorydepth) (2 methods), [`InvalidStereoSynchronizationQueueSize`](#class-invalidstereosynchronizationqueuesize) (2 methods), [`InvalidStereoMaximumDepth`](#class-invalidstereomaximumdepth) (2 methods), [`InvalidStereoCalibrationTolerance`](#class-invalidstereocalibrationtolerance) (2 methods), [`StereoOpticalFrameMissing`](#class-stereoopticalframemissing) (2 methods), [`StereoPoseSourcesConflict`](#class-stereoposesourcesconflict) (2 methods)

## Classes

### Class `InvalidStereoHistoryDepth`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L17-L33`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L17-L33) | **Bases:** `InvalidStereoCameraConfiguration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

DDS subscription history cannot retain any incoming messages.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `history_depth` | `int` | *(required)* | Rejected number of messages retained by each subscription. |

#### `InvalidStereoHistoryDepth.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L27-L30`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L27-L30) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidStereoHistoryDepth.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L32-L33`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L32-L33) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidStereoSynchronizationQueueSize`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L37-L54`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L37-L54) | **Bases:** `InvalidStereoCameraConfiguration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Synchronization queues cannot retain messages awaiting a match.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `synchronization_queue_size` | `int` | *(required)* | Rejected number of messages buffered per synchronizer input. |

#### `InvalidStereoSynchronizationQueueSize.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L47-L51`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L47-L51) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidStereoSynchronizationQueueSize.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L53-L54`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L53-L54) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidStereoMaximumDepth`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L61-L78`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L61-L78) | **Bases:** `InvalidStereoCameraConfiguration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

The distance cutoff is nonpositive or nonfinite.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `max_depth` | `float` | *(required)* | Rejected maximum valid depth in meters. |

#### `InvalidStereoMaximumDepth.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L71-L75`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L71-L75) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidStereoMaximumDepth.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L77-L78`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L77-L78) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidStereoCalibrationTolerance`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L82-L102`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L82-L102) | **Bases:** `InvalidStereoCameraConfiguration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Calibration timestamp tolerance is negative or nonfinite.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `calibration_tolerance` | `float` | *(required)* | Rejected maximum timestamp difference in seconds. |

#### `InvalidStereoCalibrationTolerance.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L92-L96`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L92-L96) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidStereoCalibrationTolerance.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L98-L102`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L98-L102) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StereoOpticalFrameMissing`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L109-L120`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L109-L120) | **Bases:** `InvalidStereoCameraConfiguration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

No optical frame identifies the aligned stereo inputs.

#### `StereoOpticalFrameMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L114-L115`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L114-L115) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StereoOpticalFrameMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L117-L120`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L117-L120) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StereoPoseSourcesConflict`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L124-L138`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L124-L138) | **Bases:** `InvalidStereoCameraConfiguration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Both acquisition-time TF and a configured static pose are enabled.

#### `StereoPoseSourcesConflict.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L129-L132`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L129-L132) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StereoPoseSourcesConflict.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/exceptions.py:L134-L138`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/exceptions.py#L134-L138) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
