[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.robocasa_dataset.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py) (151 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 5 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Defines five RoboCasa dataset exceptions covering missing appliances, unknown task names, missing or out-of-range object assets, and objects lacking collision geometry.

## Contents

- **Classes:** [`RoboCasaApplianceNotFoundError`](#class-robocasaappliancenotfounderror) (2 methods), [`RoboCasaTaskNotFoundError`](#class-robocasatasknotfounderror) (2 methods), [`RoboCasaObjectAssetsNotFoundError`](#class-robocasaobjectassetsnotfounderror) (2 methods), [`RoboCasaObjectInstanceIndexError`](#class-robocasaobjectinstanceindexerror) (2 methods), [`RoboCasaObjectHasNoCollisionError`](#class-robocasaobjecthasnocollisionerror) (2 methods)

## Classes

### Class `RoboCasaApplianceNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L15-L33`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L15-L33) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when no configured RoboCasa fixture matching a requested appliance category
can be found in any kitchen layout.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `RoboCasaKitchenApplianceCategory` | *(required)* | The appliance category that could not be found in any layout. |

#### `RoboCasaApplianceNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L26-L30`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L26-L30) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RoboCasaApplianceNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L32-L33`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L32-L33) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RoboCasaTaskNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L37-L57`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L37-L57) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a requested task name does not correspond to a registered RoboCasa
kitchen task environment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task_name` | `str` | *(required)* | The task name that could not be resolved to a registered RoboCasa kitchen task. |
| `available_task_names` | `list[str]` | *(required)* | The names of the registered RoboCasa kitchen tasks. |

#### `RoboCasaTaskNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L53-L54`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L53-L54) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RoboCasaTaskNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L56-L57`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L56-L57) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RoboCasaObjectAssetsNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L61-L89`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L61-L89) | **Bases:** `DataclassException`, `FileNotFoundError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when no downloaded asset files can be found for a requested RoboCasa object
category.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `RoboCasaObjectCategory` | *(required)* | The object category whose assets could not be found. |
| `searched_object_groups` | `tuple[str, ...]` | *(required)* | The object asset groups that were searched. |
| `objects_directory` | `Path` | *(required)* | The directory the object asset groups were searched under. |

#### `RoboCasaObjectAssetsNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L82-L86`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L82-L86) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RoboCasaObjectAssetsNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L88-L89`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L88-L89) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RoboCasaObjectInstanceIndexError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L93-L132`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L93-L132) | **Bases:** `DataclassException`, `IndexError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a requested object instance index exceeds the number of downloaded
instances of a RoboCasa object category.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `RoboCasaObjectCategory` | *(required)* | The object category the instance was requested for. |
| `requested_instance_index` | `int` | *(required)* | The out-of-range instance index that was requested. |
| `available_instance_count` | `int` | *(required)* | The number of downloaded instances that were found. |
| `searched_object_groups` | `tuple[str, ...]` | *(required)* | The object asset groups that were searched. |
| `objects_directory` | `Path` | *(required)* | The directory the object asset groups were searched under. |

#### `RoboCasaObjectInstanceIndexError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L124-L129`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L124-L129) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RoboCasaObjectInstanceIndexError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L131-L132`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L131-L132) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RoboCasaObjectHasNoCollisionError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L136-L151`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L136-L151) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a loaded RoboCasa object world contains no body with collision geometry
to annotate.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `RoboCasaObjectCategory` | *(required)* | The object category whose loaded world lacked collision geometry. |

#### `RoboCasaObjectHasNoCollisionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L147-L148`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L147-L148) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RoboCasaObjectHasNoCollisionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py:L150-L151`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/exceptions.py#L150-L151) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
