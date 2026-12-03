[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.grasp_clutter_6d_dataset.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py) (162 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 6 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Defines six `DataclassException` subclasses covering missing scene/image/object files, absent world-frame extrinsics, invalid `.7z` archive layouts, and ambiguous scene IDs in the GraspClutter6D dataset.

## Contents

- **Classes:** [`GraspClutter6DSceneFilesMissingError`](#class-graspclutter6dscenefilesmissingerror) (2 methods), [`GraspClutter6DImageNotFoundError`](#class-graspclutter6dimagenotfounderror) (2 methods), [`GraspClutter6DMissingWorldFrameError`](#class-graspclutter6dmissingworldframeerror) (2 methods), [`GraspClutter6DObjectModelNotFoundError`](#class-graspclutter6dobjectmodelnotfounderror) (2 methods), [`GraspClutter6DArchiveLayoutError`](#class-graspclutter6darchivelayouterror) (2 methods), [`GraspClutter6DSceneNotFoundError`](#class-graspclutter6dscenenotfounderror) (2 methods)

## Classes

### Class `GraspClutter6DSceneFilesMissingError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L10-L32`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L10-L32) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a scene's directory does not contain both `scene_camera.json` and
`scene_gt.json`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_id` | `str` | *(required)* | The scene id that was being loaded. |
| `directory` | `Path` | *(required)* | The directory that was searched. |

#### `GraspClutter6DSceneFilesMissingError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L22-L26`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L22-L26) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GraspClutter6DSceneFilesMissingError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L28-L32`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L28-L32) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GraspClutter6DImageNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L36-L54`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L36-L54) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a requested frame id is not part of a scene.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_id` | `str` | *(required)* | The scene that was searched. |
| `image_id` | `str` | *(required)* | The frame id that could not be found. |

#### `GraspClutter6DImageNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L47-L48`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L47-L48) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GraspClutter6DImageNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L50-L54`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L50-L54) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GraspClutter6DMissingWorldFrameError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L58-L82`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L58-L82) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when `GraspClutter6DScene.create_world` is called with
`with_world_frame=True` for a frame whose camera has no `camera_T_world`
(world-to-camera transform) to build one from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_id` | `str` | *(required)* | The scene that was being built. |
| `image_id` | `str` | *(required)* | The frame that was requested. |

#### `GraspClutter6DMissingWorldFrameError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L71-L76`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L71-L76) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GraspClutter6DMissingWorldFrameError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L78-L82`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L78-L82) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GraspClutter6DObjectModelNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L86-L107`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L86-L107) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when an object's mesh file is not found in the given models directory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_id` | `int` | *(required)* | The object id that was searched for. |
| `models_directory` | `Path` | *(required)* | The directory that was searched. |

#### `GraspClutter6DObjectModelNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L97-L101`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L97-L101) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GraspClutter6DObjectModelNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L103-L107`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L103-L107) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GraspClutter6DArchiveLayoutError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L111-L134`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L111-L134) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when extracting one of the dataset's archives does not produce the top-level
folder its filename is expected to create.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `archive_path` | `Path` | *(required)* | The archive that was extracted. |
| `expected_directory` | `Path` | *(required)* | The folder that was expected to exist afterward, but does not. |

#### `GraspClutter6DArchiveLayoutError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L123-L127`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L123-L127) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GraspClutter6DArchiveLayoutError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L129-L134`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L129-L134) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GraspClutter6DSceneNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L138-L162`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L138-L162) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a scene id does not resolve to exactly one folder under the extracted
scenes directory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_id` | `str` | *(required)* | The scene id that was searched for. |
| `scenes_directory` | `Path` | *(required)* | The extracted scenes root that was searched. |
| `candidates` | `tuple[Path, ...]` | `field(default_factory=tuple)` | Every folder that matched, if more than one did. |

#### `GraspClutter6DSceneNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L153-L159`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L153-L159) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GraspClutter6DSceneNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py:L161-L162`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/exceptions.py#L161-L162) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
